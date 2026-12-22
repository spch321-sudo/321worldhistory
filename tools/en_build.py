# ── 英文版：由 build.py 最後 exec 進來（共用它的變數）。產生 en/ ──
# 內容翻譯放在 src/en/：A–G.zh／.en（短文字，逐行對照）、ui.tsv（介面）、uNN.json（故事，譯好一個時代放一個）。
# 經文用 World English Bible（公有領域），檔案放在 WEB 資料夾（預設 /home/claude/web，可用環境變數 WEB321 指定）。
def _en_build():
    WEB = os.environ.get('WEB321', '/home/claude/web')
    if not os.path.exists(WEB + '/bible.en.law.json'):
        print('!! 找不到英文聖經（WEB），略過英文版'); return
    CJK = re.compile(r'[\u4e00-\u9fff]')
    D = {}
    for g in 'ABCDEFG':
        zh = open(ROOT + '/src/en/%s.zh' % g, encoding='utf-8').read().split('\n')
        en = open(ROOT + '/src/en/%s.en' % g, encoding='utf-8').read().rstrip('\n').split('\n')
        if len(zh) != len(en): print('!! 英文對照行數不合', g, len(zh), len(en))
        for a, b in zip(zh, en): D[a] = b
    miss = []
    def tr(s):
        if not isinstance(s, str) or not CJK.search(s): return s
        for _g in GLOSS: s = s.replace('（' + _g[1] + '）', '')
        if s in D: return D[s]
        if s.replace('撒馬利亞', '撒瑪利亞') in D: return D[s.replace('撒馬利亞', '撒瑪利亞')]
        miss.append(s); return s
    # 經文
    wb = {}
    for part in ('law', 'hist', 'poet', 'proph', 'nt'): wb.update(json.load(open(WEB + '/bible.en.%s.json' % part, encoding='utf-8')))
    def bname(bid):
        n = re.sub(r'^(\d)', r'\1 ', bid)
        return {'SongofSolomon': 'Song of Solomon', 'Psalms': 'Psalm'}.get(bid, n)
    def wverse(bid, c, v):
        cur = None; out = []
        for para in wb[bid][c - 1]:
            for i in range(1, len(para) - 1, 2):
                if para[i]: cur = para[i]      # 0 表示接續上一節（詩體分行）
                if cur == v: out.append(para[i + 1])
        if not out: return None
        return re.sub(r'\s+', ' ', re.sub(r'\s*\[[^\]]*\]', '', ' '.join(out))).strip()
    VEN = {}
    for k, v in VERSES.items():
        m = re.match(r'^\S+ (\d+):(\d+)(?:-(\d+))?$', k)
        c = int(m.group(1)); a = int(m.group(2)); e = int(m.group(3) or a)
        ts = [wverse(v['b'], c, x) for x in range(a, e + 1)]
        if None in ts: print('!! 英文經文取不到', k); ts = [t for t in ts if t]
        VEN[k] = {'n': '%s %d:%s' % (bname(v['b']), c, (str(a) if a == e else '%d-%d' % (a, e))), 't': ' '.join(ts), 'b': v['b'], 'c': c}
    def expand_en(s):
        def rp(m):
            k = getref(m.group(1))
            if not k or k not in VEN:
                if k and k not in VEN: print('!! 英文故事引用了還沒有的經文', m.group(1))
                return m.group(0)
            t = VEN[k]['t'].replace('“', '‘').replace('”', '’')
            if t.endswith('’') and '‘' not in t: t = t[:-1]
            if t.startswith('‘') and not re.search(r'’(\W|$)', t[1:]): t = t[1:]
            t = re.sub(r'[,;:]$', '.', t)
            return '“%s” (%s)' % (t, VEN[k]['n'])
        return PH.sub(rp, s)
    # 故事（有翻譯的時代才收）
    os.makedirs(ROOT + '/en/data', exist_ok=True)
    def dump(name, obj): json.dump(obj, open(ROOT + '/en/data/' + name, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    uidx = []; have = set(); ufiles = []
    zh_units = dict((u['id'], u) for u in units_idx)
    def parse_txt(f):
        us = []; u = None
        for ln in open(f, encoding='utf-8').read().split('\n'):
            ln = ln.strip()
            if not ln: continue
            if ln.startswith('## '): u = {'id': ln[3:].strip(), 'story': [], 'discuss': [], 'q': []}; us.append(u); continue
            m = re.match(r'^(T|ONE|GOD|LIGHT|ASK|D|PRAY|Q): ?(.*)$', ln)
            if not m: u['story'].append(ln); continue
            k, v = m.group(1), m.group(2)
            if k == 'D': u['discuss'].append(v)
            elif k == 'Q':
                q = [x.strip() for x in v.split('|')]
                if len(q) != 4: print('!! 英文題目格式', u['id'], v)
                u['q'].append(q)
            else: u[{'T': 't', 'ONE': 'one', 'GOD': 'god', 'LIGHT': 'light', 'ASK': 'ask', 'PRAY': 'pray'}[k]] = v
        for u in us:
            for k in ('t', 'one', 'god', 'light', 'ask', 'pray'):
                if k not in u: print('!! 英文故事缺欄位', u['id'], k)
            if len(u['discuss']) != 3: print('!! 英文討論題數', u['id'])
        return us
    for f in sorted(glob.glob(ROOT + '/src/en/u*.txt')):
        us = parse_txt(f); en_ = int(re.search(r'u(\d+)', os.path.basename(f)).group(1))
        for u in us:
            z = zh_units[u['id']]
            u['k'] = z['k']; u['range'] = z['r']; u['refs'] = z['rf']
            u['story'] = [expand_en(x) for x in u['story']]
            for kk in ('god', 'light'): u[kk] = expand_en(u[kk])
            if len(u.get('q', [])) != 5: print('!! 英文題數', u['id'])
            if CJK.search(json.dumps(dict(u, refs=[]), ensure_ascii=False)): print('!! 英文故事裡還有中文', u['id'])
            uidx.append({'id': u['id'], 'e': en_, 'k': z['k'], 't': u['t'], 'one': u['one'], 'r': z['r'], 'rf': z['rf']}); have.add(u['id'])
        dump('u%02d.json' % en_, us); ufiles.append('u%02d.json' % en_)
    for f in glob.glob(ROOT + '/en/data/u*.json'):
        if os.path.basename(f) not in ufiles: os.remove(f)
    # 人物年代
    def pdate(s):
        if s == '起初': return 'Creation'
        if s == '上古': return 'Primeval'
        if s == '士師時代': return 'Time of the Judges'
        pre = ''
        if s.startswith('傳統說'): pre += 'trad. '; s = s[3:]
        if s.startswith('卒於'): pre += 'd. '; s = s[2:]
        if s.endswith(' 在位'): pre = 'r. ' + pre; s = s[:-3]
        if s.endswith(' 作先知'): pre = 'prophet ' + pre; s = s[:-4]
        if s.startswith('約'): pre += 'c. '; s = s[1:]
        m = re.match(r'^主前 (\d+)[–-]主後 (\d+)$', s)
        if m: return pre + '%s BC–AD %s' % m.groups()
        m = re.match(r'^主(前|後) (\d+) 世紀(?:[–-]主後 (\d+) 世紀)?$', s)
        if m:
            def th(n): n = int(n); return str(n) + ('th' if 10 < n % 100 < 14 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th'))
            if m.group(3): return pre + '%s century BC–%s century AD' % (th(m.group(2)), th(m.group(3)))
            return pre + '%s century %s' % (th(m.group(2)), 'BC' if m.group(1) == '前' else 'AD')
        m = re.match(r'^主前 ([\d–-]+)$', s)
        if m: return pre + m.group(1) + ' BC'
        m = re.match(r'^主後 ([\d–-]+)$', s)
        if m: return pre + 'AD ' + m.group(1)
        return pre + s
    ok = lambda u: u if u in have else ''
    m3 = {'v': VER, 'units': uidx}
    m3['eras'] = [{'n': E['n'], 't': tr(E['t']), 'yr': tr(E['yr']), 'one': tr(E['one']), 'open': [[l, tr(t)] for l, t in E['open']]} for E in meta['eras']]
    m3['themes'] = [dict(T, t=tr(T['t']), d=tr(T['d']), u=[u for u in T['u'] if u in have]) for T in meta['themes']]
    m3['themes'] = [T for T in m3['themes'] if T['u']]
    m3['books'] = [[b[0], bname(AB[b[0]]['id']).replace('Psalm', 'Psalms'), b[2], b[3], tr(b[4])] for b in meta['books']]
    m3['people'] = [[p[1], '', pdate(p[2]), p[3], p[4], tr(p[5]), ok(p[6])] for p in PEOPLE]
    m3['today'] = dict((k, [[t[0], t[1], tr(t[2]), tr(t[3]), ok(t[4])] for t in v]) for k, v in TODAY.items())
    m3['emp'] = {'s': [[s[0], tr(s[1]), tr(s[2]), tr(s[3]), tr(s[4]), s[5]] for s in EMP['s']],
                 'e': [[e[1], '', e[2], e[3], e[4], tr(e[5]), tr(e[6]), tr(e[7]), e[8], ok(e[9])] for e in EMP['e']],
                 'l': [[tr(l[0]), l[1], l[2], l[3], tr(l[4])] for l in EMP['l']]}
    m3['proph'] = {'g': [[g[0], g[3], g[4]] for g in PGROUPS], 'l': PROPH_EN}
    for p in m3['people']:
        if CJK.search(p[2]): miss.append('人物年代 ' + p[2])
    m3.pop('say', None); m3.pop('names', None)
    dump('meta.json', m3)
    dump('events.json', [dict(ev, t=tr(ev['t']), **({'n': tr(ev['n'])} if ev.get('n') else {})) for ev in events])
    dump('verses.json', VEN)
    dump('maps.json', [dict(m, g=tr(m['g']), t=tr(m['t']), one=tr(m['one']), tip=tr(m['tip']), lb=[[tr(b[0])] + b[1:] for b in m['lb']],
                            rt=[[r[0], tr(r[1])] + r[2:] for r in m['rt']], pts=[p[:2] + [tr(p[2]), p[3], tr(p[4])] + p[5:] for p in m['pts']],
                            us=[u for u in m['us'] if u in have]) for m in MAPS])
    if miss: print('!! 英文版還沒翻的短文字', len(miss), miss[:12])
    # 介面
    h = re.sub(r'/\*.*?\*/', '', tpl, flags=re.S)
    h = re.sub(r'WH_SAY=\[.*?\];', 'WH_SAY=[];', h, count=1, flags=re.S)   # 中文專名發音表不進英文版
    h = re.sub(r'function vSay\(\)\{.*?(?=function stopSpeak\(\)\{)', 'function vSay(){}\n', h, flags=re.S)
    h = re.sub(r'function vNames\(\)\{.*?\n', 'function vNames(){}\n', h, count=1, flags=re.S)
    PATCH = json.load(open(ROOT + '/src/en/patch.json', encoding='utf-8'))
    for a, b in PATCH:
        if a not in h: print('!! 英文版樣板找不到', a[:60])
        h = h.replace(a, b)
    UI = dict(l.split('\t') for l in open(ROOT + '/src/en/ui.tsv', encoding='utf-8').read().split('\n') if '\t' in l)
    R = re.compile(r'[\u3000-\u303f\u4e00-\u9fff\uff00-\uffef·…—]+(?:[ 0-9A-Za-z/]{0,6}[\u3000-\u303f\u4e00-\u9fff\uff00-\uffef·…—]+)*')
    left = []
    def ru(m):
        s = m.group(0)
        if s in UI: return UI[s].replace("'", '’')
        left.append(s); return s
    h = R.sub(ru, h)
    if left: print('!! 英文介面還沒翻', len(left), left[:15])
    h = h.replace('@@LANGS@@', '[["繁體中文","../"],["简体中文","../sc/"],["English",null]]')
    for x, y in [('lang="zh-TW"', 'lang="en"'), ('href="favicon.png"', 'href="../favicon.png"'), ('href="apple-touch-icon.png"', 'href="../apple-touch-icon.png"'),
                 ('href="spk.css', 'href="../spk.css'), ('src="tts321.js', 'src="../tts321.js'), ('src="bgm321.js', 'src="../bgm321.js'),
                 ('img/cover-tc.jpg', '../img/cover-en.jpg'), ("icon:'icon-512.png'", "icon:'../icon-512.png'"), ("'version.json?t='", "'../version.json?t='"),
                 ("register('sw.js')", "register('../sw.js')")]:
        if x not in h: print('!! 英文版樣板找不到', x)
        h = h.replace(x, y)
    open(ROOT + '/en/index.html', 'w', encoding='utf-8').write(h)
    man = json.load(open(ROOT + '/manifest.json', encoding='utf-8'))
    man.update({'name': '321 World History', 'short_name': '321 History', 'description': 'See what God has done in human history', 'lang': 'en', 'start_url': './index.html', 'scope': './'})
    for ic in man['icons']: ic['src'] = '../' + ic['src'].replace('../', '')
    json.dump(man, open(ROOT + '/en/manifest.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print('英文版', len(uidx), '篇故事；短文字', len(D), '則；經文', len(VEN))
_en_build()
