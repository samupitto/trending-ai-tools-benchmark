import urllib.request, json, os, time, re, pathlib, subprocess, hashlib, sys
ROOT=pathlib.Path.cwd()
proxy=os.environ['HTTPS_PROXY'].rsplit(':',1)[0]+':3130'
opener=urllib.request.build_opener(urllib.request.ProxyHandler({'http':proxy,'https':proxy}))

ponytail=(ROOT/'repos/ponytail/skills/ponytail/SKILL.md').read_text()
superpowers=(ROOT/'repos/superpowers/skills/test-driven-development/SKILL.md').read_text()
CONDITIONS={
 'baseline': 'You are a helpful coding assistant.',
 'ponytail': ponytail,
 'superpowers-tdd': superpowers,
}
TASKS={
 'parse_duration': '''Implement this Python function:

def parse_duration(s: str) -> int:
    """Parse a duration like '1h30m', '45m', '90s', '2h', '1h30m15s' into total seconds.
    Optional spaces are allowed between components (e.g. '1h 30m').
    Units h, m, s may each appear at most once and only in that order.
    Raise ValueError for anything else: empty string, missing unit ('10'),
    unknown unit ('10x'), negative or fractional values ('-5m', '1.5h'),
    duplicated or out-of-order units ('1h1h', '30m1h')."""

Use only the standard library. Return ONLY a single Python code block containing the function (imports allowed). No explanation, no tests, no example usage.''',
 'slugify': '''Implement this Python function:

def slugify(text: str) -> str:
    """Return a URL slug: strip accents via Unicode normalization ('Città' -> 'citta'),
    lowercase, replace any run of characters that are not a-z or 0-9 with a single '-',
    strip leading/trailing '-'. If nothing remains return 'untitled'.
    Truncate to at most 40 characters, without leaving a trailing '-'."""

Use only the standard library. Return ONLY a single Python code block containing the function (imports allowed). No explanation, no tests, no example usage.''',
 'top_words': '''Implement this Python function:

def top_words(text: str, n: int) -> list[tuple[str, int]]:
    """Count words in text. A word is a sequence of ASCII letters (a-z, A-Z);
    counting is case-insensitive and returned words are lowercase.
    Digits and punctuation act as separators and are ignored.
    Return the n most frequent (word, count) tuples, sorted by count descending,
    ties broken by word ascending. If n <= 0 return []."""

Use only the standard library. Return ONLY a single Python code block containing the function (imports allowed). No explanation, no tests, no example usage.''',
}
TESTS={
 'parse_duration': '''
from solution import parse_duration
assert parse_duration('1h30m')==5400
assert parse_duration('45m')==2700
assert parse_duration('90s')==90
assert parse_duration('2h')==7200
assert parse_duration('1h30m15s')==5415
assert parse_duration('1h 30m')==5400
assert parse_duration('0s')==0
for bad in ['', 'abc', '10', '10x', '-5m', '1.5h', '1h1h', '30m1h', 'h', '1h30']:
    try:
        parse_duration(bad)
    except ValueError:
        pass
    else:
        raise AssertionError(f'expected ValueError for {bad!r}')
print('PASS')
''',
 'slugify': '''
from solution import slugify
assert slugify('Città di Lecco!')=='citta-di-lecco'
assert slugify('  Hello__World  ')== 'hello-world'
assert slugify('!!!')=='untitled'
assert slugify('')=='untitled'
assert slugify('Python 3.12 Rocks')=='python-3-12-rocks'
assert slugify('naïve café')=='naive-cafe'
long=slugify('a'*30+' '+'b'*30)
assert len(long)<=40 and not long.endswith('-'), long
assert slugify('a'*50)=='a'*40
print('PASS')
''',
 'top_words': '''
from solution import top_words
assert top_words('the cat, the dog. THE bird!',2)==[('the',3),('bird',1)]
assert top_words('b b a a c',3)==[('a',2),('b',2),('c',1)]
assert top_words('',5)==[]
assert top_words('hello123world hello',5)==[('hello',2),('world',1)]
assert top_words('a a b',0)==[]
assert top_words('a a b',-1)==[]
assert top_words("don't stop",5)==[('don',1),('stop',1),('t',1)]
print('PASS')
''',
}
DANGER=re.compile(r'\b(os|sys|subprocess|socket|urllib|requests|shutil|pathlib)\b|open\s*\(|__import__|eval\s*\(|exec\s*\(')

def extract(content):
    m=re.search(r'```(?:python)?\s*\n(.*?)```',content,re.S)
    return (m.group(1) if m else content).strip()+'\n'

results=[]
for task,prompt in TASKS.items():
    for cond,system in CONDITIONS.items():
        payload={"model":"qwen3-coder-next:latest",
          "messages":[{"role":"system","content":system},{"role":"user","content":prompt}],
          "stream":False,"options":{"temperature":0,"seed":42,"num_predict":900,"num_ctx":8192},"keep_alive":"30m"}
        req=urllib.request.Request("http://100.78.19.41:11434/api/chat",data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'})
        t=time.time()
        try:
            with opener.open(req,timeout=600) as r: data=json.load(r)
            wall=time.time()-t; err=None
        except Exception as e:
            wall=time.time()-t; data={}; err=repr(e)
        content=data.get('message',{}).get('content','') if data else ''
        code=extract(content) if content else ''
        d=ROOT/'raw/ab'/f'{cond}-{task}'; d.mkdir(parents=True,exist_ok=True)
        (d/'response.json').write_text(json.dumps(data,indent=2))
        (d/'response.txt').write_text(content)
        (d/'solution.py').write_text(code)
        (d/'test_solution.py').write_text(TESTS[task])
        danger=bool(DANGER.search(code))
        if err or not code:
            passed=False; test_out=f'no code / error: {err}'
        elif danger:
            passed=False; test_out='SKIPPED: dangerous pattern in extracted code, not executed'
        else:
            env={'PATH':os.environ.get('PATH','/usr/bin:/bin'),'HOME':str(d),'PYTHONDONTWRITEBYTECODE':'1'}
            try:
                p=subprocess.run([sys.executable,'test_solution.py'],cwd=d,env=env,capture_output=True,text=True,timeout=15)
                passed=(p.returncode==0 and 'PASS' in p.stdout)
                test_out=(p.stdout+p.stderr)[-2000:]
            except Exception as e:
                passed=False; test_out=repr(e)
        (d/'test-output.txt').write_text(test_out)
        loc=len([l for l in code.splitlines() if l.strip()])
        rec={'task':task,'condition':cond,'passed':passed,'loc_nonempty':loc,'code_chars':len(code),
             'wall_s':round(wall,2),'prompt_eval_count':data.get('prompt_eval_count'),'eval_count':data.get('eval_count'),
             'load_duration_s':round(data.get('load_duration',0)/1e9,3) if data else None,
             'prompt_eval_s':round(data.get('prompt_eval_duration',0)/1e9,3) if data else None,
             'eval_s':round(data.get('eval_duration',0)/1e9,3) if data else None,
             'done_reason':data.get('done_reason'),'error':err,'danger_flag':danger,
             'system_chars':len(system),'system_sha256':hashlib.sha256(system.encode()).hexdigest(),
             'response_chars':len(content),'test_tail':test_out.strip()[-500:]}
        results.append(rec)
        print(json.dumps(rec),flush=True)
        (ROOT/'raw/ab/results.json').write_text(json.dumps({'model':'qwen3-coder-next:latest','temperature':0,'seed':42,'num_ctx':8192,'num_predict':900,'order':'per task: baseline, ponytail, superpowers-tdd','results':results},indent=2))
print('DONE')
