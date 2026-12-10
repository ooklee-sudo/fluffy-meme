"""LLM intensity oracle: rate the 1,600 coarse states (Appendix B instruction) through the OpenRouter API.

Each run shuffles all 1,600 states with its own seed and splits them into ten batches of 160, so item order and
batch composition differ between runs. Raw responses are stored next to the tables for auditing.

usage: python3 rate_llm.py <model> <run_id> [<run_id> ...]
writes results/llm/table_<tag>_r<run>.json  (state -> rating) and results/llm/raw_<tag>_r<run>.jsonl
"""
import json, os, re, sys, time, random
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from poisson_sns import all_coarse_states, PERIODS, EMOTIONS

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'results', 'llm')
API = 'https://openrouter.ai/api/v1/chat/completions'
PERSONA_TEXT = (
    'an early adopter who likes to be among the first to discover and share new things',
    'a cynic who is skeptical of hype and tends to argue in the comments',
    'a trend follower who mostly reshares what is already popular',
    'a lurker who reads much more than they write and rarely posts',
    'a news junkie who follows current events closely and posts about them often',
)
INSTRUCTION = (
    'You are one independent rater for a simulation study. Each of the {k} items describes a virtual social-media '
    'user (persona) and their current situation. For each item, act as the user\'s behavior controller and rate on a '
    'real-valued scale from 0.0 to 5.0 the urge (Intensity) this user feels, within the next hour, to write a new post '
    'or leave a comment on the social networking service (SNS). Use one decimal place. Judge each item on its own '
    'content; use the full range where appropriate. Do not write code, formulas or scripts to compute scores; judge '
    'each item yourself. Return only a JSON object that maps each item identifier to its rating.')
LEVEL = ('low', 'medium', 'high')


def item_text(st):
    period, persona, emo, ncap, lvl, notif = st
    if ncap == 0:
        tl = 'no posts on topics of interest appeared in the feed within the last hour'
    else:
        cnt = {1: '1 post', 2: '2 posts', 3: '3 or more posts'}[ncap]
        tl = f'{cnt} on topics of interest appeared in the feed within the last hour (the latest concerns a topic of {LEVEL[lvl]} interest)'
    return (f'Persona: {PERSONA_TEXT[persona]}. Time of day: {PERIODS[period]}. Current emotion: {EMOTIONS[emo]}. '
            f'Timeline update: {tl}. Notifications: {"present (someone replied to or reshared their content)" if notif else "none"}.')


def call(model, prompt, tries=6):
    body = json.dumps(dict(model=model, messages=[{'role': 'user', 'content': prompt}], temperature=1.0,
                           max_tokens=32000)).encode()
    for k in range(tries):
        try:
            req = urllib.request.Request(API, data=body, headers={'Authorization': 'Bearer ' + os.environ.get('OPENROUTER_API_KEY', 'dummy'),
                                                                  'Content-Type': 'application/json'})
            with urllib.request.urlopen(req, timeout=300) as r:
                d = json.load(r)
            return d['choices'][0]['message']['content'], d.get('usage', {})
        except Exception as e:
            print('retry', k, repr(e)[:200], flush=True); time.sleep(5 * (k + 1))
    raise RuntimeError('API failed')


def parse(text, k):
    m = re.search(r'\{.*\}', text, re.S)
    d = json.loads(m.group(0))
    out = {}
    for key, v in d.items():
        idx = int(re.sub(r'\D', '', str(key)))
        out[idx] = float(v)
    assert set(out) == set(range(1, k + 1)), (len(out), k)
    return out


def rate_batch(model, batch):
    prompt = INSTRUCTION.format(k=len(batch)) + '\n\n' + '\n'.join(f'Item {j + 1}: {item_text(st)}' for j, st in enumerate(batch))
    for attempt in range(3):
        text, usage = call(model, prompt)
        try:
            r = parse(text, len(batch))
            return {json.dumps(list(st)): min(5.0, max(0.0, r[j + 1])) for j, st in enumerate(batch)}, text, usage
        except Exception as e:
            print('parse failure', repr(e)[:120], flush=True)
    raise RuntimeError('could not parse')


def run(model, run_id):
    tag = model.split('/')[-1]
    os.makedirs(OUT, exist_ok=True)
    path = os.path.join(OUT, f'table_{tag}_r{run_id}.json')
    if os.path.exists(path):
        return
    states = all_coarse_states()
    random.Random(1000 + run_id).shuffle(states)
    batches = [states[i:i + 160] for i in range(0, len(states), 160)]
    with ThreadPoolExecutor(5) as ex:
        res = list(ex.map(lambda b: rate_batch(model, b), batches))
    table, cost = {}, 0.0
    with open(os.path.join(OUT, f'raw_{tag}_r{run_id}.jsonl'), 'w') as fh:
        for b, (tab, text, usage) in enumerate(res):
            table.update(tab); cost += usage.get('cost', 0) or 0
            fh.write(json.dumps(dict(batch=b, states=list(tab), response=text, usage=usage)) + '\n')
    assert len(table) == 1600
    json.dump(table, open(path, 'w'))
    print(model, run_id, 'done; cost $%.3f' % cost, flush=True)


if __name__ == '__main__':
    for rid in sys.argv[2:]:
        run(sys.argv[1], int(rid))
