"""Builds the static site with fresh news into _site (run by GitHub Actions)."""
import json, os, re
import crypto2 as app

os.makedirs("_site", exist_ok=True)

def write(name, data, mode="w"):
    with open("_site/" + name, mode, **({} if "b" in mode else {"encoding": "utf-8"})) as f:
        f.write(data)

page = app.PAGE.replace("fetch('/news?type='+k,", "fetch('news-'+k+'.json',")
assert page != app.PAGE, "news address not found"
write("index.html", re.sub(r'''(["'])/(logo\.jpg|manifest\.json)''', r"\1\2", page))
icon = dict(app.MANIFEST["icons"][0], src="logo.jpg")
write("manifest.json", json.dumps(dict(app.MANIFEST, start_url="./", icons=[icon])))
write("logo.jpg", app.LOGO, "wb")
for kind in app.FEEDS:
    news = app.get_news(kind)
    print(kind, len(news))
    write("news-%s.json" % kind, json.dumps(news))
