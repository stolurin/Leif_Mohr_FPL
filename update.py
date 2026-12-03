import json, urllib.request, concurrent.futures, datetime
BASE='https://fantasy.premierleague.com/api/'
def get(path):
    req=urllib.request.Request(BASE+path,headers={'User-Agent':'Mozilla/5.0','Accept':'application/json'})
    with urllib.request.urlopen(req,timeout=40) as r:return json.load(r)
b=get('bootstrap-static/'); rows=[]; page=1
while True:
    l=get(f'leagues-classic/1098323/standings/?page_standings={page}'); s=l['standings']; rows+=s['results']
    if not s['has_next']:break
    page+=1
def manager(r):
    h=get(f"entry/{r['entry']}/history/"); return dict(r,history=h['current'],chips=h['chips'])
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool: managers=list(pool.map(manager,rows))
with open('data.json','w') as f:json.dump({'updated':datetime.datetime.now(datetime.timezone.utc).isoformat(),'managers':managers,'events':b['events']},f)
