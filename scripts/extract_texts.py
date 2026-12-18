import os, re, struct, json

work_dir = r"C:\Users\hanji\.gemini\antigravity\brain\e738a332-bd79-4f8b-a5af-909f806a95a8\scratch\work"
base = os.path.join(work_dir, r"legacy\LustNLead\Content")

def read_fstring(data, pos):
    if pos + 4 > len(data):
        return None, pos
    l = struct.unpack_from("<i", data, pos)[0]
    if l == 0:
        return "", pos + 4
    if 1 <= l <= 8192 and pos + 4 + l <= len(data):
        chunk = data[pos+4:pos+4+l]
        if chunk[-1] == 0:
            try:
                return chunk[:-1].decode("utf-8", errors="strict"), pos + 4 + l
            except:
                try:
                    return chunk[:-1].decode("latin-1"), pos + 4 + l
                except:
                    return None, pos
    if -4096 <= l <= -1 and pos + 4 + (-l)*2 <= len(data):
        blen = (-l)*2
        chunk = data[pos+4:pos+4+blen]
        if chunk[-2:] == b"\x00\x00":
            try:
                return chunk[:-2].decode("utf-16-le"), pos + 4 + blen
            except:
                return None, pos
    return None, pos

ftexts = {}
# Scan all uexp under Content except Models, Textures (except UI/Font), Audio, Animations, Effects, Materials
skip_roots = {"Models", "Audio", "Animations", "Effects", "Materials"}

for r, d, f in os.walk(base):
    rel_dir = os.path.relpath(r, base)
    top = rel_dir.split(os.sep)[0]
    if top in skip_roots:
        continue
    if "Materials" in rel_dir.split(os.sep):
        continue
    if "_Geo" in rel_dir or "_BuiltData" in rel_dir:
        continue
    for fn in sorted(f):
        if not fn.endswith(".uexp"):
            continue
        p = os.path.join(r, fn)
        rel = os.path.relpath(p, base)[:-5].replace("\\", "/")
        with open(p, "rb") as fp:
            data = fp.read()
        found = []
        # Pattern 1: 32-char hex key (standard FText in UE)
        for m in re.finditer(rb"\x21\x00\x00\x00([0-9A-Fa-f]{32})\x00", data):
            key = m.group(1).decode("ascii")
            src, end_pos = read_fstring(data, m.end())
            if src and any(c.isalpha() for c in src):
                found.append({"off": m.end(), "type": "FText32", "key": key, "text": src})
        # Pattern 2: Dialogue / StringTable / custom FString keys (e.g. 19-char hex or short key? Let's check DS_Cissy!)
        if found:
            ftexts[rel] = found

out_path = os.path.join(work_dir, "ftexts.json")
with open(out_path, "w", encoding="utf-8") as f:
    json.dump(ftexts, f, ensure_ascii=False, indent=2)

print(f"Files with FText32: {len(ftexts)}, total entries: {sum(len(v) for v in ftexts.values())}")
for k in sorted(ftexts.keys()):
    print(f"  {k}: {len(ftexts[k])} -> {[x['text'][:35] for x in ftexts[k][:2]]}")
