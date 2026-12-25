"""Estimator.

1. Word-occurrence models for human (H), drafted (D) and polished (P) text give each passage a
   log-likelihood ratio, as in the distributional approach of Liang et al.
2. The ratio is passed through a bounded function t and rescaled so that y has mean 0 in the
   pre-ChatGPT documents of the same cell and mean 1 in held-out drafted text. For a group with
   drafted share d and polished share p,

       E[y] = d + rho * p,

   where rho, the response to polishing, is estimated. y is additive over documents, so group
   means, regressions and break tests all use the same quantity, and d is bounded by
   (E[y] - rho) / (1 - rho) <= d <= E[y] whatever the amount of polishing.
3. A three-component mixture on two scores (drafted v. human, polished v. human) gives a point
   estimate of d and p.

Every document is scored by models that never saw it. Post-release documents are scored by a
randomly chosen fold, so they are treated exactly like the baseline documents.
"""
import collections
import os

for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np
import pandas as pd
import scipy.sparse as sp

import config as C
import text as T


def add_months(date, k):
    return (pd.Timestamp(date) + pd.DateOffset(months=k)).strftime("%Y-%m-%d")


def group_mean(codes, v, w, n):
    s = np.bincount(codes, w, n)
    with np.errstate(invalid="ignore", divide="ignore"):
        return np.bincount(codes, w * v, n) / s


def fallback(df, cols, mask, minimum, always=0):
    """Cell label using as many of `cols` as leave `minimum` masked rows; drops from the right."""
    out = pd.Series("", index=df.index)
    for k in range(always, len(cols) + 1):
        lab = df[cols[:k]].astype(str).agg("|".join, axis=1) if k else pd.Series("all", index=df.index)
        ok = lab.map(lab[mask].value_counts()).fillna(0) >= minimum
        out[ok | (k == always)] = lab[ok | (k == always)]
    return out


class Data:
    """Documents and rewrites as binary matrices, with strata and folds. Built once per specification."""

    def __init__(self, apps, rewrites, vocab=C.VOCAB, passage="a", eras=None, drop_week=None, cpc_strata=True,
                 generators=None, topic_ratio=C.TOPIC_RATIO):
        used = set(rewrites.source)
        d = apps[~apps.id.isin(used)].copy()
        if drop_week:
            d = d[d["pub"] != drop_week]
        d["tok"] = d[passage].map(T.tokens)
        self.n_short = int(d.tok.isna().sum())
        d = d[d.tok.notna()].reset_index(drop=True)

        m = rewrites.merge(apps[["id", "loc", "cpc", "type"]], left_on="source", right_on="id")
        m["tok"] = m.output.map(lambda s: T.tokens(T.normalize(s)))
        self.yield_ = m.groupby(["model", "mode"]).tok.agg(lambda s: s.notna().mean())
        m = m[m.tok.notna()].reset_index(drop=True)
        m["train"] = m.era.isin(eras) if eras else True
        if generators:
            m["train"] &= m.model.isin(generators)

        d["base"] = d["pub"] < C.CHATGPT
        d["ref"] = d.base & d.type.isin(C.ORIGINAL)
        drafted = (m["mode"].isin(C.DRAFT_MODES) & m.train).to_numpy()
        if not drafted.any():
            raise ValueError("no drafted rewrites of sufficient length for this specification")

        # Vocabulary: only human baseline and training rewrites are consulted, never later documents.
        cm = collections.Counter(w for t in m.tok[drafted] for w in t)
        ch = collections.Counter(w for t in d.tok[d.ref] for w in t)
        nm, nh = drafted.sum(), d.ref.sum()
        cand = [w for w, c in cm.items() if c >= C.MIN_MACHINE_DOCS]
        cand.sort(key=lambda w: (-(cm[w] / nm + ch[w] / nh), w))
        self.n_topic = 0
        if topic_ratio:
            top = dict.fromkeys(cand, 0.0)
            for _, g in d[d.ref].groupby("cpc"):
                if len(g) < 100:
                    continue
                c = collections.Counter(w for t in g.tok for w in t)
                for w in cand:                      # shrunk towards the pooled rate by 10 documents
                    pool = (ch[w] + .5) / (nh + 1)
                    top[w] = max(top[w], (c[w] + 10 * pool) / (len(g) + 10) / pool)
            keep = [w for w in cand if top[w] <= topic_ratio]
            self.n_topic, cand = len(cand) - len(keep), keep
        self.vocab = cand[:vocab]
        ix = {w: i for i, w in enumerate(self.vocab)}
        self.X, self.M = self._matrix(d.tok, ix), self._matrix(m.tok, ix)

        cols = ["loc", "cpc"] if cpc_strata else ["loc"]
        ref = d.ref.to_numpy()
        d["stratum"] = fallback(d, cols, ref, C.MIN_STRATUM, 1)
        names = sorted(set(d.stratum[ref]))
        full = m[cols].astype(str).agg("|".join, axis=1)
        m["stratum"] = np.where(full.isin(names), full, m["loc"])
        names = sorted(set(d.stratum) | set(m.stratum))
        self.s_names, self.s_cols = names, len(cols)
        self.ds, self.ms = (pd.Categorical(x.stratum, names).codes.astype(int) for x in (d, m))

        # Floors: pre-ChatGPT documents of the same application type, location and CPC section.
        d["family"] = np.where(d.type.isin(C.ORIGINAL), "original", d.type)
        d["floor"] = fallback(d, ["family", "type"] + cols, d.base.to_numpy(), C.MIN_FLOOR, 1)
        have = set(d.floor[d.base])                 # rewrites of originals take their source's floor
        key = ("original|" + m.type + "|" + full).tolist()
        m["floor"] = [next(k for k in (x, x.rsplit("|", 1)[0], "|".join(x.split("|")[:2]), "original") if k in have or k == "original")
                      for x in key]
        self.fl_names = sorted(set(d.floor) | set(m.floor))
        self.df_, self.mf = (pd.Categorical(x.floor, self.fl_names).codes.astype(int) for x in (d, m))

        weeks = sorted(d["pub"][d.base].unique())
        wk = {w: i for i, w in enumerate(weeks)}
        self.nw = len(weeks)
        self.dw = np.array([wk[p] if b else T.rng_int("week", i) % self.nw for p, b, i in zip(d["pub"], d.base, d.id)])
        self.mw = np.array([T.rng_int("week", s) % self.nw for s in m.source])
        self.dk = np.array([T.rng_int("fold", i) % C.SOURCE_FOLDS for i in d.id])
        self.mk = np.array([T.rng_int("srcfold", s) % C.SOURCE_FOLDS for s in m.source])

        d["cluster"] = d.org.where(d.org != "", d.id)
        self.dc, self.mc = d.cluster.factorize()[0], m.source.factorize()[0]
        self.d, self.m, self.ref, self.base = d.drop(columns=["tok", "a", "b"]), m.drop(columns=["tok", "output"]), ref, d.base.to_numpy()
        self.gen, self.gen_names = m.model.factorize()
        self.is_draft, self.train = m["mode"].isin(C.DRAFT_MODES).to_numpy(), m.train.to_numpy()

        # Calendar: publication follows the earliest claimed date by 18 months, so later
        # priority dates are observed only for applications that published early.
        self.last = add_months(d["pub"].max(), -18)
        e = pd.to_datetime(d.earliest)
        d["period"] = e.dt.year.astype(str) + "H" + ((e.dt.month > 6) + 1).astype(str)
        q = pd.to_datetime(d.filed)
        d["fq"] = q.dt.year.astype(str) + "Q" + q.dt.quarter.astype(str)
        d["month"] = e.dt.year * 12 + e.dt.month - 1
        d["original"] = d.type.isin(C.ORIGINAL)
        d["main"] = d.original & (d.earliest <= self.last)
        d["post"] = d.earliest > C.CHATGPT
        self.d = d.drop(columns=["tok", "a", "b"])

    @staticmethod
    def _matrix(tok, ix):
        rows, cols = [], []
        for i, t in enumerate(tok):
            c = [ix[w] for w in t if w in ix]
            cols += c
            rows += [i] * len(c)
        return sp.csr_matrix((np.ones(len(cols), np.float32), (rows, cols)), (len(tok), len(ix)))

    def gen_weights(self, wm, mask):
        """Weights that give every generator the same total."""
        w = np.where(mask, wm, 0.0)
        tot = np.bincount(self.gen, w, len(self.gen_names))
        return w / np.where(tot > 0, tot, 1)[self.gen]


class Scores:
    """All document scores for one set of (bootstrap) weights."""

    def __init__(self, D, wd=None, wm=None):
        self.D = D
        self.wd = wd = np.ones(len(D.d)) if wd is None else wd
        self.wm = wm = np.ones(len(D.m)) if wm is None else wm
        hd, hm = self._human(D, wd)
        polish = ~D.is_draft & D.train
        dd, dm = self._machine(D, wm, D.is_draft & D.train)
        self.zd, self.zm = dd - hd, dm - hm
        self.has_polish = bool(polish.any())
        if self.has_polish:
            pd_, pm = self._machine(D, wm, polish)
            self.pd, self.pm = pd_ - hd, pm - hm

        self.wD = D.gen_weights(wm, D.is_draft & D.train)
        a, b = self._logistic(self.zd[D.ref], wd[D.ref], self.zm, self.wD)
        t = lambda z: 1 / (1 + np.exp(-np.clip(a + b * z, -40, 40)))
        self.td, self.tm = t(self.zd), t(self.zm)
        self.muD = np.average(self.tm, weights=self.wD)
        nf = len(D.fl_names)
        self.floor = group_mean(D.df_[D.base], self.td[D.base], wd[D.base], nf)
        f = self.floor[D.df_]
        self.y = (self.td - f) / (self.muD - f)                       # floor of the document's own cell
        self.mu0 = np.average(self.td[D.ref], weights=wd[D.ref])
        self.y0 = (self.td - self.mu0) / (self.muD - self.mu0)        # one common floor, for regressions
        f = np.where(np.isnan(self.floor[D.mf]), self.mu0, self.floor[D.mf])
        self.ym = (self.tm - f) / (self.muD - f)

    def _human(self, D, wd):
        """log P(x | human) from pre-ChatGPT originals of the stratum, leaving out one week."""
        S, ns, V = D.ds, len(D.s_names), D.X.shape[1]
        cnt, tot = np.zeros((ns, D.nw, V)), np.zeros((ns, D.nw))
        parent = [D.s_names.index(n.split("|")[0]) if n.split("|")[0] in D.s_names else i for i, n in enumerate(D.s_names)]
        for s, f in {*zip(S[D.ref], D.dw[D.ref])}:
            i = np.flatnonzero(D.ref & (S == s) & (D.dw == f))
            cnt[s, f], tot[s, f] = wd[i] @ D.X[i], wd[i].sum()
        # The location-level model pools all sections of the location.
        for s, n in enumerate(D.s_names):
            if "|" not in n:
                kids = [k for k, x in enumerate(D.s_names) if x.startswith(n + "|")]
                cnt[s] += cnt[kids].sum(0)
                tot[s] += tot[kids].sum(0)
        od, om = np.zeros(len(D.d)), np.zeros(len(D.m))
        for s in range(ns):
            for f in range(D.nw):
                u, c, n = s, cnt[s].sum(0) - cnt[s, f], tot[s].sum() - tot[s, f]
                if n <= 0:
                    u = parent[s]
                    c, n = cnt[u].sum(0) - cnt[u, f], tot[u].sum() - tot[u, f]
                self._apply(c, n, D.X, (S == s) & (D.dw == f), od)
                self._apply(c, n, D.M, (D.ms == s) & (D.mw == f), om)
        return od, om

    def _machine(self, D, wm, mask):
        """log P(x | machine): mean over generators, leaving out one fold of source passages."""
        od, om = np.zeros(len(D.d)), np.zeros(len(D.m))
        for k in range(C.SOURCE_FOLDS):
            qs = []
            for g in np.unique(D.gen[mask]):
                i = np.flatnonzero(mask & (D.gen == g) & (D.mk != k))
                if len(i):
                    qs.append((wm[i] @ D.M[i] + C.SMOOTH) / (wm[i].sum() + 2 * C.SMOOTH))
            q = np.mean(qs, 0)
            self._apply(q, None, D.X, D.dk == k, od)
            self._apply(q, None, D.M, D.mk == k, om)
        return od, om

    @staticmethod
    def _apply(c, n, X, mask, out):
        i = np.flatnonzero(mask)
        if len(i):
            p = c if n is None else (c + C.SMOOTH) / (n + 2 * C.SMOOTH)
            out[i] = X[i] @ (np.log(p) - np.log1p(-p)) + np.log1p(-p).sum()

    @staticmethod
    def _logistic(zh, wh, zm, wm, prior=0.1):
        """Any bounded increasing t is valid; this one is close to the most precise."""
        z = np.r_[zh, zm]
        w = np.r_[wh / wh.sum() * (1 - prior), wm / wm.sum() * prior]
        y = np.r_[np.zeros(len(zh)), np.ones(len(zm))]
        mu = np.average(z, weights=w)
        sd = np.sqrt(np.average((z - mu) ** 2, weights=w))
        A, b = np.c_[np.ones(len(z)), (z - mu) / sd], np.array([np.log(prior / (1 - prior)), 1.0])
        R = np.diag([0, 1e-3])
        obj = lambda b: (w * (np.logaddexp(0, A @ b) - y * (A @ b))).sum() + 0.5 * b @ R @ b
        for _ in range(50):
            p = 1 / (1 + np.exp(-np.clip(A @ b, -40, 40)))
            g = A.T @ (w * (p - y)) + R @ b
            H = (A * (w * p * (1 - p))[:, None]).T @ A + R + 1e-10 * np.eye(2)
            step, k = np.linalg.solve(H, g), 1.0
            while obj(b - k * step) > obj(b) and k > 1e-6:
                k /= 2
            b = b - k * step
            if abs(k * step).max() < 1e-8:
                break
        return b[0] - b[1] * mu / sd, b[1] / sd

    # ---- group quantities -------------------------------------------------------------
    def mean(self, mask):
        i = np.flatnonzero(mask)
        return np.average(self.y[i], weights=self.wd[i]) if len(i) else np.nan

    def rho(self, mode):
        D = self.D
        w = D.gen_weights(self.wm, (D.m["mode"] == mode).to_numpy() & D.train)
        return np.average(self.ym, weights=w) if w.sum() else np.nan

    def detection(self, model):
        D = self.D
        w = self.wm * D.is_draft * (D.m.model == model).to_numpy()
        return np.average(self.ym, weights=w) if w.sum() else np.nan

    def _balance(self, mask):
        """Weights that give the baseline the cell composition of the group."""
        D, n = self.D, len(self.D.fl_names)
        g = np.bincount(D.df_[mask], self.wd[mask], n)
        b = np.bincount(D.df_[D.base], self.wd[D.base], n)
        r = np.divide(g, b, out=np.zeros(n), where=b > 0)
        return np.where(D.base, self.wd * r[D.df_], 0)

    def naive(self, mask):
        """Raw likelihood estimate, and the share after inverting the group's own calibration curve."""
        D, wb = self.D, self._balance(mask)
        h = np.flatnonzero(wb)

        def mle(z, w):
            z = np.clip(z, -500, 500)
            # d/da log(1 - a + a r) = (r - 1) / (1 - a + a r), written to avoid overflow
            pos = z > 0
            e = np.exp(-abs(z))
            lo, hi = 0.0, 1.0
            for _ in range(40):
                a = (lo + hi) / 2
                g = np.where(pos, (1 - e) / ((1 - a) * e + a), (e - 1) / (1 - a + a * e))
                lo, hi = (a, hi) if (w * g).sum() > 0 else (lo, a)
            return (lo + hi) / 2
        raw = mle(self.zd[mask], self.wd[mask])
        z = np.r_[self.zd[h], self.zm]
        wh, wm = wb[h] / wb[h].sum(), self.wD / self.wD.sum()
        lo, hi = 0.0, 1.0
        for _ in range(20):
            a = (lo + hi) / 2
            lo, hi = (a, hi) if mle(z, np.r_[wh * (1 - a), wm * a]) < raw else (lo, a)
        return raw, (lo + hi) / 2

    def three(self, mask, mode, bins=(10, 6)):
        """Drafted and polished shares from binned densities of the two scores (EM).

        The split depends on how heavily polished text was polished, which nobody observes, so
        this is run once per assumed intensity and the results are read as a range.
        """
        D, wb = self.D, self._balance(mask)
        wP = D.gen_weights(self.wm, (D.m["mode"] == mode).to_numpy() & D.train)
        # Edges from human and machine scores together, so that all three components are resolved.
        cut = lambda h, m, k: np.unique(np.r_[np.quantile(h, np.linspace(0, 1, k // 2 + 2)[1:-1]),
                                              np.quantile(m, np.linspace(0, 1, k // 2 + 1)[1:-1])])
        e1 = cut(self.zd[D.ref], self.zm[D.train], bins[0])
        e2 = cut(self.pd[D.ref], self.pm[D.train], bins[1])
        n2 = len(e2) + 1
        n = (len(e1) + 1) * n2
        cd = np.searchsorted(e1, self.zd) * n2 + np.searchsorted(e2, self.pd)
        cm = np.searchsorted(e1, self.zm) * n2 + np.searchsorted(e2, self.pm)

        def dens(c, w):
            h = np.bincount(c, w, n)
            size = w.sum() ** 2 / (w ** 2).sum()
            return (h / h.sum() * size + 0.5) / (size + 0.5 * n)
        F = np.stack([dens(cd, wb), dens(cm, self.wD), dens(cm, wP)])
        g = np.bincount(cd[mask], self.wd[mask], n)
        g, pi = g / g.sum(), np.array([0.9, 0.05, 0.05])
        for _ in range(2000):
            r = pi[:, None] * F
            new = (r / r.sum(0) * g).sum(1)
            if abs(new - pi).max() < 1e-7:
                break
            pi = new
        return pi[1], pi[2]


# ---- time series and regression -----------------------------------------------------------
def monthly(S):
    """Weighted cell counts and sums by priority month for the main sample."""
    i = np.flatnonzero(S.D.d.main.to_numpy())
    mo = S.D.d.month.to_numpy()[i]
    m0 = mo.min()
    return mo - m0, m0, i


def _design(t, null):
    return np.c_[np.ones(len(t)), t] if null == "linear" else np.ones((len(t), 1))


def candidates(cnt, trim=0.10):
    """Interior break months, leaving a share `trim` of documents on each side."""
    c = np.cumsum(cnt) / cnt.sum()
    return np.flatnonzero((c >= trim) & (c <= 1 - trim))


def kink_date(S, null="constant"):
    mo, m0, i = monthly(S)
    n = mo.max() + 1
    raw = np.bincount(mo, minlength=n)
    w, wy = np.bincount(mo, S.wd[i], n), np.bincount(mo, S.wd[i] * S.y[i], n)
    t, X = np.arange(n, dtype=float), _design(np.arange(n), null)
    ybar = np.divide(wy, w, out=np.zeros(n), where=w > 0)
    best = None
    for k in candidates(raw):
        A = np.c_[X, np.maximum(t - k, 0)]
        b = np.linalg.lstsq(A.T @ (A * w[:, None]), A.T @ wy, rcond=None)[0]
        r = (w * (ybar - A @ b) ** 2).sum()
        if best is None or r < best[0]:
            best = (r, k)
    return best[1] + m0


def sup_test(S, null="linear", margin=C.MIN_SLOPE, reps=1999, seed=0):
    """Test for an upward change of slope at an unknown month, clustered by applicant.

    H0: no month brings a slope increase above `margin` (share per year). margin=0 gives the
    ordinary one-sided sup test.

    The linear null with the margin is the main test: human text may drift steadily, and tiny
    departures from a straight line do not count. With margin 0 they are rejected in large samples.

    Null distribution: wild cluster bootstrap (Rademacher) with null-imposed residuals.
    The month with the largest statistic is not reported, because it is pulled towards months
    where the variance is small; `kink_date` estimates the date by least squares.
    """
    mo, m0, i = monthly(S)
    n, y, w = mo.max() + 1, S.y[i], S.wd[i]
    raw, t = np.bincount(mo, minlength=n), np.arange(n, dtype=float)
    W, X = np.bincount(mo, w, n), _design(np.arange(n), null)
    XX = np.linalg.pinv(X.T @ (X * W[:, None]))
    e = y - (X @ (XX @ (X.T @ np.bincount(mo, w * y, n))))[mo]
    ks = candidates(raw)
    Z = np.maximum(t[:, None] - ks, 0)
    Z = Z - X @ (XX @ (X.T @ (Z * W[:, None])))
    cl = np.unique(S.D.dc[i], return_inverse=True)[1]
    G = sp.csr_matrix((w * e, (cl, mo)), (cl.max() + 1, n))
    score = np.asarray(G @ Z)                     # cluster x candidate month
    se = np.sqrt((score ** 2).sum(0))
    den = (Z ** 2 * W[:, None]).sum(0)            # score.sum(0) / den is the slope change per month
    tstat = (score.sum(0) - margin / 12 * den) / se
    rng = np.random.default_rng(seed)
    boot = np.array([np.max((rng.integers(0, 2, len(score)) * 2 - 1) @ score / se) for _ in range(reps)])
    stat = np.max(tstat)
    return dict(null=null, margin_per_year=margin, sup_t=stat, p=(1 + (boot >= stat).sum()) / (reps + 1), critical_5pct=np.quantile(boot, .95),
                documents=len(i), clusters=len(score))


def month_name(m):
    return f"{int(m) // 12}-{int(m) % 12 + 1:02d}"


def adjusted(S):
    """Differences in the post-release change between groups: one at a time, and jointly.

    Each model has half-year effects, group levels, and group x post terms. The group x post
    coefficients are the differences in share relative to the reference group.
    """
    d = S.D.d
    i = np.flatnonzero(d.main.to_numpy())
    d = d.iloc[i]
    y, w, post = S.y0[i], S.wd[i], d.post.to_numpy(float)
    per = pd.get_dummies(d.period).to_numpy(float)
    blocks = {
        "location": ("nonUS", d["loc"]), "size": ("large", d["size"]),
        "cpc": ("G", d.cpc), "type": ("no_priority", d.type)}
    cols = {b: {v: (s == v).to_numpy(float) for v in sorted(s.unique()) if v != ref} for b, (ref, s) in blocks.items()}
    out = {}
    for name, use in [(b, [b]) for b in blocks] + [("joint", list(blocks))]:
        g = [(b, v, x) for b in use for v, x in cols[b].items()]
        A = np.c_[per, *(x for _, _, x in g), *(x * post for _, _, x in g)]
        b = np.linalg.lstsq(A.T @ (A * w[:, None]), A.T @ (w * y), rcond=None)[0]
        for (bl, v, _), c in zip(g, b[-len(g):]):
            out[("joint" if name == "joint" else "single", f"{bl}: {v} - {blocks[bl][0]}")] = c
    return out
