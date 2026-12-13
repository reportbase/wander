#!/usr/bin/env python3
# BXD (plans/bxd-plan.md): the census of Box2D's library source. Written 13 Dec 2026 before the source was read.
# usage: python3 -I count.py SRC_ROOT   (SRC_ROOT holds src/ and include/box2d/)
# Lists every match with file, function and line, and the counts by class. Comments and string literals are stripped first.
import re, sys, os, json
ROOT = sys.argv[1]
FILES = [os.path.join(d, f) for base in ('src', 'include/box2d') for d, _, fs in os.walk(os.path.join(ROOT, base)) for f in sorted(fs) if f.endswith(('.c', '.h'))]

def strip(text):
    # comments and string literals out, line count kept
    out, i, n = [], 0, len(text)
    while i < n:
        c = text[i]
        if text.startswith('//', i):
            j = text.find('\n', i); j = n if j < 0 else j; i = j
        elif text.startswith('/*', i):
            j = text.find('*/', i + 2); j = n if j < 0 else j + 2; out.append('\n' * text.count('\n', i, j)); i = j
        elif c == '"' or c == "'":
            j = i + 1
            while j < n and text[j] != c:
                j += 2 if text[j] == '\\' else 1
            out.append(c + c); i = j + 1
        else:
            out.append(c); i += 1
    return ''.join(out)

T_NAMES = r'(?:sin|cos|tan|asin|acos|atan|atan2)f?|b2ComputeCosSin|b2Atan2'
T0_NAMES = r'(?:exp|log|pow|sqrt)f?'
T_RE = re.compile(r'(?<![\w.>])(' + T_NAMES + r')\s*\(')
T0_RE = re.compile(r'(?<![\w.>])(' + T0_NAMES + r')\s*\(')
FUNC_RE = re.compile(r'^[A-Za-z_][\w \*]*?\b(\w+)\s*\([^;]*$')   # a line opening a function definition, at column 0
A_RE = re.compile(r'\bfloat\s+(\w*[Aa]ngle\w*)\b')
P_RE = re.compile(r'\bb2Rot\s+(\w+)\b')
RET_RE = re.compile(r'^\s*(?:B2_API\s+)?float\s+(b2\w*Angle\w*)\s*\(', re.M)
DEF_RE = re.compile(r'^\s*#\s*define\s+(B2_[A-Z0-9_]+|b2_[A-Za-z0-9_]+)\s+(.+)$')
CONST_RE = re.compile(r'^\s*(?:static\s+)?const\s+float\s+(\w+)\s*=\s*([^;]+);')
NUM_RE = re.compile(r'\d')
M_RE = re.compile(r'\b(density|massData|->mass\b|\.mass\b|b2Compute\w*Mass|b2Body_SetMassData|b2Body_ApplyMassFromShapes|inertia)\b')

rows = {'T': [], 'T0': [], 'A': [], 'P': [], 'RET': [], 'CONST': [], 'M': []}
for path in FILES:
    rel = os.path.relpath(path, ROOT)
    raw = open(path, encoding='utf-8', errors='replace').read()
    text = strip(raw)
    func = None
    for ln, line in enumerate(text.split('\n'), 1):
        m = FUNC_RE.match(line)
        if m and not line.startswith(('#', ' ', '\t', 'typedef', 'struct', 'enum', 'return')): func = m.group(1)
        for m in T_RE.finditer(line): rows['T'].append((rel, func, ln, m.group(1)))
        for m in T0_RE.finditer(line): rows['T0'].append((rel, func, ln, m.group(1)))
        if rel.endswith('.h'):
            for m in A_RE.finditer(line): rows['A'].append((rel, None, ln, m.group(1)))
            for m in P_RE.finditer(line): rows['P'].append((rel, None, ln, m.group(1)))
        m = DEF_RE.match(line) or CONST_RE.match(line)
        if m and NUM_RE.search(m.group(2)): rows['CONST'].append((rel, func, ln, m.group(1) + ' = ' + m.group(2).strip()))
        for m in M_RE.finditer(line): rows['M'].append((rel, func, ln, line.strip()[:140]))
    for m in RET_RE.finditer(text): rows['RET'].append((rel, None, text.count('\n', 0, m.start()) + 1, m.group(1)))

for k, v in rows.items():
    print(f'== {k}: {len(v)}')
    for r in v: print('  ', *r, sep='  ')
# (run 1 also wrote rows.json beside the script; dropped after the run: run1-raw.txt, this listing, is the record)
