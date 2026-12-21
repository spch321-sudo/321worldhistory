# -*- coding: utf-8 -*-
"""321世界歷史 資料建置：src/*.txt, src/u*.json -> data/*.json
用法：python3 tools/build.py [和合本資料夾]   （預設 /home/claude/cuv，取自 321互動聖經 repo 的 bible.zh.*.json 與 toc.json）
經文一律由和合本資料機械取出，不手打。"""
import json, re, os, sys, glob, time
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CUV = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/cuv'
VER = os.environ.get('WH_VER') or ('1.0.' + time.strftime('%Y%m%d%H%M'))

ERAS = [
 (1, '太初與列國', '創世記一至十一章', '神創造、人墮落，神卻留下恩典的應許。', None, None),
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
        units_idx.append({'id': u['id'], 'e': en, 'k': u['k'], 't': u['t'], 'one': u['one'], 'r': u['range']})
        n = sum(len(x) for x in u['story'])
        print(u['id'], u['t'], '故事', n, '字')
    json.dump(us, open(ROOT + '/data/u%02d.json' % en, 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))

for r in ('太 24:36', '賽 46:10'): getref(r)
meta = {'v': VER, 'eras': [{'n': n, 't': t, 'yr': yr, 'one': one, 'open': OPEN[n]} for n, t, yr, one, a, z in ERAS], 'units': units_idx}
os.makedirs(ROOT + '/data', exist_ok=True)
json.dump(meta, open(ROOT + '/data/meta.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump(events, open(ROOT + '/data/events.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
json.dump(VERSES, open(ROOT + '/data/verses.json', 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
open(ROOT + '/version.json', 'w').write('{"v":"%s"}' % VER)
for name in ('index.html', 'sw.js'):
    src = ROOT + '/tools/' + name
    if os.path.exists(src):
        open(ROOT + '/' + name, 'w', encoding='utf-8').write(open(src, encoding='utf-8').read().replace('@@VER@@', VER).replace('@@UFILES@@', ''.join("'data/u%02d.json'," % n for n in sorted(set(u['e'] for u in units_idx)))))
from collections import Counter
print('版本', VER, '事件', len(events), dict(Counter(e['l'] for e in events)), '經文', len(VERSES))
print('各時代', sorted(Counter(e['e'] for e in events).items()))
if BAD: print('!! 取不到的出處：', sorted(set(BAD)))
left = [1 for f in glob.glob(ROOT + '/data/u*.json') if '{{' in open(f, encoding='utf-8').read()]
if left: print('!! 未展開：', len(left))
