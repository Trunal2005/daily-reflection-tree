import json

with open('reflection-tree.json') as f:
    data = json.load(f)
nodes = {n['id']: n for n in data['nodes']}

# Check required fields
req_fields = ['id', 'parentId', 'type', 'text', 'options', 'target', 'signal']
print("Checking required fields...")
for nid, n in nodes.items():
    for f in req_fields:
        if f not in n:
            print(f"Missing field {f} in node {nid}")

# Check target
print("Checking targets...")
for nid, n in nodes.items():
    if n.get('target') and n['target'] not in nodes:
        print(f"Invalid target {n['target']} in node {nid}")

# Check parentId
print("Checking parentIds...")
for nid, n in nodes.items():
    if n.get('parentId') and n['parentId'] not in nodes:
        print(f"Invalid parentId {n['parentId']} in node {nid}")

# Check decision node options strings are properly formatted
print("Checking decision node options strings...")
for nid, n in nodes.items():
    if n.get('type') == 'decision':
        opts = n.get('options')
        if not isinstance(opts, str):
            print(f"Decision node {nid} options is not string")
        else:
            rules = opts.split(";")
            for r in rules:
                if not r.strip(): continue
                if ":" not in r:
                    print(f"Decision node {nid} rule missing colon: {r}")
                else:
                    lhs, tgt = r.split(":", 1)
                    if tgt.strip() not in nodes:
                        print(f"Decision node {nid} target {tgt} not found in tree")
                    if not lhs.startswith("answer="):
                        print(f"Decision node {nid} rule lhs missing 'answer=': {lhs}")

print("Counting nodes...")
counts = {}
for n in nodes.values():
    counts[n['type']] = counts.get(n['type'], 0) + 1
print(counts)
