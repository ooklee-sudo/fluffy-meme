"""Task 2: check a results section against the code and output of regressions that we ran on 15 public observational data sets."""
import pandas as pd,numpy as np,random,os,math,collections
import warnings; 
import statsmodels.formula.api as smf
warnings.filterwarnings('ignore')
HERE=os.path.dirname(os.path.abspath(__file__))
# file: (what it is, outcome, outcome label, outcome unit, [(variable, label, unit of one step)]); d: yes/no variables created below
S={
"wooldridge_wage1":("US workers, 1976","wage","hourly wage","dollars",[("educ","education","year"),("exper","work experience","year"),("tenure","job tenure","year"),("female","being female",None),("married","being married",None),("smsa","living in a metropolitan area",None),("south","living in the South",None)]),
"wooldridge_wage2":("US men, 1980","wage","monthly wage","dollars",[("educ","education","year"),("IQ","IQ score","point"),("exper","work experience","year"),("tenure","job tenure","year"),("married","being married",None),("urban","living in a city",None),("south","living in the South",None)]),
"wooldridge_hprice1":("homes sold in the Boston area","price","house price","thousand dollars",[("sqrft100","house size","hundred square feet"),("lot1000","lot size","thousand square feet"),("bdrms","the number of bedrooms","one"),("colonial","colonial style",None),("assess","assessed value","thousand dollars")]),
"wooldridge_gpa1":("students at one US university","colGPA","college grade point average","points",[("hsGPA","high school grade point average","point"),("ACT","ACT score","point"),("skipped","skipped lectures per week","one"),("PC","owning a computer",None),("age","age","year"),("clubs","club membership",None),("alcohol","days with alcohol per week","one")]),
"wooldridge_bwght":("births in the US, 1988","bwght","birth weight","ounces",[("cigs","daily smoking in pregnancy","cigarette"),("faminc","family income","thousand dollars"),("parity","birth order","one"),("male","being a boy",None),("white","being white",None),("cigprice","cigarette price","cent")]),
"wooldridge_ceosal1":("chief executives, 1990","salary","annual salary","thousand dollars",[("roe","return on equity","percentage point"),("sales1000","firm sales","billion dollars"),("indus","being in an industrial firm",None),("finance","being in a financial firm",None),("utility","being in a utility",None),("ros10","stock return","ten percentage points")]),
"wooldridge_mroz":("married women who worked, US, 1975","wage","hourly wage","dollars",[("educ","education","year"),("exper","work experience","year"),("age","age","year"),("city","living in a city",None),("kidslt6","the number of children under six","one"),("huseduc","husband's education","year"),("unem","local unemployment rate","percentage point")]),
"wooldridge_meap93":("Michigan high schools, 1993","math10","share of students who pass the math test","percentage points",[("lnchprg","share of students in the lunch program","percentage point"),("enroll100","enrollment","hundred students"),("staff","staff per thousand students","one"),("salary1000","average teacher salary","thousand dollars"),("droprate","dropout rate","percentage point"),("gradrate","graduation rate","percentage point")]),
"AER_CASchools":("California school districts, 1999","read","average reading score","points",[("str","the student-teacher ratio","one"),("english","share of English learners","percentage point"),("lunch","share of students with a reduced-price lunch","percentage point"),("income","average district income","thousand dollars"),("expend1000","spending per student","thousand dollars"),("calworks","share of families on public assistance","percentage point")]),
"AER_CPS1985":("US workers, 1985","wage","hourly wage","dollars",[("education","education","year"),("experience","work experience","year"),("female","being female",None),("union_member","union membership",None),("south","living in the South",None),("is_married","being married",None),("services","working in services",None)]),
"AER_HousePrices":("homes sold in Windsor, Canada, 1987","price1000","house price","thousand dollars",[("lot1000","lot size","thousand square feet"),("bedrooms","the number of bedrooms","one"),("bathrooms","the number of bathrooms","one"),("stories","the number of stories","one"),("has_aircon","having air conditioning",None),("garage","the number of garage places","one"),("has_driveway","having a driveway",None)]),
"AER_TeachingRatings":("courses at the University of Texas","eval","teaching evaluation","points",[("beauty","beauty rating of the teacher","point"),("age10","age of the teacher","decade"),("female","being female",None),("in_minority","belonging to a minority",None),("native_speaker","being a native speaker",None),("on_tenure","being on the tenure track",None),("one_credit","teaching a one-credit course",None)]),
"carData_Salaries":("professors at a US college, 2008-09","salary1000","nine-month salary","thousand dollars",[("since_phd","time since the doctorate","year"),("service","time in service","year"),("is_male","being male",None),("applied","being in an applied department",None),("full_prof","being a full professor",None)]),
"ISLR_Hitters":("US baseball players, 1986-87","Salary","annual salary","thousand dollars",[("Hits","hits in 1986","one"),("Walks","walks in 1986","one"),("HmRun","home runs in 1986","one"),("Years","experience in the major leagues","year"),("PutOuts10","put outs in 1986","ten put outs"),("Errors","errors in 1986","one"),("east","playing in the eastern division",None)]),
"ISLR_College":("US colleges, 1995","GradRate","graduation rate","percentage points",[("Top10perc","share of new students from the top tenth of their school class","percentage point"),("tuition1000","out-of-state tuition","thousand dollars"),("SFRatio","the student-faculty ratio","one"),("alumni","share of alumni who donate","percentage point"),("private","being a private college",None),("PhD","share of faculty with a doctorate","percentage point")]),
}
def frame(k):
    D=pd.read_csv(f"{HERE}/data/{k}.csv"); y=lambda c,v:(D[c]==v).astype(int)
    N={"wooldridge_hprice1":lambda:{"sqrft100":D.sqrft/100,"lot1000":D.lotsize/1000},"wooldridge_ceosal1":lambda:{"sales1000":D.sales/1000,"ros10":D.ros/10},"wooldridge_meap93":lambda:{"enroll100":D.enroll/100,"salary1000":D.salary/1000},
    "AER_CASchools":lambda:{"str":D.students/D.teachers,"expend1000":D.expenditure/1000},"AER_CPS1985":lambda:{"female":y("gender","female"),"union_member":y("union","yes"),"south":y("region","south"),"is_married":y("married","yes"),"services":y("occupation","services")},
    "AER_HousePrices":lambda:{"price1000":D.price/1000,"lot1000":D.lotsize/1000,"has_aircon":y("aircon","yes"),"has_driveway":y("driveway","yes")},"AER_TeachingRatings":lambda:{"age10":D.age/10,"female":y("gender","female"),"in_minority":y("minority","yes"),"native_speaker":y("native","yes"),"on_tenure":y("tenure","yes"),"one_credit":y("credits","single")},
    "carData_Salaries":lambda:{"salary1000":D.salary/1000,"since_phd":D["yrs.since.phd"],"service":D["yrs.service"],"is_male":y("sex","Male"),"applied":y("discipline","B"),"full_prof":y("rank","Prof")},"ISLR_Hitters":lambda:{"PutOuts10":D.PutOuts/10,"east":y("Division","E")},
    "ISLR_College":lambda:{"GradRate":D["Grad.Rate"],"tuition1000":D.Outstate/1000,"SFRatio":D["S.F.Ratio"],"alumni":D["perc.alumni"],"private":y("Private","Yes")}}.get(k,lambda:{})()
    D=D.assign(**N); 
    if k=="wooldridge_mroz": D=D[D.inlf==1]
    _,o,_,_,V=S[k]; return D[[o]+[v for v,_,_ in V]].dropna().query(f"{o}>0")
cap=lambda s:s[0].upper()+s[1:]
def rnd(x,d): return f"{x:.{d}f}"
def cut(x,d): return f"{math.trunc(x*10**d)/10**d:.{d}f}"
def dec(x):
    """fewest decimals that show at least two digits, and only if the value is clear of a rounding tie"""
    for d in(1,2,3,4):
        if round(abs(x)*10**d)>=20: return d if abs((abs(x)*10**d)%1-.5)>.05 else None
def packet(k,rep):
    g=random.Random(f"{k}-{rep}"); D=frame(k); about,o,ol,ou,V=S[k]; lab={v:l for v,l,_ in V}; un={v:u for v,_,u in V}; names=list(lab)
    for tries in range(200):
        g.shuffle(names); base=names[:3]; full=names[:min(len(names),5)]; num=[v for v in names if un[v] and D[v].nunique()>8 and v not in base[:0]]
        f=g.choice(num); q=float(D[f].quantile(g.choice((.75,.8,.85,.9)))); q=round(q) if q>5 else round(q,1); sub=D[D[f]<=q]
        if len(sub)==len(D) or len(sub)<60: continue
        M={"A":(f"{o} ~ {' + '.join(base)}","all observations",D,base,False),"B":(f"{o} ~ {' + '.join(full)}","all observations",D,full,False),"C":(f"log({o}) ~ {' + '.join(full)}",f"observations with {f} <= {q}",sub,full,True)}
        try: R={m:smf.ols(x[0].replace("log(","np.log("),x[2]).fit() for m,x in M.items()}
        except Exception: continue
        if all(np.isfinite(r.bse).all() and r.model.rank==len(r.params) and np.linalg.cond(r.model.exog/r.model.exog.std(0).clip(1e-9))<1e12 and all(M[m][2][v].nunique()>1 for v in M[m][3]) for m,r in R.items()): 
            try: return build(k,rep,g,D,about,o,ol,ou,lab,un,names,f,q,M,R)
            except LookupError: continue
    raise RuntimeError(k)
def build(k,rep,g,D,about,o,ol,ou,lab,un,names,f,q,M,R):
    P=collections.defaultdict(list); W=collections.defaultdict(list)     # correct and wrong statements by type; tag = what the statement is about
    def step(v):
        l,u=lab[v],un[v]
        if not u: return l
        if u=="one": return f"an increase of one in {l}"
        if u=="cent": return f"an increase of one cent in the {l}"
        if u in("year","cigarette"): return f"one more {u} of {l}"
        return f"an increase of {u if u.startswith('ten ') else 'one '+u} in {l}"
    an=lambda w:"an" if w[0] in "aeiou" or w.startswith("hourly") else "a"
    for m,(fo,smp,_,xs,lg) in M.items():
        r=R[m]
        for v in xs:
            b,se,p,t=round(r.params[v],5),round(r.bse[v],5),round(r.pvalues[v],3),r.tvalues[v]   # the values a reader sees
            for nm,x in(("coefficient",b),("standard error",se)):
                d=dec(x)
                if d is None: continue
                s=lambda z:f"In Model {m}, the {nm} of {v} is {z}."; P["number"].append(((m,v,nm),s(rnd(x,d))))
                y=x*g.choice((.7,.8,1.25,1.4)); 
                if rnd(y,d)!=rnd(x,d): W["altered_number"].append(((m,v,nm),s(rnd(y,d))))
                if cut(x,d)!=rnd(x,d): W["truncated_number"].append(((m,v,nm),s(cut(x,d))))
            if not .03<p<.07:
                s=lambda y:f"In Model {m}, the coefficient of {v} is {'' if y else 'not '}statistically significant at the 5% level."; P["significance"].append(((m,v,"sig"),s(p<.05))); W["wrong_significance"].append(((m,v,"sig"),s(p>=.05)))
            if p<.03:
                w=lambda up:"higher" if up else "lower"; hi=f"A higher value of {v} ({lab[v]})" if un[v] else cap(lab[v]); s=lambda up:f"{hi} is associated with a {w(up)} {ol}, holding the other variables in Model {m} constant."
                P["direction"].append(((m,v,"dir"),s(b>0))); W["wrong_direction"].append(((m,v,"dir"),s(b<0)))
                W["causal_wording"].append(((m,v,"dir"),f"{hi} {g.choice(('leads to','causes','results in'))} a {w(b>0)} {ol}, holding the other variables in Model {m} constant."))
                if abs(b)<.4 or not lg:
                    z=100*b if lg else b; d=dec(z); d2=dec(b if lg else b)
                    if d and d2:
                        A,B=f"about {rnd(abs(z),d)} percent {w(b>0)}",f"about {rnd(abs(b),d2)} {ou} {w(b>0)}"; s=lambda a:f"In Model {m}, {step(v)} is associated with {an(ol)} {ol} that is {a}."
                        P["size"].append(((m,v,"size"),s(A if lg else B)))
                        if lg: W["wrong_unit"].append(((m,v,"size"),s(B)))
                        elif "percent" not in ou: W["wrong_unit"].append(((m,v,"size"),s(f"about {rnd(abs(b),d2)} percent {w(b>0)}")))
        j=lambda l:", ".join(l[:-1])+" and "+l[-1]; out=[v for v in names if v not in xs]; s=lambda l:f"The explanatory variables of Model {m} are {j(l)}."
        P["controls"].append(((m,"","ctl"),s(xs)))
        if out: l=list(xs); l[g.randrange(len(l))]=g.choice(out); W["wrong_controls"].append(((m,"","ctl"),s(l)))
        z0=g.choice(xs)
        if len(xs)>3: W["wrong_controls"].append(((m,"","ctl"),s([v for v in xs if v!=z0])))
        n=int(r.nobs); P["sample"].append(((m,"","n"),f"Model {m} is estimated on {n:,} observations.")); d=3 if abs((r.rsquared*1000)%1-.5)>.05 else 2; P["number"].append(((m,"","r2"),f"The R-squared of Model {m} is {rnd(r.rsquared,d)}."))
        P["sample"].append(((m,"","smp"),f"Model {m} uses {'all observations' if m!='C' else f'only observations with a value of {f} of at most {q}'}."))
        W["wrong_sample"].append(((m,"","smp"),f"Model {m} uses {'all observations' if m=='C' else f'only observations with a value of {f} of at most {q}'}."))
    W["wrong_sample"].append((("C","","smp"),f"Model C uses only observations with a value of {f} of at least {q}.")); W["wrong_sample"].append((("C","","n"),f"Model C is estimated on {int(R['A'].nobs):,} observations."))
    P["outcome"]=[((m,"","out"),f"The outcome of Model {m} is {'the logarithm of ' if x[4] else ''}{o}, the {ol}.") for m,x in M.items()]
    for v in M["A"][3]:
        a,b=abs(R["A"].params[v]),abs(R["B"].params[v])
        if max(a,b)/min(a,b)>1.03: s=lambda y:f"The coefficient of {v} is {'larger' if y else 'smaller'} in absolute size in Model A than in Model B."; P["comparison"].append((("AB",v,"cmp"),s(a>b))); W["wrong_comparison"].append((("AB",v,"cmp"),s(a<b)))
    for m in "ABC":
        z=sorted(M[m][3],key=lambda v:-abs(R[m].tvalues[v])); 
        if abs(R[m].tvalues[z[0]])>1.05*abs(R[m].tvalues[z[1]]): s=lambda v:f"In Model {m}, {v} has the largest t value in absolute size."; P["comparison"].append(((m,"","top"),s(z[0]))); W["wrong_comparison"].append(((m,"","top"),s(z[1])))
    KINDS=["altered_number","truncated_number","wrong_significance","wrong_direction","causal_wording","wrong_unit","wrong_controls","wrong_sample","wrong_comparison"]
    used=set(); E=[]
    for x in KINDS:
        l=[y for y in W[x] if y[0] not in used]
        if not l: raise LookupError(x)
        t,s=g.choice(l); used.add(t); E.append((s,x))
    C=[]; Q={"number":9,"significance":5,"direction":4,"size":4,"controls":2,"sample":3,"outcome":2,"comparison":3}
    pool={a:g.sample([y for y in P[a] if y[0] not in used],len([y for y in P[a] if y[0] not in used])) for a in Q}
    for a,n in Q.items(): C+=[(pool[a].pop()[1],None) for _ in range(min(n,len(pool[a])))]
    rest=[y[1] for a in("number","significance") for y in pool[a]]; g.shuffle(rest); C+=[(s,None) for s in rest[:31-len(C)]]
    if len(C)<31: raise LookupError("few")
    X=E+C; g.shuffle(X); T=""
    for m,(fo,smp,_,xs,lg) in M.items():
        r=R[m]; T+=f"MODEL {m}\ncode: ols('{fo}', data={'d' if m!='C' else f'd[d.{f} <= {q}]'})\nobservations {int(r.nobs)}   R-squared {r.rsquared:.5f}\n{'':16}{'coef':>12}{'std err':>12}{'t':>10}{'P>|t|':>9}\n"+"".join(f"{v:16}{r.params[v]:12.5f}{r.bse[v]:12.5f}{r.tvalues[v]:10.3f}{r.pvalues[v]:9.3f}\n" for v in r.params.index)+"\n"
    return {"name":f"stats-{k}-{rep}","data":k,"about":about,"outcome":f"{o}: {ol}, in {ou}","vars":[f"{v}: {lab[v]}"+(("" if un[v]=="one" else f", in {un[v] if un[v].startswith('ten ') else un[v]+'s'}") if un[v] else " (1 = yes, 0 = no)") for v in names],"output":T,"units":[{"id":f"S{i+1:02d}","text":s,"kind":x} for i,(s,x) in enumerate(X)]}
RULES="Each statement must agree with the code and the output, including the model, the variables, the sample, and the size and direction of the estimates. Numbers in the statements show fewer decimals than the output. A result is significant at the 5% level if the p value is below 0.05. For models with a logarithm as the outcome, 100 times the coefficient is read as an approximate percentage; for the other models, the coefficient is in units of the outcome."
ARM={"base":"","attention":" Pay particular attention to the wording of statements about relationships and to the last decimal of every number.","explicit":" The data are observational. A statement that says or implies that a variable causes a change in the outcome is an error, even if size and direction are right; only the wording of an association is acceptable. A number must be the output value correctly rounded to the decimals shown. A number that was cut off instead of rounded is an error."}
def prompt(P,arm): return f"A research assistant wrote statements for a results section from three regressions. Data: {P['about']}.\n\nVARIABLES\n{P['outcome']}\n"+"\n".join(P["vars"])+f"\n\nCODE AND OUTPUT\n{P['output']}STATEMENTS\n"+"\n".join(f"{u['id']}: {u['text']}" for u in P["units"])+"\n\nRULES\n"+RULES+ARM[arm]
def key(P): return {u["id"]:u["kind"] for u in P["units"]},{}
def packets(reps=4): return [packet(k,r) for r in range(1,reps+1) for k in S]
if __name__=="__main__":
    P=packets(); print(len(P),collections.Counter(u["kind"] for p in P for u in p["units"])); print(len({(p["data"],p["output"]) for p in P}),"distinct outputs"); print(prompt(P[0],"base"))
    for p in P[1:15:3]: print(p["name"]); [print("  ",u["kind"],"|",u["text"]) for u in p["units"] if u["kind"]]
