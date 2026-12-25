# 多語翻譯的小工具（給翻譯的人或助手用）。用法：
#   python3 tools/lang_tool.py unit zh 5-1        印出中文原文那一篇
#   python3 tools/lang_tool.py unit en 5-1        印出英文版那一篇（格式範本）
#   python3 tools/lang_tool.py bv ja "耶 29:11"    查該語言聖經的經文（中文簡稱出處；可用 太 1:22-23）
#   python3 tools/lang_tool.py check ja unit 5-1  檢查 src/ja/parts/5-1.txt
#   python3 tools/lang_tool.py check ja short A   檢查 src/ja/A.txt（與 src/en/A.zh 逐行對齊）
#   python3 tools/lang_tool.py check ja ui|proph|books|manual
#   python3 tools/lang_tool.py manual-strings     產生 src/en/manual.strings.txt
import sys, os, re, json, io
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUV = os.environ.get('CUV321', '/home/claude/cuv'); BIBX = os.environ.get('BIBX321', '/home/claude/bibx'); WEB = os.environ.get('WEB321', '/home/claude/web')
HAN = re.compile(r'[\u4e00-\u9fff]'); PH = re.compile(r'\{\{[^}]*\}\}')
def rd(p): return io.open(p, encoding='utf-8').read()
def toc(): return json.load(open(CUV + '/toc.json', encoding='utf-8'))
def parse_units(txt):
    us = {}; u = None; order = []
    for ln in txt.split('\n'):
        ln = ln.strip()
        if not ln: continue
        if ln.startswith('## '): u = {'id': ln[3:].strip(), 'story': [], 'D': [], 'Q': []}; us[u['id']] = u; order.append(u['id']); continue
        if u is None: continue
        m = re.match(r'^(T|ONE|GOD|LIGHT|ASK|D|PRAY|Q): ?(.*)$', ln)
        if not m: u['story'].append(ln)
        elif m.group(1) in ('D', 'Q'): u[m.group(1)].append(m.group(2))
        else: u[m.group(1)] = m.group(2)
    return us, order
def en_units():
    us = {}
    for n in range(1, 13): us.update(parse_units(rd(ROOT + '/src/en/u%02d.txt' % n))[0])
    return us
def bverse(L, ref):
    T = toc(); AB = {}
    for b in T: AB[b['azh']] = b; AB[b['zh']] = b; AB[b['en']] = b; AB[b['id']] = b; AB[b['aen']] = b
    m = re.match(r'^(.+?) ?(\d+):(\d+)(?:-(\d+))?$', ref.strip())
    if not m or m.group(1).strip() not in AB: return None
    b = AB[m.group(1).strip()]; c = int(m.group(2)); a = int(m.group(3)); e = int(m.group(4) or a)
    d = json.load(open((WEB if L == 'en' else BIBX) + '/bible.%s.%s.json' % (L, b['shard']), encoding='utf-8'))
    out = []
    for v in range(a, e + 1):
        cur = None; ts = []
        for para in d[b['id']][c - 1]:
            for i in range(1, len(para) - 1, 2):
                if para[i]: cur = para[i]
                if cur == v: ts.append(para[i + 1])
        out.append('%d %s' % (v, re.sub(r'\s+', ' ', re.sub(r'\s*\[[^\]]*\]', '', ' '.join(ts))).strip()))
    return '\n'.join(out)
def manual_strings():
    src = rd(ROOT + '/tools/manual_en.py'); src = src[:src.index('def build(out):')]
    g = {'__file__': ROOT + '/tools/manual_en.py'}; exec(src, g); out = []
    for i, t, items in g['S']:
        out.append(t)
        for it in items:
            if it[0] == 's': out.extend(it[1])
            elif it[0] == 'i': out.append(it[2])
            else: out.append(it[1])
    return g['S'], out
MAN_EXTRA = ['321 World History User Guide', '321 World History', 'User Guide', 'Step by step through the app', '↑ Back to contents', 'Xinpu Friend Church · Kingdom 321 Air Fellowship', '‹ Back to the app']
def check(L, kind, arg=None):
    bad = []
    d = ROOT + '/src/' + L + '/'
    if kind == 'unit':
        E = en_units()
        if arg not in E: return ['沒有這一篇 ' + str(arg)]
        f = d + 'parts/' + arg + '.txt'
        if not os.path.exists(f): return ['檔案不存在 ' + f]
        us, order = parse_units(rd(f))
        if order != [arg]: return ['檔案裡應該只有一篇 ## %s，實際 %s' % (arg, order)]
        u = us[arg]; e = E[arg]
        for k in ('T', 'ONE', 'GOD', 'LIGHT', 'ASK', 'PRAY'):
            if not u.get(k): bad.append('缺欄位 ' + k)
        if len(u['story']) != len(e['story']): bad.append('故事段數 %d，英文是 %d' % (len(u['story']), len(e['story'])))
        if len(u['D']) != len(e['D']): bad.append('D 題數 %d，英文是 %d' % (len(u['D']), len(e['D'])))
        if len(u['Q']) != 5: bad.append('Q 應有 5 題，實際 %d' % len(u['Q']))
        for q in u['Q']:
            if len(q.split('|')) != 4 or not all(x.strip() for x in q.split('|')): bad.append('Q 格式要「題目|正確|錯1|錯2」：' + q[:40])
        for k in ('GOD', 'LIGHT'):
            if sorted(PH.findall(u.get(k, ''))) != sorted(PH.findall(e.get(k, ''))): bad.append('%s 的 {{…}} 與英文不同：%s ↔ %s' % (k, PH.findall(u.get(k, '')), PH.findall(e.get(k, ''))))
        if sorted(PH.findall(' '.join(u['story']))) != sorted(PH.findall(' '.join(e['story']))): bad.append('故事裡的 {{…}} 與英文不同')
        body = PH.sub('', rd(f))
        if L in ('ko', 'id', 'ceb') and HAN.search(body): bad.append('有漢字：' + ''.join(HAN.findall(body))[:30])
        ratio = len(body) / float(len(PH.sub('', '\n'.join([e.get('T', ''), e.get('ONE', '')] + e['story'] + [e.get('GOD', ''), e.get('LIGHT', '')]))) or 1)
        lo = {'ja': 0.33, 'ko': 0.38}.get(L, 0.8)
        if ratio < lo: bad.append('篇幅太短（英文的 %.0f%%），是不是漏譯了？' % (ratio * 100))
    elif kind == 'short':
        zh = rd(ROOT + '/src/en/%s.zh' % arg).split('\n'); f = d + arg + '.txt'
        if not os.path.exists(f): return ['檔案不存在 ' + f]
        tr = rd(f).rstrip('\n').split('\n')
        if len(tr) != len(zh): bad.append('行數 %d，應為 %d' % (len(tr), len(zh)))
        for i, (a, b) in enumerate(zip(zh, tr)):
            if a.strip() and not b.strip(): bad.append('第 %d 行空白' % (i + 1))
            if L in ('ko', 'id', 'ceb') and HAN.search(b): bad.append('第 %d 行有漢字' % (i + 1))
    elif kind == 'ui':
        keys = [l.split('\t')[0] for l in rd(ROOT + '/src/en/ui.tsv').split('\n') if '\t' in l]
        f = d + 'ui.tsv'
        if not os.path.exists(f): return ['檔案不存在 ' + f]
        got = dict(l.split('\t', 1) for l in rd(f).split('\n') if '\t' in l)
        for k in keys:
            if not got.get(k, '').strip(): bad.append('缺 ' + k[:30])
            elif L in ('ko', 'id', 'ceb') and HAN.search(got[k]): bad.append('有漢字 ' + k[:20])
    elif kind == 'proph':
        f = d + 'proph.tsv'
        if not os.path.exists(f): return ['檔案不存在 ' + f]
        n = len([l for l in rd(ROOT + '/src/proph.txt').split('\n') if l.strip() and not l.startswith('#')])
        rows = [l for l in rd(f).split('\n') if l.strip()]
        if len(rows) != n + 9: bad.append('行數 %d，應為 %d（9 組 + %d 則）' % (len(rows), n + 9, n))
        for i, l in enumerate(rows):
            if len(l.split('\t')) != 2: bad.append('第 %d 行要兩欄（Tab 分隔）' % (i + 1))
    elif kind == 'books':
        f = d + 'books.tsv'
        if not os.path.exists(f): return ['檔案不存在 ' + f]
        got = dict(l.split('\t', 1) for l in rd(f).split('\n') if '\t' in l)
        for b in toc():
            if not got.get(b['id'], '').strip(): bad.append('缺 ' + b['id'])
    elif kind == 'manual':
        f = d + 'manual.txt'
        if not os.path.exists(f): return ['檔案不存在 ' + f]
        n = len(manual_strings()[1]) + len(MAN_EXTRA); rows = rd(f).rstrip('\n').split('\n')
        if len(rows) != n: bad.append('行數 %d，應為 %d' % (len(rows), n))
        if any(not r.strip() for r in rows): bad.append('有空白行')
    return bad
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == 'unit':
        if a[1] == 'en':
            u = en_units()[a[2]]; print('## ' + a[2])
            n = int(a[2].split('-')[0]); txt = rd(ROOT + '/src/en/u%02d.txt' % n)
            i = txt.index('## ' + a[2] + '\n'); j = txt.find('\n## ', i + 1); print(txt[i:(j if j > 0 else len(txt))].strip())
        else:
            n = int(a[2].split('-')[0])
            for u in json.load(open(ROOT + '/src/u%02d.json' % n, encoding='utf-8')):
                if u['id'] == a[2]:
                    print('##', u['id'], '\nT:', u['t'], '\nONE:', u['one']); print('\n'.join(u['story']))
                    print('GOD:', u['god'], '\nLIGHT:', u['light'], '\nASK:', u['ask']); print('\n'.join('D: ' + x for x in u['discuss'])); print('PRAY:', u['pray'])
    elif a[0] == 'bv': print(bverse(a[1], a[2]) or '查不到：' + a[2])
    elif a[0] == 'manual-strings':
        io.open(ROOT + '/src/en/manual.strings.txt', 'w', encoding='utf-8').write('\n'.join(manual_strings()[1] + MAN_EXTRA) + '\n'); print(len(manual_strings()[1]) + len(MAN_EXTRA))
    elif a[0] == 'check':
        b = check(a[1], a[2], a[3] if len(a) > 3 else None)
        print('OK' if not b else '\n'.join('✗ ' + x for x in b)); sys.exit(1 if b else 0)
