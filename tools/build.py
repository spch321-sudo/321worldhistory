# -*- coding: utf-8 -*-
"""321世界歷史 資料建置：src/*.txt, src/u*.json -> data/*.json
用法：python3 tools/build.py [和合本資料夾]   （預設 /home/claude/cuv，取自 321互動聖經 repo 的 bible.zh.*.json 與 toc.json）
經文一律由和合本資料機械取出，不手打。"""
import sys, json, re, os, sys, glob, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUV = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/cuv'
VER = os.environ.get('WH_VER') or ('1.0.' + time.strftime('%Y%m%d%H%M'))

ERAS = [
 (1, '上古與列國', '創世記一至十一章', '神創造、人墮落，神卻留下恩典的應許。', None, None),
 (2, '列祖時代', '約主前 2100–1800 年', '神揀選一個人，為要賜福萬族。', -2200, -1527),
 (3, '出埃及與士師', '約主前 1500–1050 年', '神救贖一個民族，賜下律法。', -1526, -1051),
 (4, '王國時代', '主前 1050–586 年', '神立大衛的約，藉先知呼喚悔改。', -1050, -586),
 (5, '被擄與歸回', '主前 605–400 年', '神興起外邦君王，成就祂的話。', -585, -401),
 (6, '兩約之間', '主前 400–主前 6 年', '神靜默，卻在預備道路。', -400, -6),
 (7, '基督與使徒', '主前 5–主後 100 年', '時候滿足，神差遣祂的兒子。', -5, 100),
 (8, '逼迫到國教', '主後 100–500 年', '殉道者的血成為教會的種子。', 101, 500),
 (9, '中世紀', '主後 500–1500 年', '黑暗中神仍保守祂的話與餘民。', 501, 1500),
 (10, '改教與大航海', '1500–1700 年', '神把聖經交回百姓手中。', 1501, 1700),
 (11, '復興與宣教', '1700–1900 年', '聖靈澆灌，福音傳到地極。', 1701, 1900),
 (12, '近現代到如今', '1900 年–今', '福音的重心移向全球南方。', 1901, 2100),
 (13, '將來的事', '聖經說還要成就的', '主必再來；祂要作王，直到永永遠遠。', None, None),
]
OPEN = {
 1: [['m', '神創造天地，人墮落，洪水，巴別'], ['w', '蘇美人發明文字；埃及人建金字塔'], ['e', '黃河、長江、印度河邊出現早期文明']],
 2: [['m', '亞伯拉罕離開吾珥'], ['w', '漢摩拉比在巴比倫頒布法典'], ['e', '傳統所記的夏代']],
 3: [['m', '摩西帶領以色列人出埃及'], ['w', '埃及新王國最強盛的年代'], ['e', '商代：青銅器與甲骨文']],
 4: [['i', '大衛在耶路撒冷作王'], ['w', '亞述稱霸；羅馬建城'], ['e', '西周到春秋']],
 5: [['m', '但以理在巴比倫'], ['w', '塞魯士建立波斯帝國；雅典的黃金時代'], ['e', '孔子、釋迦牟尼都生在這個世紀']],
 6: [['i', '馬加比潔淨聖殿'], ['w', '亞歷山大東征；羅馬崛起'], ['e', '秦始皇統一中國；張騫通西域']],
 7: [['m', '耶穌降生、受死、復活'], ['w', '奧古斯都與羅馬和平'], ['e', '東漢初年；絲路暢通']],
 8: [['m', '尼西亞會議'], ['w', '君士坦丁；西羅馬滅亡'], ['e', '三國、兩晉、南北朝']],
 9: [['m', '景教傳入長安'], ['w', '伊斯蘭興起；查理曼'], ['e', '唐太宗在位']],
 10: [['m', '馬丁路德貼出九十五條'], ['w', '麥哲倫環繞地球'], ['e', '明朝正德年間']],
 11: [['m', '馬禮遜抵達廣州'], ['w', '拿破崙橫掃歐洲'], ['e', '清朝嘉慶年間']],
 12: [['m', '《和合本》聖經出版'], ['w', '第一次世界大戰剛結束'], ['e', '五四運動']],
 13: [['p', '主耶穌必再來'], ['i', '以色列全家都要得救'], ['m', '神的帳幕在人間']],
}
# 以色列線：把原本寫在主軸／世界線的民族史事件改掛到 i
TO_I = ['掃羅作王', '大衛作王', '大衛定都耶路撒冷', '所羅門作王', '王國分裂', '埃及王示撒', '暗利建撒瑪利亞城', '耶戶除滅亞哈家',
        '北國以色列滅亡', '西拿基立圍困耶路撒冷', '希西家水道', '約西亞陣亡於米吉多', '第一次被擄', '第二次被擄', '耶路撒冷陷落，聖殿被毀',
        '約雅斤王出監', '第一批歸回', '尼希米重建城牆', '以斯帖作王后', '普珥節', '猶大地歸亞歷山大', '猶大地歸埃及的多利買王朝',
        '猶大地改歸敘利亞的西流基王朝', '安提阿古四世褻瀆聖殿', '馬加比起義', '潔淨聖殿', '猶太人獨立', '法利賽人、撒都該人、愛色尼人出現',
        '約翰許爾堪', '龐培進入耶路撒冷', '羅馬元老院立希律為猶太人的王', '大希律攻取耶路撒冷', '大希律擴建聖殿', '大希律去世',
        '猶太成為羅馬行省', '猶太戰爭', '馬撒大陷落', '巴柯巴起義', '第一屆錫安主義大會', '以色列復國', '六日戰爭', '分地', '士師時代']
DROP = ['耶路撒冷與聖殿被毀', '1859|m|3|馬雅各之前']   # 與 events4 重複或待查的條目
RENAME = {'俄國革命；貝爾福宣言': ('俄國革命', '沙皇政權被推翻，十月布爾什維克奪權。')}

THEMES = [
 ('聖經怎樣傳到我們手中', '從西奈山的石版，到你手機裡的和合本。', 'm', '3-5 4-10 6-2 6-4 6-7 8-4 9-2 9-8 9-10 10-3 10-4 10-10 11-6 12-3 12-9'),
 ('福音怎樣傳到華人', '四次來到中國，前三次都沒有留下。', 'e', '7-9 8-9 9-3 9-9 10-9 11-6 11-9 11-10 12-3 12-5 12-8'),
 ('帝國的興衰', '一個一個興起，一個一個過去。', 'w', '1-6 1-8 3-9 4-7 5-4 5-5 6-3 6-8 7-7 8-7 8-8 9-4 11-7 12-6'),
 ('逼迫與復興', '教會在壓力下成長，在禱告中復興。', 'p', '5-3 6-5 6-6 7-5 8-2 8-3 8-10 9-8 10-6 11-2 11-3 11-10 12-2 12-4 12-5'),
 ('以色列的路', '從亞伯拉罕的呼召，到今天。', 'i', '2-1 3-1 3-3 4-1 4-3 4-5 4-10 5-1 5-6 5-7 5-8 6-5 6-6 6-8 7-8 12-7'),
]
# 每卷書的背景：時代、長河上的年份、一句說明
BOOKERA = {}
def _be(names, era, year, note):
    for n in names.split(): BOOKERA[n] = (era, year, note)
_be('創', 2, -2091, '一至十一章是上古與列國；十二章起是列祖時代。')
_be('出 利 民 申', 3, -1446, '出埃及、西奈立約、曠野四十年。')
_be('書 士 得', 3, -1406, '進迦南，以及士師的時代。')
_be('撒上 撒下 代上', 4, -1050, '從撒母耳到大衛作王。')
_be('王上 王下 代下', 4, -970, '所羅門、王國分裂，直到兩國滅亡。')
_be('拉 尼 斯', 5, -538, '被擄歸回，重建聖殿與城牆。')
_be('伯', 2, None, '多數學者認為約伯生活在列祖時期前後。')
_be('詩 箴 傳 歌', 4, -1000, '多半出於大衛、所羅門的時代，也有後來的詩。')
_be('賽 何 摩 彌 拿', 4, -760, '主前八世紀，亞述興起、北國將亡的時候。')
_be('耶 鴻 哈 番 珥 俄', 4, -627, '猶大末年，巴比倫興起的時候。約珥書、俄巴底亞書的年代有不同看法。')
_be('哀 結 但', 5, -605, '被擄到巴比倫的日子。')
_be('該 亞 瑪', 5, -520, '歸回以後。瑪拉基是舊約最後的先知。')
_be('太 可 路 約', 7, -5, '耶穌降生、傳道、受死、復活。')
_be('徒', 7, 30, '從五旬節到保羅抵達羅馬。')
_be('羅 林前 林後 加 弗 腓 西 帖前 帖後 提前 提後 多 門', 7, 49, '保羅在旅行佈道與被囚期間所寫的書信。')
_be('來 雅 彼前 彼後 約一 約二 約三 猶', 7, 62, '使徒時代後期寫給各地教會的書信。')
_be('啟', 7, 95, '約翰在拔摩島所見的異象。')
SC_SKIP = []   # 簡體版不放的單元（目前沒有）
# 簡體版另用保守寫法的內容：src/sc_override.json（主耀 2026-12-22：簡體版放 12-5，只敘述事實，不作評論）
toc = json.load(open(CUV + '/toc.json', encoding='utf-8'))
AB = {}
for b in toc:
    AB[b['azh']] = b; AB[b['zh']] = b
SH = {}
def book(b):
    if b['shard'] not in SH:
        SH[b['shard']] = json.load(open(CUV + '/%s.json' % b['shard'], encoding='utf-8'))
    return SH[b['shard']][b['id']]
def clean(t):
    t = re.sub(r'〔[^〕]*〕', '', t)
    t = re.sub(r'\s+', '', t)
    return t
def verse(b, c, v):
    chs = book(b)
    if c < 1 or c > len(chs): return None
    out = []; cur = None
    for para in chs[c - 1]:
        i = 1
        while i < len(para) - 1:
            n, t = para[i], para[i + 1]; i += 2
            if n != 0: cur = n
            if cur == v: out.append(t)
    return clean(''.join(out)) if out else None
REF = re.compile(r'^(\S+?) ?(\d+):(\d+)(?:-(\d+))?$')
VERSES = {}; BAD = []
# ── 塞魯士（古列）、泰爾（推羅）：經文資料用新標點和合本的譯名，後面加註傳統和合本的名字（要再加別的名字，加在 GLOSS）。每段文字只註第一次，一篇故事的正文也只註第一次 ──
GLOSS = []; NAMEROWS = []
for _ln in open(ROOT + '/src/names.txt', encoding='utf-8'):
    _ln = _ln.strip()
    if not _ln or _ln.startswith('#'): continue
    _p = [x.strip() for x in _ln.split('|')]
    if len(_p) != 4 or _p[2] not in ('a', 'v'): print('!! 譯名對照表格式', _ln[:30]); continue
    GLOSS.append((_p[0], _p[1], _p[2])); NAMEROWS.append(_p)
GLOSS.sort(key=lambda g: -len(g[0]))
def _glfind(x, a):
    # 找 a 第一次單獨出現的位置：不是更長名字的一部分
    i = x.find(a)
    while i >= 0:
        if not any(len(g[0]) > len(a) and a in g[0] and any(x.startswith(g[0], j) for j in range(max(0, i - len(g[0])), i + 1) if j + len(g[0]) >= i + len(a)) for g in GLOSS): return i
        i = x.find(a, i + 1)
    return -1
def _glput(x, a, b):
    i = _glfind(x, a)
    if i < 0: return x, False
    j = i + len(a)
    if x[j:j + 1] == '（': return x, True
    return x[:j] + '（' + b + '）' + x[j:], True
def _gl1(x, verse=False):
    x = x.replace('撒瑪利亞', '撒馬利亞')   # 故事裡兩種寫法都有，統一成經文資料的寫法再加註
    for a, b, sc in GLOSS:
        if sc == 'v' and not verse: continue
        x = _glput(x, a, b)[0]
    return x
def gulie(o, skip=()):
    if isinstance(o, str): return _gl1(o)
    if isinstance(o, list): return [gulie(x, skip) for x in o]
    if isinstance(o, tuple): return tuple(gulie(x, skip) for x in o)
    if isinstance(o, dict): return dict((k, (v if k in skip else gulie(v, skip))) for k, v in o.items())
    return o
# 只在聖經相關的段落加註：經文一律加；聖經時代（時代一至七）主線、以色列線、預言線的故事與年表加；
# 世界線的故事、時代八以後的故事、沒有經文出處的世界大事，要那一段文字本身提到聖經的人、事、地才加（BIBLEMARK）。
BIBLEMARK = re.compile(r'聖經|經上|先知|以色列|猶太|耶和華|耶穌|基督|保羅|使徒|門徒|福音|但以理|以賽亞|耶利米|以西結|以斯拉|尼希米|亞伯拉罕|聖殿|耶路撒冷|被擄|歸回|（[^（）]{1,8}\d+:\d+')
def gulie_need(o, skip=()):
    if isinstance(o, str): return _gl1(o) if BIBLEMARK.search(o) else o.replace('撒瑪利亞', '撒馬利亞')
    if isinstance(o, list): return [gulie_need(x, skip) for x in o]
    if isinstance(o, tuple): return tuple(gulie_need(x, skip) for x in o)
    if isinstance(o, dict): return dict((k, (v if k in skip else gulie_need(v, skip))) for k, v in o.items())
    return o
def gulie_unit(u, era=1):
    strict = u.get('k') == 'w' or era >= 8
    st = [p.replace('撒瑪利亞', '撒馬利亞') for p in (u.get('story') or [])]; done = set(); out = []
    # 世界線或時代八以後的故事：某個名字要有一段同時提到它和聖經的人事地，才在全篇第一次出現的地方加註
    ok = set(a for a, b, sc in GLOSS if sc != 'v' and (not strict or any(_glfind(p, a) >= 0 and BIBLEMARK.search(p) for p in st)))
    for p in st:
        for a, b, sc in GLOSS:
            if a not in ok or a in done: continue
            p, hit = _glput(p, a, b)
            if hit: done.add(a)
        out.append(p)
    v = (gulie_need if strict else gulie)(u, skip=('story', 'id', 'refs', 'k'))
    v['story'] = out
    return v
def getref(r):
    """回傳 (全名出處, 經文)；同時記進 VERSES"""
    m = REF.match(r.strip())
    if not m or m.group(1) not in AB: BAD.append(r); return None
    b = AB[m.group(1)]; c = int(m.group(2)); a = int(m.group(3)); e = int(m.group(4) or a)
    ts = []
    for v in range(a, e + 1):
        t = verse(b, c, v)
        if t is None: BAD.append(r); return None
        ts.append(t)
    unit = '篇' if b['zh'] == '詩篇' else '章'
    name = '%s%d%s%s節' % (b['zh'], c, unit, (str(a) if a == e else '%d-%d' % (a, e)))
    key = '%s %d:%s' % (b['azh'], c, (str(a) if a == e else '%d-%d' % (a, e)))
    VERSES[key] = {'n': name, 't': ''.join(ts), 'b': b['id'], 'c': c}
    return key

def era_of(y):
    for n, _, _, _, a, z in ERAS:
        if a is not None and a <= y <= z: return n
    return 12
events = []
for f in sorted(glob.glob(ROOT + '/src/events*.txt')):
    era = None
    for ln in open(f, encoding='utf-8'):
        ln = ln.rstrip('\n')
        if not ln.strip() or ln.startswith('# '): continue
        if ln.startswith('#'): era = int(ln[1:]); continue
        if any(d in ln for d in DROP) and 'events4' not in f: continue
        p = ln.split('|')
        while len(p) < 6: p.append('')
        ys, line, imp, title, note, ref = [x.strip() for x in p[:6]]
        ev = {'e': era, 'l': line, 'i': int(imp), 't': title}
        if title in RENAME: ev['t'], note = RENAME[title]
        if note: ev['n'] = note
        if ys[0] in 'uf':
            ev['o'] = int(ys[1:]); ev['y'] = None
        elif ys == '?':
            ev['y'] = None; ev['o'] = 99; ev['c'] = 2
        else:
            if ys[0] == '~': ev['c'] = 1; ys = ys[1:]
            elif ys[0] == '?': ev['c'] = 2; ys = ys[1:]
            if '..' in ys:
                a, z = ys.split('..'); ev['y'] = int(a); ev['z'] = int(z)
            else: ev['y'] = int(ys)
        if line in 'mw' and any(ev['t'].startswith(x) for x in TO_I): ev['l'] = 'i'
        if ref:
            k = getref(ref)
            if k: ev['r'] = k
        events.append(ev)
def skey(ev):
    return (ev['e'], ev['y'] if ev['y'] is not None else -99999 + ev.get('o', 0), 'mipwe'.index(ev['l']))
events.sort(key=skey)
for n, ev in enumerate(events): ev['id'] = n

QUIZ = {}
for f in sorted(glob.glob(ROOT + '/src/quiz*.txt')):
    cur = None
    for ln in open(f, encoding='utf-8'):
        ln = ln.strip()
        if not ln or ln.startswith('# '): continue
        if ln.startswith('##'): cur = ln[2:].strip(); QUIZ[cur] = []; continue
        p = [x.strip() for x in ln.split('|')]
        if len(p) != 4 or len(set(p[1:])) != 3: print('!! 題目格式', cur, ln)
        QUIZ[cur].append(p)
PEOPLE = []
for ln in open(ROOT + '/src/people.txt', encoding='utf-8'):
    ln = ln.strip()
    if not ln or ln.startswith('#'): continue
    p = [x.strip() for x in ln.split('|')]
    if len(p) != 7: print('!! 人物格式', ln); continue
    PEOPLE.append([p[0], p[1], p[2], int(p[3]) if p[3] else None, p[4], p[5], p[6]])
TODAY = {}
for ln in open(ROOT + '/src/today.txt', encoding='utf-8'):
    ln = ln.strip()
    if not ln or ln.startswith('#'): continue
    p = [x.strip() for x in ln.split('|')]
    if len(p) != 6 or not re.match(r'^\d\d-\d\d$', p[0]) or p[2] not in 'mipwe': print('!! 今天格式', ln); continue
    TODAY.setdefault(p[0], []).append([int(p[1]), p[2], p[3], p[4], p[5]])
PH = re.compile(r'\{\{([^}]+)\}\}')
def expand(s):
    def rep(m):
        k = getref(m.group(1))
        if not k: return m.group(0)
        v = VERSES[k]; src = v['t']; out = []; d = 1; st = []
        for ch in src:
            if ch in '「『':
                c = '『' if d % 2 else '「'; out.append(c); st.append(c); d += 1
            elif ch in '」』':
                if st:
                    o = st.pop(); d -= 1; out.append('』' if o == '『' else '」')
            else: out.append(ch)
        while st:
            o = st.pop(); out.append('』' if o == '『' else '」')
        t = ''.join(out)
        t = re.sub(r'[，；：、]$', '。', t)
        t = re.sub(r'[，；：、]([』」]+)$', r'。\1', t)
        return '「%s」（%s）' % (t, v['n'])
    return PH.sub(rep, s)
units_idx = []
for f in sorted(glob.glob(ROOT + '/src/u*.json')):
    us = json.load(open(f, encoding='utf-8'))
    en = int(re.search(r'u(\d+)', os.path.basename(f)).group(1))
    for u in us:
        u['story'] = [expand(x) for x in u['story']]
        for k in ('god', 'light'): u[k] = expand(u[k])
        u['refs'] = [k for k in (getref(r) for r in u['refs']) if k]
        u['q'] = QUIZ.get(u['id'], [])
        if len(u['q']) != 5: print('!! 題數不是五題', u['id'], len(u['q']))
        units_idx.append({'id': u['id'], 'e': en, 'k': u['k'], 't': u['t'], 'one': u['one'], 'r': u['range'], 'rf': u['refs']})
        n = sum(len(x) for x in u['story'])
        print(u['id'], u['t'], '故事', n, '字')
    us[:] = [gulie_unit(u, en) for u in us]
    json.dump(us, open(ROOT + '/data/u%02d.json' % en, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

for r in ('太 24:36', '賽 46:10', '但 2:21', '賽 40:15', '啟 11:15', '但 2:44'): getref(r)
books = []
for b in toc:
    if b['azh'] not in BOOKERA: print('!! 沒有背景的書卷', b['azh']); continue
    e, y, note = BOOKERA[b['azh']]; books.append([b['azh'], b['zh'], e, y, note])
ids = set(u['id'] for u in units_idx)
themes = []
for t, d, c, us in THEMES:
    miss = [x for x in us.split() if x not in ids]
    if miss: print('!! 主題線找不到單元', t, miss)
    themes.append({'t': t, 'd': d, 'c': c, 'u': us.split()})
for pp in PEOPLE:
    if pp[6] not in ids: print('!! 人物卡找不到單元', pp[0], pp[6])
for k in TODAY:
    for t in TODAY[k]:
        if t[4] and t[4] not in ids: print('!! 今天找不到單元', k, t[2], t[4])
# ── 歷史地圖 ──
import math
sys.path.insert(0, ROOT + '/src'); import maps_src as MS
MLAND = json.load(open(ROOT + '/src/mapland.json'))
MAPS = []
for m in MS.M:
    w_, s_, e_, n_ = m['bb']; c_ = math.cos(math.radians((s_ + n_) / 2)); k_ = 600.0 / ((e_ - w_) * c_)
    def pj(lon, lat, w_=w_, n_=n_, c_=c_, k_=k_): return [round((lon - w_) * c_ * k_, 1), round((n_ - lat) * k_, 1)]
    def ll(q): return MS.P[q][1:] if isinstance(q, str) else q
    def path(seq, pj=pj, ll=ll): return 'M' + 'L'.join('%s,%s' % tuple(pj(*ll(q))) for q in seq)
    pts = []
    for q, a, note, ref, yr in m['pts']:
        x, y = pj(*MS.P[q][1:]); rk = getref(ref) if ref else ''
        pts.append([x, y, MS.P[q][0], a, note, rk or '', yr])
    for u in m['us']:
        if u not in ids: print('!! 地圖找不到單元', m['id'], u)
    MAPS.append({'id': m['id'], 'g': m['g'], 't': m['t'], 'one': m['one'], 'h': round((n_ - s_) * k_), 'land': MLAND[m['id']],
                 'rv': [path(r) for r in m['rivers']], 'lk': [pj(a, b) + [round(rx * c_ * k_, 1), round(ry * k_, 1)] for a, b, rx, ry in m['lakes']],
                 'lb': [[t] + pj(a, b) for t, a, b in m['labels']], 'rt': [[l, nm, path(seq), d] for l, nm, seq, d in m['routes']],
                 'pts': pts, 'us': m['us'], 'tip': m['tip'], 'big': 1 if m['id'] in ('world', 'east') else 0})
MAPS[:] = gulie(MAPS, skip=('id', 'land', 'rv', 'rt_', 'us'))
json.dump(MAPS, open(ROOT + '/data/maps.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
EMP = {'s': [], 'e': [], 'l': []}
for ln in open(ROOT + '/src/empires.txt', encoding='utf-8'):
    ln = ln.strip()
    if not ln or ln.startswith('#'): continue
    p = [x.strip() for x in ln.split('|')]
    if p[0] == 'S' and len(p) == 7:
        EMP['s'].append([p[1], p[2], p[3], p[4], p[5], [k for k in (getref(r) for r in p[6].split(',')) if k]])
    elif p[0] == 'E' and len(p) == 11:
        if p[10] not in ids: print('!! 帝國找不到單元', p[1], p[10])
        EMP['e'].append([p[1], p[2], int(p[3]), int(p[4]), p[5], p[6], p[7], p[8], getref(p[9]), p[10]])
    elif p[0] == 'L' and len(p) == 6:
        EMP['l'].append([p[1], int(p[2]), int(p[3]), p[4], p[5]])
    else: print('!! 帝國格式', ln)
# ── 預言與應驗對照：src/proph.txt ──
PGROUPS = [('isr', '以色列的道路', '神對祂的百姓先說了什麼，後來怎樣一一成就。', "Israel's path", 'What God told his people beforehand, and how it came true step by step.'),
           ('nat', '列國與帝國', '尼尼微、巴比倫、泰爾、波斯、希臘。興起以前，倒下以前，話已經先說了。', 'Nations and empires', 'Nineveh, Babylon, Tyre, Persia, Greece. Before they rose and before they fell, the word had been spoken.'),
           ('birth', '基督的降生', '從女人的後裔到伯利恆的馬槽。', 'The birth of Christ', 'From the offspring of the woman to the manger in Bethlehem.'),
           ('min', '基督的事奉', '祂在哪裡傳道、怎樣待人，先知都說過。', 'The ministry of Christ', 'Where he would preach and how he would treat people, the prophets had said.'),
           ('pas', '基督的受難', '十字架上的一天，應驗了幾百年前、一千年前寫下的話。', 'The passion of Christ', 'One day at the cross fulfilled words written hundreds, even a thousand, years before.'),
           ('res', '復活與升天', '墳墓留不住祂。', 'Resurrection and ascension', 'The grave could not hold him.'),
           ('ch', '聖靈、教會與福音', '五旬節以後的事，也是照著所說的成就。', 'The Spirit, the church and the gospel', 'What happened after Pentecost also came about as had been said.'),
           ('now', '現在：正在成就', '我們正活在這些話成就的過程裡。', 'Present: being fulfilled', 'We are living in the middle of these words coming true.'),
           ('fut', '將來：還要成就', '從前所說的既然都成就了，還沒有成就的也必成就。日子、時辰，沒有人知道。', 'Future: still to be fulfilled', 'Since all that was said before has come true, what remains will come true as well. No one knows the day or the hour.')]
PROPH = []; PROPH_EN = []
def _pyr(s):
    s = s.strip()
    if not s: return None, 0
    c = 1 if s[0] == '~' else (2 if s[0] == '?' else 0)
    return int(s.lstrip('~?')), c
for ln in open(ROOT + '/src/proph.txt', encoding='utf-8'):
    ln = ln.rstrip('\n')
    if not ln.strip() or ln.startswith('#'): continue
    p = [x.strip() for x in ln.split('|')]
    if len(p) != 10 or p[0] not in [g[0] for g in PGROUPS]: print('!! 預言格式', ln[:40]); continue
    pk = [k for k in (getref(r) for r in p[2].split(',')) if k]
    if not pk: print('!! 預言經文', p[1])
    fk = getref(p[4]) if p[4] else ''
    if p[4] and not fk: print('!! 應驗經文', p[1])
    py, pc = _pyr(p[3]); fy, fc = _pyr(p[5])
    d = {'g': p[0], 't': p[1], 'p': pk, 'py': py, 'pc': pc, 'f': fk or '', 'fy': fy, 'fc': fc, 's': int(p[6]), 'n': p[7]}
    PROPH.append(d); PROPH_EN.append(dict(d, t=p[8], n=p[9]))
# ── 專名發音表：src/say.txt → 朗讀規則（WH_SAY）與試聽頁資料（meta.say） ──
def _say():
    rows, rules = [], []
    alltxt = []
    for fn in sorted(glob.glob(ROOT + '/src/u[0-9][0-9].json')):
        for u in json.load(open(fn, encoding='utf-8')):
            for k in ('story', 'discuss'): alltxt += u.get(k) or []
            for k in ('one', 'god', 'light', 'ask', 'pray'): alltxt.append(u.get(k) or '')
    sents = [x for p in alltxt for x in re.findall(r'[^。！？]+[。！？]?', re.sub(r'\{\{.*?\}\}', '', p)) if x.strip()]
    def jsre(p): return '/' + p.replace('/', '\\/') + '/g'
    def jss(t): return "'" + t.replace('\\', '\\\\').replace("'", "\\'") + "'"
    for l in open(ROOT + '/src/say.txt', encoding='utf-8'):
        l = l.rstrip('\n')
        if not l or l[0] == '#': continue
        p = l.split('|')
        if p[0] == 'T':
            w, zy, py, cat, to, note = (p[1:] + [''] * 6)[:6]
            ex = next((x.strip() for x in sents if w in x and len(x) < 70), '') or next((x.strip() for x in sents if w in x), '')
            rows.append({'w': w, 'z': zy, 'p': py, 'c': cat, 'to': to, 'n': note, 'ex': ex})
            if len(p) > 8 and p[7]: rules.append(('|'.join(p[7:-1]), p[-1]))   # 自訂規則裡可以有 |
            elif to: rules.append((re.escape(w), to))
        elif p[0] == 'R':
            # 規則裡的 | 是正規表示式的「或」，所以從右邊切
            body = l[2:]; pat, to, why = body.rsplit('|', 2)
            rules.append((pat, to))
    rules.sort(key=lambda x: 0)   # 保留檔案裡的順序
    js = '[' + ','.join('[%s,%s]' % (jsre(a), jss(b)) for a, b in rules) + ']'
    for a, b in rules: re.compile(a)
    return rows, js
SAYROWS, SAYJS = _say()
meta = {'say': SAYROWS, 'names': NAMEROWS, 'proph': {'g': [[g[0], g[1], g[2]] for g in PGROUPS], 'l': PROPH}, 'emp': EMP, 'today': TODAY, 'people': PEOPLE, 'themes': themes, 'books': books, 'v': VER, 'eras': [{'n': n, 't': t, 'yr': yr, 'one': one, 'open': OPEN[n]} for n, t, yr, one, a, z in ERAS], 'units': units_idx}
os.makedirs(ROOT + '/data', exist_ok=True)
_td = meta['today']; _er = meta['eras']
meta = gulie(meta, skip=('say', 'names', 'units', 'v', 'today', 'eras'))
meta['today'] = dict((k, [(gulie(list(t)) if BIBLEMARK.search(str(t[2]) + str(t[3])) else list(t)) for t in v]) for k, v in _td.items())
meta['eras'] = gulie_need(_er)
events[:] = [(gulie(e, skip=('r',)) if (e.get('r') or (e['l'] in 'mip' and e['e'] <= 7) or BIBLEMARK.search(e['t'] + e.get('n', ''))) else gulie_need(e, skip=('r',))) for e in events]
for _k in list(VERSES): VERSES[_k] = dict(VERSES[_k], t=_gl1(VERSES[_k]['t'], True))
json.dump(meta, open(ROOT + '/data/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump(events, open(ROOT + '/data/events.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump(VERSES, open(ROOT + '/data/verses.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
open(ROOT + '/version.json', 'w').write('{"v":"%s"}' % VER)
tpl = open(ROOT + '/tools/index.html', encoding='utf-8').read().replace('@@VER@@', VER).replace('@@WHSAY@@', SAYJS)
ufiles = ''.join("'data/u%02d.json'," % n for n in sorted(set(u['e'] for u in units_idx)))
# 語言選單：有翻譯好的語言才列出來（判斷方式見 tools/lang_build.py 的 _lang_ready）
def _xready(L):
    d = ROOT + '/src/' + L + '/'
    return all(os.path.exists(d + f) for f in ['ui.tsv', 'books.tsv', 'proph.tsv'] + [g + '.txt' for g in 'ABCDEFG']) and len(glob.glob(d + 'parts/*.txt')) > 0
def langs_json(cur):
    ALL = [('繁體中文', ''), ('简体中文', 'sc'), ('English', 'en')] + [(n, c) for n, c in [('日本語', 'ja'), ('한국어', 'ko'), ('Bahasa Indonesia', 'id'), ('Cebuano', 'ceb')] if _xready(c)]
    out = []
    for n, c in ALL:
        if c == cur: p = None
        elif cur == '': p = c + '/'
        else: p = '../' + (c + '/' if c else '')
        out.append([n, p])
    return json.dumps(out, ensure_ascii=False, separators=(',', ':'))
open(ROOT + '/index.html', 'w', encoding='utf-8').write(tpl.replace('@@LANGS@@', langs_json('')))
open(ROOT + '/sw.js', 'w', encoding='utf-8').write(open(ROOT + '/tools/sw.js', encoding='utf-8').read().replace('@@VER@@', VER).replace('@@UFILES@@', ufiles))
# ── 簡體版：整份資料與介面用 OpenCC（只轉字，見 tools/sc321.py）轉換，放在 sc/ ──
try:
    from opencc import OpenCC
    sys.path.insert(0, ROOT + '/tools'); import sc321 as cc
    os.makedirs(ROOT + '/sc/data', exist_ok=True)
    def dump(name, obj):
        txt = cc.convert(json.dumps(obj, ensure_ascii=False, separators=(',', ':')))
        json.loads(txt)
        open(ROOT + '/sc/data/' + name, 'w', encoding='utf-8').write(txt)
    SCO = json.load(open(ROOT + '/src/sc_override.json', encoding='utf-8'))
    SCU = {}
    for k, u in SCO['units'].items():
        u = dict(u); u['story'] = [expand(x) for x in u['story']]
        for kk in ('god', 'light'): u[kk] = expand(u[kk])
        u['refs'] = [r for r in (getref(r) for r in u['refs']) if r]
        if len(u['q']) != 5: print('!! 簡體題數', k)
        SCU[k] = u
    events_sc = [dict(ev, **SCO['events'][ev['t']]) if ev.get('t') in SCO['events'] else ev for ev in events]
    if sum(1 for ev in events if ev.get('t') in SCO['events']) != len(SCO['events']): print('!! 簡體事件對不上')
    m2 = dict(meta); m2['units'] = [u for u in units_idx if u['id'] not in SC_SKIP]; m2['people'] = [gulie(list(p[:5]) + [SCO['people'].get(p[0], p[5])] + list(p[6:])) for p in PEOPLE if p[6] not in SC_SKIP]; m2['today'] = dict((k, [[t[0], t[1], t[2], t[3], '' if t[4] in SC_SKIP else t[4]] for t in v]) for k, v in TODAY.items())
    dump('meta.json', m2); dump('events.json', events_sc); dump('verses.json', VERSES); dump('maps.json', [dict(m, us=[u for u in m['us'] if u not in SC_SKIP]) for m in MAPS])
    for f in sorted(glob.glob(ROOT + '/data/u*.json')):
        us = [SCU.get(u['id'], u) for u in json.load(open(f, encoding='utf-8')) if u['id'] not in SC_SKIP]
        dump(os.path.basename(f), us)
    h = cc.convert(tpl).replace('@@LANGS@@', langs_json('sc'))
    for x, y in [('lang="zh-TW"', 'lang="zh-CN"'), ('href="favicon.png"', 'href="../favicon.png"'), ('href="apple-touch-icon.png"', 'href="../apple-touch-icon.png"'),
                 ('href="spk.css', 'href="../spk.css'), ('src="tts321.js', 'src="../tts321.js'), ('src="bgm321.js', 'src="../bgm321.js'),
                 ('img/cover-tc.jpg', '../img/cover-sc.jpg'), ("icon:'icon-512.png'", "icon:'../icon-512.png'"), ("'version.json?t='", "'../version.json?t='"),
                 ("register('sw.js',", "register('../sw.js',"), ("REF321.init({lang:'tc'})", "REF321.init({lang:'sc'})"), ("script:'tc'", "script:'sc'"), ("STD321='tw'", "STD321='cn'"), ("lang:'zh-TW'", "lang:'zh-CN'")]:
        if x not in h: print('!! 簡體版樣板找不到', x)
        h = h.replace(x, y)
    open(ROOT + '/sc/index.html', 'w', encoding='utf-8').write(h)
    man = json.load(open(ROOT + '/manifest.json', encoding='utf-8'))
    man.update({'name': '321世界历史', 'short_name': '321世界历史', 'description': '看见神在人类历史中的作为', 'lang': 'zh-CN', 'start_url': './index.html', 'scope': './'})
    for ic in man['icons']: ic['src'] = '../' + ic['src'].replace('../', '')
    json.dump(man, open(ROOT + '/sc/manifest.json', 'w', encoding='utf-8'), ensure_ascii=False)
    print('簡體版', len(m2['units']), '篇')
except ImportError:
    print('!! 沒有 opencc，略過簡體版（pip install opencc-python-reimplemented）')
exec(open(ROOT + '/tools/en_build.py', encoding='utf-8').read())
exec(open(ROOT + '/tools/lang_build.py', encoding='utf-8').read())
from collections import Counter
print('版本', VER, '事件', len(events), dict(Counter(e['l'] for e in events)), '經文', len(VERSES))
print('各時代', sorted(Counter(e['e'] for e in events).items()))
if BAD: print('!! 取不到的出處：', sorted(set(BAD)))
left = [1 for f in glob.glob(ROOT + '/data/u*.json') if '{{' in open(f, encoding='utf-8').read()]
if left: print('!! 未展開：', len(left))
