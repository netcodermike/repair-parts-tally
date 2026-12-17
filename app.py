from collections import Counter

def quantities(parts):
    for name, count in parts.items():
        if not name.strip() or type(count) is not int or count < 0:
            raise ValueError("Expected part names and nonnegative integers")
    return parts

def analyze(data):
    stock = quantities(data["stock"])
    needed = Counter()
    seen = set()
    if not isinstance(data["jobs"], list):
        raise ValueError("Expected a job list")
    for job in data["jobs"]:
        name = job["id"]
        if not isinstance(name,str) or not name.strip() or name in seen:
            raise ValueError("Expected a distinct job ID")
        seen.add(name)
        needed.update(quantities(job["parts"]))
    rows = [{"part":part,"required":count,"available":stock.get(part,0),
             "toOrder":max(0,count-stock.get(part,0))} for part,count in sorted(needed.items()) if count]
    return {"shoppingList": {r["part"]: r["toOrder"] for r in rows if r["toOrder"]},
            "parts":len(rows),"shortage":sum(row["toOrder"] for row in rows),"orders":rows}

if __name__ == "__main__":
    import json
    from pathlib import Path
    import sys
    try:
        path, = sys.argv[1:]
        result = analyze(json.loads(Path(path).read_text(encoding="utf-8-sig")))
        print(json.dumps(result, ensure_ascii=True, allow_nan=False))
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError) as error:
        print(f"Invalid input: {error}", file=sys.stderr)
        sys.exit(2)
