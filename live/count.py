# Counts what is on the board, straight from GitHub: accepted pull requests, languages and the tools found in my own projects.
# GH_TOKEN=... python count.py counts.json      (WITH_PRIVATE=1 also counts my private projects: numbers only, never their names)
import base64, json, os, pathlib, re, subprocess, sys, tempfile, urllib.request
from collections import Counter, defaultdict
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
ME, TOKEN, PRIVATE = 'FayazNoor', os.environ['GH_TOKEN'], os.environ.get('WITH_PRIVATE') == '1'
LANG = {'.py': 'Python', '.pyi': 'Python', '.ts': 'TypeScript', '.tsx': 'TypeScript', '.js': 'JavaScript', '.jsx': 'JavaScript', '.mjs': 'JavaScript', '.kt': 'Kotlin', '.rs': 'Rust', '.dart': 'Dart', '.go': 'Go', '.java': 'Java', '.cs': 'C#', '.cpp': 'C++', '.php': 'PHP', '.swift': 'Swift', '.sql': 'SQL'}
OWN = {'Jupyter Notebook': 'Python', 'PLpgSQL': 'SQL', **{v: v for v in LANG.values()}}
# group -> name on the board -> how the tool is written in imports and package files
TOOLS = {
 'AI agents and models': {'LangGraph': 'langgraph', 'LangChain': r'langchain\w*', 'OpenAI': 'openai|langchain_openai', 'Claude': r'anthropic\w*|langchain_anthropic|@anthropic-ai/.*', 'Gemini': r'google_genai|google_generativeai|langchain_google_genai|@google/gen.*', 'MCP': r'mcp|fastmcp|@modelcontextprotocol/.*', 'Hugging Face': r'transformers|huggingface_hub|sentence_transformers|langchain_huggingface', 'Ollama': r'ollama|langchain_ollama', 'Vector search': r'faiss\w*|chromadb|langchain_chroma|pgvector|qdrant_client'},
 'Machine learning and data': {'scikit-learn': 'sklearn|scikit_learn', 'pandas': 'pandas', 'NumPy': 'numpy', 'PyTorch': 'torch', 'TensorFlow': 'tensorflow|keras', 'NLTK': 'nltk', 'Matplotlib': 'matplotlib', 'Seaborn': 'seaborn', 'Plotly': 'plotly', 'OpenCV': r'cv2|opencv_python\w*', 'XGBoost': 'xgboost', 'Prophet': 'prophet', 'statsmodels': 'statsmodels'},
 'Databases': {'PostgreSQL': r'psycopg\w*|asyncpg|pg|postgres', 'Supabase': r'supabase\w*|@supabase/.*', 'Neo4j': r'neo4j\w*|langchain_neo4j', 'MongoDB': 'pymongo|motor|mongodb|mongoose', 'SQLite': r'sqlite3|aiosqlite|better_sqlite3|drift|sqflite', 'MySQL': r'mysql\w*|pymysql|mysqli', 'SQL Server': r'microsoft\.data\.sqlclient|system\.data\.sqlclient|pyodbc', 'SPARQL': 'rdflib|sparqlwrapper', 'Redis': 'redis|ioredis'},
 'Apps and web': {'React': 'react', 'Three.js': 'three', 'Vite': 'vite', 'FastAPI': 'fastapi', 'Streamlit': 'streamlit', 'Flutter': 'flutter', '.NET': r'net\d.*', 'Flask': 'flask', 'Next.js': 'next', 'Playwright': r'playwright\w*', 'Selenium': r'selenium\w*', 'Vitest': 'vitest', 'Docker': 'docker', 'Cloudflare': 'wrangler', 'Tkinter': 'tkinter|customtkinter'}}
SKIP = re.compile(r'(^|/)(node_modules|site-packages|\.?venv|env|dist|build|fixtures|vendor|third_party)/', re.I)

def names_in(path, text):                                   # the packages one file asks for
    base, ext = path.rsplit('/', 1)[-1].lower(), os.path.splitext(path)[1].lower(); out = set()
    if base == 'package.json':
        try: p = json.loads(text)
        except ValueError: return out
        if isinstance(p, dict): out = {n for k in ('dependencies', 'devDependencies') for n in (p.get(k) or {})}
    elif base == 'pubspec.yaml': out = set(re.findall(r'^  (\w+):', text, re.M))
    elif re.fullmatch(r'requirements.*\.txt', base): out = set(re.findall(r'^([A-Za-z][\w.-]*)', text, re.M))
    elif base == 'dockerfile' or base.startswith('docker-compose'): out = {'docker'}
    elif ext in ('.py', '.ipynb'): out = set(re.findall(r'^[\s"]*(?:import|from)\s+(\w+)', text, re.M)) | ({'google_genai'} if re.search(r'from google import genai|google\.gen', text) else set())
    elif ext == '.csproj': out = set(re.findall(r'Include="([\w.]+)"', text)) | set(re.findall(r'<TargetFramework>(net[\w.]+)', text))
    elif ext == '.php': out = {'mysqli'} if re.search(r'mysqli?_|new mysqli|mysql:host', text) else set()
    return {n.lower() if n.startswith('@') else n.lower().replace('-', '_') for n in out}
def tools_of(names): return {(g, t) for g, T in TOOLS.items() for t, rx in T.items() if any(re.fullmatch(rx, n) for n in names)}

def ask(query, **v):
    r = urllib.request.Request('https://api.github.com/graphql', json.dumps({'query': query, 'variables': v}).encode(), {'Authorization': 'bearer ' + TOKEN, 'User-Agent': 'profile-board'})
    d = json.load(urllib.request.urlopen(r, timeout=60))
    if d.get('errors'): raise SystemExit('GitHub answered with an error: ' + d['errors'][0].get('type', 'unknown'))
    return d['data']['user']
def pages(field, inner, size):
    after = None
    while True:
        d = ask(f'query($me:String!,$n:Int!,$after:String){{user(login:$me){{{field.replace("(", "(first:$n,after:$after,")}{{pageInfo{{hasNextPage endCursor}}nodes{{{inner}}}}}}}}}', me=ME, n=size, after=after)
        c = next(iter(d.values())); yield from c['nodes']
        if not c['pageInfo']['hasNextPage']: return
        after = c['pageInfo']['endCursor']
def today():                                               # commits of this day in Peshawar, the same number as in GitHub's own graph
    day = datetime.now(timezone(timedelta(hours=5))).strftime('%Y-%m-%d'); q = 'query($me:String!,$a:DateTime!,$b:DateTime!){user(login:$me){contributionsCollection(from:$a,to:$b){totalCommitContributions}}}'
    return ask(q, me=ME, a=day + 'T00:00:00+05:00', b=day + 'T23:59:59+05:00')['contributionsCollection']['totalCommitContributions']
def picture(url):                                           # the picture of the project, small; without it a letter is drawn
    try:
        r = urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'profile-board'}), timeout=15); b = r.read(200_000); kind = r.headers.get_content_type()
        return f'data:{kind};base64,{base64.b64encode(b).decode()}' if kind in ('image/png', 'image/jpeg', 'image/gif', 'image/webp') and len(b) < 200_000 else ''
    except OSError: return ''
def scan(name):
    with tempfile.TemporaryDirectory() as t:
        r = subprocess.run(['git', 'clone', '-q', '--depth', '1', '--filter=blob:limit=2m', f'https://x-access-token:{TOKEN}@github.com/{ME}/{name}.git', t + '/r'], capture_output=True, env={**os.environ, 'GIT_TERMINAL_PROMPT': '0'})
        if r.returncode: raise SystemExit('one project could not be read')     # no name in the public log
        found, root = set(), pathlib.Path(t, 'r')
        for f in subprocess.run(['git', '-C', str(root), 'ls-files', '-z'], capture_output=True, text=True).stdout.split('\0'):
            p = root / f
            if f and not SKIP.search('/' + f) and re.search(r'(\.(py|ipynb|csproj|php)|package\.json|pubspec\.yaml|requirements[^/]*\.txt|dockerfile|docker-compose[^/]*)$', f, re.I) and p.is_file() and not p.is_symlink(): found |= names_in(f, p.read_text('utf8', 'ignore'))
        return tools_of(found)

def main(out):
    with ThreadPoolExecutor(6) as pool:
        prs = pool.submit(lambda: list(pages('pullRequests(states:MERGED)', 'title url mergedAt repository{name nameWithOwner isPrivate stargazerCount owner{login avatarUrl(size:96)}} files(first:60){nodes{path additions}}', 50)))
        repos = [r for r in pages('repositories(ownerAffiliations:OWNER,isFork:false)', 'name isPrivate languages(first:20){totalSize edges{size node{name}}}', 100) if r['name'] not in (ME, ME + '.github.io') and r['languages']['edges'] and (PRIVATE or not r['isPrivate'])]
        found = list(pool.map(lambda r: scan(r['name']), repos)); prs = prs.result()
    prs = sorted((p for p in prs if not p['repository']['isPrivate'] and p['repository']['owner']['login'] != ME and p['repository']['stargazerCount'] >= 5), key=lambda p: p['mergedAt'], reverse=True)   # projects that other people use
    flows = Counter()                                       # project -> language of the biggest part of the change
    for p in prs:
        n = Counter()
        for f in p['files']['nodes']:
            if (e := os.path.splitext(f['path'])[1].lower()) in LANG: n[LANG[e]] += f['additions'] + 1
        flows[p['repository']['name'], n.most_common(1)[0][0] if n else 'Texts'] += 1
    theirs, mine, tools = Counter(), Counter(), Counter(t for f in found for t in f)
    for p in prs: theirs.update({LANG[e] for f in p['files']['nodes'] if (e := os.path.splitext(f['path'])[1].lower()) in LANG})
    for r in repos:
        size = defaultdict(int)
        for e in r['languages']['edges']:
            if e['node']['name'] in OWN: size[OWN[e['node']['name']]] += e['size']
        mine.update(l for l, s in size.items() if s >= 5000 and s >= .02 * r['languages']['totalSize'])
    c = {'at': datetime.now(timezone.utc).isoformat(timespec='minutes'), 'pulls': len(prs), 'projects': len({p['repository']['nameWithOwner'] for p in prs}), 'own': len(repos), 'private': PRIVATE,
         'today': today(), 'now': {'url': prs[0]['url'], 'repo': prs[0]['repository']['name'], 'title': prs[0]['title'], 'at': prs[0]['mergedAt'], 'picture': picture(prs[0]['repository']['owner']['avatarUrl'])},
         'latest': [[p['mergedAt'], p['repository']['name'], p['title']] for p in prs[:5]],
         'titles': [[p['repository']['name'], p['title']] for p in reversed(prs)], 'flows': [[a, b, n] for (a, b), n in flows.most_common()],
         'languages': sorted(([l, theirs[l], mine[l]] for l in {*theirs, *mine}), key=lambda l: (-l[1] - l[2], l[0])),
         'tools': {g: sorted(([t, tools[g, t]] for t in T if tools[g, t]), key=lambda t: -t[1]) for g, T in TOOLS.items()}}
    assert c['pulls'] and c['own'] and c['languages'], 'nothing counted: the old board stays'
    pathlib.Path(out).write_text(json.dumps(c, ensure_ascii=False, indent=1)); print(c['pulls'], 'pull requests,', c['projects'], 'projects,', c['own'], 'own projects')

def check():
    assert names_in('a/requirements.txt', 'streamlit>=1\n# x\nscikit-learn==1\n') == {'streamlit', 'scikit_learn'}
    assert names_in('n.ipynb', '"import pandas as pd\\n",\n    "from langgraph.graph import X"') == {'pandas', 'langgraph'}
    assert tools_of({'react', '@supabase/supabase-js'}) == {('Apps and web', 'React'), ('Databases', 'Supabase')}
    assert not tools_of({'react_router', 'mcpx'}) and SKIP.search('/a/node_modules/b')
if __name__ == '__main__': check(); main(sys.argv[1])
