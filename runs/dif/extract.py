# DIF: every paragraph or list item of the physics paper that ends in a result tag, numbered, with its section.
import re, sys
src = open(sys.argv[1]).read().split('\n')
units, sec, buf = [], '', []
def flush():
    t = ' '.join(l.strip() for l in buf).strip()
    if re.search(r'\[(exact|data)[^\]]*\]', t): units.append((sec, t))
for l in src:
    if l.startswith('#'):
        flush(); buf = []; sec = l.lstrip('#').strip(); continue
    if not l.strip() or re.match(r'\s*[-*] |\s*\d+\. ', l) and not l.startswith('  '):
        flush(); buf = []
    if l.strip(): buf.append(l)
flush()
out = open(sys.argv[2], 'w')
out.write(f'# DIF units: {len(units)} paragraphs or items of the physics paper ending in a result tag\n\n')
for i, (s, t) in enumerate(units, 1): out.write(f'## U{i} ({s})\n\n{t}\n\n')
print(len(units))
