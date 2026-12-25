import json, os, re, urllib.request

USER = "Marwa-El-faiz"
url = f"https://api.github.com/users/{USER}/repos?sort=pushed&per_page=100"
headers = {"Accept": "application/vnd.github+json"}
if os.getenv("GITHUB_TOKEN"):
    headers["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"

with urllib.request.urlopen(urllib.request.Request(url, headers=headers)) as res:
    repos = json.load(res)

repos = [r for r in repos if not r["fork"] and r["name"] != USER][:5]
rows = ["| Repository | Description | Language | Last update |", "|---|---|---|---|"]
for r in repos:
    desc = (r["description"] or "-").replace("|", "/")
    rows.append(f"| [{r['name']}]({r['html_url']}) | {desc} | {r['language'] or '-'} | {r['pushed_at'][:10]} |")

with open("README.md", encoding="utf-8") as f:
    readme = f.read()
block = "<!--REPOS:START-->\n" + "\n".join(rows) + "\n<!--REPOS:END-->"
readme = re.sub(r"<!--REPOS:START-->.*?<!--REPOS:END-->", lambda _: block, readme, flags=re.S)
with open("README.md", "w", encoding="utf-8") as f:
    f.write(readme)
