"""Refresh hub.json, the built-in list `hub` falls back to offline: python scripts/hub-snapshot.py (needs gh)."""
import datetime, json, pathlib, subprocess

out = subprocess.run(
    ["gh", "api", "-X", "GET", "search/repositories", "-f", "q=anything in:name", "-f", "sort=stars",
     "-f", "order=desc", "-f", "per_page=25"],
    capture_output=True, text=True, encoding="utf-8", check=True,
).stdout
tools = [
    {"repo": i["full_name"], "about": i["description"] or "", "stars": i["stargazers_count"], "language": i["language"] or ""}
    for i in json.loads(out)["items"]
    if "anything" in i["full_name"].lower()
]
path = pathlib.Path(__file__).resolve().parent.parent / "hub.json"
path.write_text(json.dumps({"updated": datetime.date.today().isoformat(), "tools": tools}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(len(tools), "tools")
