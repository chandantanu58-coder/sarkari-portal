#!/usr/bin/env python3
"""sarkariresult.com se Latest Job, Admit Card aur Outsourcing list lekar out/index.html banata hai.
Use: python build.py            (live site se)
     python build.py --file x.html   (local HTML file se test)"""
import sys, json, datetime, urllib.request
from urllib.parse import urljoin
from bs4 import BeautifulSoup

BASE = "https://www.sarkariresult.com/"
SECTIONS = [  # key, heading text, section url
    ("latest-job", "latest job", "latestjob"),
    ("admit-card", "admit card", "admitcard"),
    ("outsourcing", "outsourcing", "outsourcing"),
]
MIN_ITEMS = 5  # isse kam mile to build fail (purana page safe rahega)

def norm(u):
    return urljoin(BASE, u).replace("://sarkariresult.com", "://www.sarkariresult.com").rstrip("/")

def fetch():
    req = urllib.request.Request(BASE, headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36",
        "Accept-Language": "hi-IN,hi;q=0.9,en;q=0.8"})
    return urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "ignore")

def extract(html, heading, sec):
    anchors = [(a.get_text(" ", strip=True), norm(a["href"]), urljoin(BASE, a["href"])) for a in BeautifulSoup(html, "html.parser").find_all("a", href=True)]
    target = norm(sec + "/")
    # section ke "View More" link ko dhoondho
    for i, (t, h, _f) in enumerate(anchors):
        if t.lower().startswith("view more") and h == target:
            items = []
            for j in range(i - 1, -1, -1):
                tj, hj, fj = anchors[j]
                if hj == target and tj.lower().startswith(heading):
                    break  # section ka heading mil gaya
                if tj and not tj.lower().startswith("view more"):
                    items.append((tj, fj))
            items.reverse()
            return items
    return []

T12 = ["10+2", "12th", "inter level", "chsl", "steno", "moharir", "anganwadi worker", "senior secondary", "clerk", "typist"]
TG = ["graduate", "manager", "officer", "executive", "engineer", "professor", "lecturer", "tgt", "pgt", "pcs", "judge",
      "teacher", " po ", " so ", "probationary", "scientist", "aedo", "uppsc", "upsc", "cgl", "cpo", "sub inspector", "afcat", "trainee"]
T10 = ["10th", "matric", "constable", "tradesman", "driver", "helper", "mts", "group d", "gds", "peon", "attendant", "apprentice"]

def classify(title):
    t = " " + title.lower() + " "
    for words, cat in ((T12, "t12"), (TG, "grad"), (T10, "t10")):
        if any(w in t for w in words):
            return cat
    return "other"

def main():
    html = open(sys.argv[2], encoding="utf-8").read() if len(sys.argv) > 2 and sys.argv[1] == "--file" else fetch()
    data = {}
    for key, heading, sec in SECTIONS:
        items = extract(html, heading, sec)
        print(f"{key}: {len(items)} items")
        if len(items) < MIN_ITEMS:
            sys.exit(f"ERROR: {key} mein sirf {len(items)} items mile, site ka structure badal gaya ho sakta hai. Page update nahi kiya.")
        raw = "\n".join(f"{t.replace('|','-')}|{h}|{classify(t)}" for t, h in items)
        data[key] = {"url": sec + "/", "raw": raw}
    ist = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=5, minutes=30)))
    page = open("template.html", encoding="utf-8").read()
    page = page.replace("/*DATA*/{}", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    page = page.replace("__UPDATED__", ist.strftime("%d %b %Y, %I:%M %p IST"))
    import os; os.makedirs("out", exist_ok=True)
    open("out/index.html", "w", encoding="utf-8").write(page)
    print("OK -> out/index.html")

if __name__ == "__main__":
    main()
