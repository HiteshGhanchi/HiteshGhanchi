import json,os,urllib.request,datetime
U=os.environ.get("GH_USER","HiteshGhanchi"); T=os.environ.get("GITHUB_TOKEN","")
def api(p,body=None):
    r=urllib.request.Request("https://api.github.com"+p,data=body,headers={"Authorization":f"Bearer {T}","Accept":"application/vnd.github+json","User-Agent":"stats"})
    return json.load(urllib.request.urlopen(r))
u=api(f"/users/{U}"); repos=[r for r in api(f"/users/{U}/repos?per_page=100") if not r["fork"]]
lang={}
for r in repos:
    if r["language"]: lang[r["language"]]=lang.get(r["language"],0)+1
tot=sum(lang.values()) or 1
langs=[(k,round(v/tot*100)) for k,v in sorted(lang.items(),key=lambda x:-x[1])[:4]]
commits="–"
try:
    since=(datetime.date.today()-datetime.timedelta(days=365)).isoformat()
    q='{"query":"query{user(login:\\"%s\\"){contributionsCollection{contributionCalendar{totalContributions}}}}"}'%U
    commits=api("/graphql",q.encode())["data"]["user"]["contributionsCollection"]["contributionCalendar"]["totalContributions"]
except Exception: pass
json.dump({"repos":u["public_repos"],"stars":sum(r["stargazers_count"] for r in repos),"followers":u["followers"],"commits":commits,"langs":langs},open("stats.json","w"))
