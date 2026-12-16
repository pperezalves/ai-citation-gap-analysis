"""Analyze manually reviewed answer records. Input: UTF-8 CSV."""
import csv, sys
from urllib.parse import urlsplit
from collections import Counter, defaultdict
from io import StringIO

sample = """id,market,platform,question,mentioned,citations
1,US,A,Which hotel has a spa?,yes,https://guide.example/spa|https://rival.example/spa
2,US,A,Is breakfast included?,yes,https://www.hotel.example/rates
3,US,A,Can I bring a dog?,no,https://rival.example/pets
4,BR,B,Hotel com spa?,yes,
5,BR,B,Aceita animais?,no,https://hotel.example/faq
"""

def domain(url):
    u = urlsplit(url.strip())
    if u.scheme not in ("http", "https") or not u.hostname:
        raise ValueError("Expected an absolute citation URL")
    return u.hostname.lower().rstrip(".").removeprefix("www.")

def run(stream, brand, competitor):
    groups = defaultdict(list)
    seen = set()
    for row in csv.DictReader(stream):
        uid = row["id"].strip()
        if not uid or uid in seen or row["mentioned"] not in ("yes","no"):
            raise ValueError("Check unique IDs and yes/no labels")
        seen.add(uid)
        sites = {domain(s) for s in row["citations"].split("|") if s.strip()}
        owns = any(s == brand or s.endswith("."+brand) for s in sites)
        rival = any(s == competitor or s.endswith("."+competitor) for s in sites)
        mention = row["mentioned"] == "yes"
        groups[row["market"], row["platform"]].append((mention, owns, rival))
        if mention and not owns:
            print("Review", uid, row["question"], "|", ", ".join(sorted(sites)) or "no citations")
    for pair, rows in sorted(groups.items()):
        n = len(rows)
        mentions = sum(m for m,o,c in rows)
        gaps = sum(m and not o for m,o,c in rows)
        gap = f"{gaps}/{mentions}" if mentions else "n/a"
        print(*pair, f"mentions={mentions}/{n} owned={sum(o for m,o,c in rows)}/{n}",
              f"gap={gap} rival={sum(c for m,o,c in rows)}/{n}")

if __name__ == "__main__":
    if len(sys.argv)==1:
        run(StringIO(sample),"hotel.example","rival.example")
    elif len(sys.argv)==4:
        with open(sys.argv[1],encoding="utf-8-sig",newline="") as f:
            run(f,sys.argv[2].lower().removeprefix("www."),sys.argv[3].lower().removeprefix("www."))
    else:
        sys.exit("Usage: python3 citations.py answers.csv brand.example competitor.example")
