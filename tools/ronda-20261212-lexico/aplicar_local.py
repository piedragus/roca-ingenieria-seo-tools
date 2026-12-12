import json, re
from cambios import C, M, A
d = json.load(open('backup.json'))
new = {}; nrep = {}
for sid, v in d.items():
    pid = int(sid); n = 0
    content = v['post_content']
    for old, nw in C.get(pid, []):
        k = content.count(old)
        assert k >= 1, (pid, old)
        content = content.replace(old, nw); n += k
    fields = {}
    for f, pairs in M.get(pid, {}).items():
        if isinstance(pairs, tuple): pairs = [pairs]
        val = v[f]
        for old, nw in pairs:
            k = val.count(old); assert k >= 1, (pid, f, old)
            val = val.replace(old, nw); n += k
        fields[f] = val
    alts = {}
    for aid, nw in A.items():
        if str(aid) in v['images']:
            alts[aid] = nw; n += 1
    new[pid] = {'post_content': content, **fields, 'alts': alts}
    nrep[pid] = n
    open(f'nuevo_{pid}.html', 'w').write(content)
for aid in A:
    assert any(str(aid) in v['images'] for v in d.values()), aid
json.dump(new, open('nuevo.json', 'w'), ensure_ascii=False, indent=1)
print(nrep, sum(nrep.values()))
pat = re.compile(r"(artesa|\bterna|acanalad|faldon|nervio|liston|reenv|grapa|abrochad|atornill|b[aá]scula|\bbalde|capacho|camino de rodillos|canaleta|\brolo\b|tornillo transport|\bchevron\b|sinf[ií]n transportador)", re.I)
for pid, v in new.items():
    blob = json.dumps({k: x for k, x in v.items()}, ensure_ascii=False)
    blob = re.sub(r'https?://[^"\s]+', '', blob)
    for m in pat.finditer(blob):
        print('QUEDA', pid, m.group(0), '|', blob[max(0, m.start()-70):m.end()+50])
    if pid in (26932,26930,26928,26926,27021):
        for m in re.finditer(r'\bbanda', blob): print('BANDA', pid, blob[max(0,m.start()-60):m.end()+40])
