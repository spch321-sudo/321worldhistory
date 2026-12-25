# ── 多語版（日、韓、印尼、宿霧）：由 build.py 最後 exec 進來（共用它的變數）。產生 ja/ ko/ id/ ceb/ ──
# 每種語言的翻譯放在 src/<語言>/：
#   A–G.txt（短文字，與 src/en/A–G.zh 逐行對照）、ui.tsv（介面）、books.tsv（書卷名）、proph.tsv（預言與應驗）、
#   manual.txt（使用說明書，與 src/en/manual.strings.txt 逐行對照）、parts/<篇號>.txt（故事，一篇一檔，格式同 src/en/uNN.txt）。
# 經文用 321互動聖經的各語聖經檔，放在 BIBX 資料夾（預設 /home/claude/bibx，可用環境變數 BIBX321 指定）。
# 介面的改法沿用 src/en/patch.json，只把其中有英文字的幾條換成各語言的寫法（見 LOC）。
XLANGS = ['ja', 'ko', 'id', 'ceb']
XNAME = {'ja': '日本語', 'ko': '한국어', 'id': 'Bahasa Indonesia', 'ceb': 'Cebuano'}
LOC = {
 'ja': dict(html='ja', app='321世界史', sis='321教会史', short='321世界史', desc='人類の歴史のなかの神のみわざを見る', sign='貴格会新埔教会 · 国度321空中フェローシップ',
            bc="'紀元前'+(-y)+'年'", ad="'紀元'+y+'年'", plain="y+'年'",
            span="a<0&&b<0?'紀元前'+(-a)+'–'+(-b)+'年':(a<0?'紀元前'+(-a)+'年–紀元'+b+'年':(a<1000?'紀元':'')+a+'–'+b+'年')",
            fut='未来', cre='はじめ', prim='太古', unk='年代不詳', circa="s='約'+s", bg="+(ch?' '+ch+'章':'')+' の背景</small>", chp='章', go='見る', guide='使い方ガイド',
            td="(+a[0])+'月'+(+a[1])+'日'", stop="第'+(i+1)+'地点（全'+n+'地点）'", c14='約', ago="年前", lasted=("", "年間"), yrs='年', around=("'<h3>'+y1(y)+'ごろ</h3>'"), stops='か所',
            punct='。！？', voices=[('nanami', 'ja-JP-NanamiNeural', 'Nanami'), ('keita', 'ja-JP-KeitaNeural', 'Keita')], tts='ja-JP', chunk='。！？\\n', langw='言語', deeper='321教会史でさらに深く学ぶ',
            hl='321世界史 · わたしの線引き', light='321の光', words=False, q=('「', '」'), css='html,body{font-family:-apple-system,"Hiragino Sans","Hiragino Kaku Gothic ProN","Noto Sans JP","Yu Gothic",Meiryo,sans-serif;line-break:strict}.yr{flex:0 0 6.6em}',
            pd=dict(bc='紀元前%s年', ad='紀元%s年', cross='紀元前%s年–紀元%s年', cbc='紀元前%s世紀', cad='紀元%s世紀', trad='伝承: ', d='没 ', r='在位 ', prophet='預言活動 ', c='約', fix={'起初': 'はじめ', '上古': '太古', '士師時代': '士師の時代'}),
            man=dict(back='‹ アプリに戻る')),
 'ko': dict(html='ko', app='321 세계사', sis='321 교회사', short='321 세계사', desc='인류 역사 속에서 하나님이 하신 일을 봅니다', sign='퀘이커 신푸교회 · 킹덤321 에어 펠로우십',
            bc="'주전 '+(-y)+'년'", ad="'주후 '+y+'년'", plain="y+'년'",
            span="a<0&&b<0?'주전 '+(-a)+'–'+(-b)+'년':(a<0?'주전 '+(-a)+'년–주후 '+b+'년':(a<1000?'주후 ':'')+a+'–'+b+'년')",
            fut='미래', cre='태초', prim='상고', unk='연대 미상', circa="s='약 '+s", bg="+(ch?' '+ch+'장':'')+' 배경</small>", chp='장', go='보기', guide='사용 안내',
            td="(+a[0])+'월 '+(+a[1])+'일'", stop="'+(i+1)+'번째 지점 (전체 '+n+'곳)'", c14='약 ', ago="년 전", lasted=("", "년간 존속"), yrs='년', around=("'<h3>'+y1(y)+' 무렵</h3>'"), stops='곳',
            punct='.!?', voices=[('sunhi', 'ko-KR-SunHiNeural', 'SunHi'), ('injoon', 'ko-KR-InJoonNeural', 'InJoon')], tts='ko-KR', chunk='.!?\\n', langw='언어', deeper='321 교회사에서 더 깊이 배우기',
            hl='321 세계사 · 내 밑줄', light='321 빛', words=True, q=('“', '”'), css='html,body{font-family:-apple-system,"Apple SD Gothic Neo","Noto Sans KR","Malgun Gothic",sans-serif;word-break:keep-all}.yr{flex:0 0 6.6em}#read p,.unit p,.one,.card,blockquote{text-align:left!important}',
            pd=dict(bc='주전 %s년', ad='주후 %s년', cross='주전 %s년–주후 %s년', cbc='주전 %s세기', cad='주후 %s세기', trad='전승: ', d='사망 ', r='재위 ', prophet='예언 활동 ', c='약 ', fix={'起初': '태초', '上古': '상고', '士師時代': '사사 시대'}),
            man=dict(back='‹ 앱으로 돌아가기')),
 'id': dict(html='id', app='321 Sejarah Dunia', sis='321 Sejarah Gereja', short='321 Sejarah', desc='Melihat karya Allah dalam sejarah umat manusia', sign='Xinpu Friend Church · Kingdom 321 Air Fellowship',
            bc="(-y)+' SM'", ad="y+' M'", plain="''+y",
            span="a<0&&b<0?(-a)+'–'+(-b)+' SM':(a<0?(-a)+' SM–'+b+' M':a+'–'+b+(a<1000?' M':''))",
            fut='Masa depan', cre='Penciptaan', prim='Purba', unk='Tahun tidak diketahui', circa="s='sek. '+s", bg="+(ch?' '+ch:'')+': latar belakang</small>", chp='Ps.', go='Buka', guide='Panduan',
            td="(+a[1])+' '+['Januari','Februari','Maret','April','Mei','Juni','Juli','Agustus','September','Oktober','November','Desember'][+a[0]-1]", stop="Titik '+(i+1)+' dari '+n+''", c14='sek. ', ago=" tahun lalu", lasted=("Bertahan ", " tahun"), yrs=' tahun', around=("'<h3>Sekitar '+y1(y)+'</h3>'"), stops=' titik',
            punct='.!?', voices=[('gadis', 'id-ID-GadisNeural', 'Gadis'), ('ardi', 'id-ID-ArdiNeural', 'Ardi')], tts='id-ID', chunk='.!?\\n', langw='Bahasa', deeper='Pelajari lebih dalam di 321 Sejarah Gereja',
            hl='321 Sejarah Dunia · Sorotan saya', light='Terang 321', words=True, q=('“', '”'), css='#read p,.unit p,.one,.card,blockquote{text-align:left!important;hyphens:auto}',
            pd=dict(bc='%s SM', ad='%s M', cross='%s SM–%s M', cbc='abad ke-%s SM', cad='abad ke-%s M', trad='trad. ', d='wafat ', r='memerintah ', prophet='bernubuat ', c='sek. ', fix={'起初': 'Penciptaan', '上古': 'Purba', '士師時代': 'Zaman Hakim-hakim'}),
            man=dict(back='‹ Kembali ke aplikasi')),
 'ceb': dict(html='ceb', app='321 Kasaysayan sa Kalibotan', sis='321 Kasaysayan sa Simbahan', short='321 Kasaysayan', desc='Tan-awa ang gibuhat sa Dios sa kasaysayan sa katawhan', sign='Xinpu Friend Church · Kingdom 321 Air Fellowship',
            bc="(-y)+' BC'", ad="'AD '+y", plain="''+y",
            span="a<0&&b<0?(-a)+'–'+(-b)+' BC':(a<0?(-a)+' BC–AD '+b:(a<1000?'AD ':'')+a+'–'+b)",
            fut='Umaabot', cre='Paglalang', prim='Karaang panahon', unk='Wala mahibaloi ang petsa', circa="s='mga '+s", bg="+(ch?' '+ch:'')+': kaagi</small>", chp='Kap.', go='Tan-awa', guide='Giya',
            td="['Enero','Pebrero','Marso','Abril','Mayo','Hunyo','Hulyo','Agosto','Septiyembre','Oktubre','Nobyembre','Disyembre'][+a[0]-1]+' '+(+a[1])", stop="Hunong '+(i+1)+' sa '+n+''", c14='mga ', ago=" ka tuig ang milabay", lasted=("Milungtad og ", " ka tuig"), yrs=' ka tuig', around=("'<h3>Mga '+y1(y)+'</h3>'"), stops=' ka hunonganan',
            punct='.!?', voices=[('blessica', 'fil-PH-BlessicaNeural', 'Blessica'), ('angelo', 'fil-PH-AngeloNeural', 'Angelo')], tts='fil-PH', chunk='.!?\\n', langw='Pinulongan', deeper='Tun-i pag-ayo sa 321 Kasaysayan sa Simbahan',
            hl='321 Kasaysayan sa Kalibotan · Akong mga gimarkahan', light='Kahayag 321', words=True, q=('“', '”'), css='#read p,.unit p,.one,.card,blockquote{text-align:left!important;hyphens:auto}',
            pd=dict(bc='%s BC', ad='AD %s', cross='%s BC–AD %s', cbc='ika-%s nga siglo BC', cad='ika-%s nga siglo AD', trad='trad. ', d='namatay ', r='naghari ', prophet='propeta ', c='mga ', fix={'起初': 'Paglalang', '上古': 'Karaang panahon', '士師時代': 'Panahon sa mga Maghuhukom'}),
            man=dict(back='‹ Balik sa app')),
}
def _lang_ready(L):
    d = ROOT + '/src/' + L + '/'
    need = ['ui.tsv', 'books.tsv', 'proph.tsv'] + [g + '.txt' for g in 'ABCDEFG']
    return all(os.path.exists(d + f) for f in need) and len(glob.glob(d + 'parts/*.txt')) > 0
def _lang_patch(L):
    C = LOC[L]; P = json.load(open(ROOT + '/src/en/patch.json', encoding='utf-8')); out = []
    vs = C['voices']
    for a, b in P:
        if a.startswith('function hlOf(){var id=UCUR.id;') and 'enWrap' in b:
            if not C['words']: continue
        elif a.startswith('UNITS=[];if(!root'):
            if not C['words']: continue
        elif 'background</small>' in b: b = C['bg']
        elif a == 'placeholder="章"': b = 'placeholder="%s"' % C['chp']
        elif a.endswith('>看</button>'): b = a.replace('>看<', '>%s<' % C['go'])
        elif '使用手冊' in a: b = a.replace('使用手冊', C['guide'])
        elif a.startswith('function y1(y)'):
            b = "function y1(y){return y<0?%s:(y<1000?%s:%s)}\nfunction eSpan(a,b){return %s}" % (C['bc'], C['ad'], C['plain'], C['span'])
        elif a.startswith('function yr(ev)'):
            b = "function yr(ev){if(ev.y==null)return ev.e===13?'%s':(ev.e===1?(ev.o<=3?'%s':'%s'):'%s');var s=ev.z!=null?eSpan(ev.y,ev.z):y1(ev.y);if(ev.c===1)%s;return s}" % (C['fut'], C['cre'], C['prim'], C['unk'], C['circa'])
        elif a.startswith('function yshort(ev)'):
            b = "function yshort(ev){if(ev.y==null)return ev.e===13?'%s':(ev.e===1?(ev.o<=3?'%s':'%s'):'?');return yr(ev)+(ev.c===2?'?':'')}" % (C['fut'], C['cre'], C['prim'])
        elif a.startswith('function tdName(k)'): b = "function tdName(k){var a=k.split('-');return %s}" % C['td']
        elif a.startswith('function cWrap('):
            if not C['words']: continue
        elif a.startswith("第 '+(i+1)+' 站"): b = C['stop']
        elif "?'約 ':'')" in a: b = a.replace('約 ', C['c14'])
        elif '距今' in a: b = "· '+tdAgo(t[0])+'%s</div>" % C['ago']
        elif a.startswith('<em>存在 '): b = "<em>%s'+eDur(e[2],e[3])+'%s</em>" % C['lasted']
        elif b.endswith(" years</small>'"): b = b.replace(' years</small>', C['yrs'] + '</small>')
        elif 'lasted' in b: b = "'+eSpan(e[2],e[3])+' · %s'+eDur(e[2],e[3])+'%s</div>" % C['lasted']
        elif a.startswith('>前後 '): b = ">± '+s+'%s</button>" % C['yrs']
        elif '年前後</h3>' in a: b = C['around']
        elif a.endswith(' 站</em>'): b = "<em>'+m.pts.length+'%s</em>" % C['stops']
        elif a.startswith('function hlOf(){var id=UCUR.id;'): b = "function hlOf(){var id='%s:'+UCUR.id;" % L
        elif a.startswith("punct:'"): b = "punct:'%s'" % C['punct']
        elif a.startswith('function ttsClean('): b = "function ttsClean(t){t=String(t==null?'':t).replace(/[“”‘’「」『』]/g,'').replace(/\\s*[—–]\\s*/g,', ');return t}"
        elif a.startswith('voices:{'):
            b = "voices:{%s},\n  defaultVoice:'%s',lang:'%s',say:[],chunk:{punct:'%s',min:%s,max:%s}," % (','.join("%s:{name:'%s',label:'%s'}" % v for v in vs), vs[0][0], C['tts'], C['chunk'], ('90,220' if L == 'ja' else '220,520').split(',')[0], ('90,220' if L == 'ja' else '220,520').split(',')[1])
        elif a.startswith('settings:{get:'): b = "settings:{get:function(){return ST.tts%s||(ST.tts%s={})},save:save}" % (L, L)
        elif a.startswith("[['xc',"): b = '[%s]' % ','.join("['%s','%s']" % (v[0], v[2]) for v in vs)
        elif a.startswith('media:{artist:'): b = "media:{artist:'%s',album:'%s'," % (C['sign'].split(' · ')[-1], C['app'])
        elif a == '語言 · Language': b = C['langw'] + ' · Language'
        elif a == '在 321教會歷史 深入學習': b = C['deeper']
        elif a == '321世界歷史 · 我的畫線': b = C['hl']
        elif a == '【321世界歷史】': b = '[%s]' % C['app']
        elif a == '321世界歷史': b = C['app']
        elif a == '321教會歷史': b = C['sis']
        elif a == '321 亮光': b = C['light']
        elif a == '</head>': b = '<style>%s</style></head>' % C['css']
        out.append((a, b))
    return out
def _lang_build(L):
    C = LOC[L]; S = ROOT + '/src/' + L + '/'
    BIBX = os.environ.get('BIBX321', '/home/claude/bibx')
    if not os.path.exists(BIBX + '/bible.%s.law.json' % L): print('!! 找不到 %s 聖經，略過' % L); return False
    HAN = re.compile(r'[\u4e00-\u9fff]'); KANA = re.compile(r'[\u3040-\u30ff]')
    def hasz(s): return bool(HAN.search(s)) if L != 'ja' else False     # 日文本來就有漢字，無法用漢字判斷漏譯
    D = {}
    for g in 'ABCDEFG':
        zh = open(ROOT + '/src/en/%s.zh' % g, encoding='utf-8').read().split('\n')
        tx = open(S + g + '.txt', encoding='utf-8').read().rstrip('\n').split('\n')
        if len(zh) != len(tx): print('!! %s 對照行數不合' % L, g, len(zh), len(tx))
        for a, b in zip(zh, tx): D[a] = b.strip()
    miss = []
    def tr(s):
        if not isinstance(s, str) or not re.search(r'[\u4e00-\u9fff]', s): return s
        for _g in GLOSS: s = s.replace('（' + _g[1] + '）', '')
        if s in D: return D[s]
        if s.replace('撒馬利亞', '撒瑪利亞') in D: return D[s.replace('撒馬利亞', '撒瑪利亞')]
        miss.append(s); return s
    wb = {}
    for part in ('law', 'hist', 'poet', 'proph', 'nt'): wb.update(json.load(open(BIBX + '/bible.%s.%s.json' % (L, part), encoding='utf-8')))
    BN = dict(l.split('\t', 1) for l in open(S + 'books.tsv', encoding='utf-8').read().split('\n') if '\t' in l)
    def bname(bid): return BN[bid].strip()
    def wverse(bid, c, v):
        cur = None; out = []
        for para in wb[bid][c - 1]:
            if para[0] == 'd': continue          # 詩篇的題記
            for i in range(1, len(para) - 1, 2):
                if para[i]: cur = para[i]
                if cur == v: out.append(para[i + 1])
        if not out: return None
        if L == 'ceb' and bid == 'Psalms' and v == 1:      # 宿霧語聖經把詩篇題記併在第一節裡，拿掉
            t0 = ' '.join(out)
            while True:
                m = re.match(r'^\s*[”’]?\s*((?:Alang sa pangulong musikero|Ang salmo|Usa ka salmo|Salmo ni|Ang awit|Usa ka awit|Awit sa|Usa ka maskil|Usa ka michtam|Usa ka miktam|Gihan-ay|gihan-ay|Sumala sa|sumala sa|Usa ka pag-ampo|Alang sa)[^.]*\.)\s*', t0)
                if not m or len(t0) - m.end() < 15: break
                t0 = t0[m.end():]
            out = [t0]
        return re.sub(r'\s+', ' ', re.sub(r'\s*\[[^\]]*\]', '', (' ' if C['words'] else '').join(out))).strip()
    VX = {}; vbad = []
    for k, v in VERSES.items():
        m = re.match(r'^\S+ (\d+):(\d+)(?:-(\d+))?$', k)
        c = int(m.group(1)); a = int(m.group(2)); e = int(m.group(3) or a)
        ts = [wverse(v['b'], c, x) for x in range(a, e + 1)]
        if None in ts: vbad.append(k); ts = [t for t in ts if t]
        VX[k] = {'n': '%s %d:%s' % (bname(v['b']), c, (str(a) if a == e else '%d-%d' % (a, e))), 't': (' ' if C['words'] else '').join(ts), 'b': v['b'], 'c': c}
    if vbad: print('!! %s 經文取不到（章節編號可能不同）' % L, len(vbad), vbad[:8])
    def expand(s):
        def rp(m):
            k = getref(m.group(1))
            if not k or k not in VX: return m.group(0)
            t = VX[k]['t']
            if L == 'ja': t = t.replace('「', '『').replace('」', '』'); return '「%s」（%s）' % (t, VX[k]['n'])
            t = t.replace('“', '‘').replace('”', '’')
            if t.endswith('’') and '‘' not in t: t = t[:-1]
            if t.startswith('‘') and not re.search(r'’(\W|$)', t[1:]): t = t[1:]
            t = re.sub(r'[,;:]$', '.', t)
            return '“%s” (%s)' % (t, VX[k]['n'])
        return PH.sub(rp, s)
    os.makedirs(ROOT + '/' + L + '/data', exist_ok=True)
    def dump(name, obj): json.dump(obj, open(ROOT + '/%s/data/%s' % (L, name), 'w', encoding='utf-8'), ensure_ascii=False, separators=(',', ':'))
    zh_units = dict((u['id'], u) for u in units_idx)
    def parse_one(f):
        u = None
        for ln in open(f, encoding='utf-8').read().split('\n'):
            ln = ln.strip()
            if not ln: continue
            if ln.startswith('## '):
                if u is not None: break
                u = {'id': ln[3:].strip(), 'story': [], 'discuss': [], 'q': []}; continue
            if u is None: continue
            m = re.match(r'^(T|ONE|GOD|LIGHT|ASK|D|PRAY|Q): ?(.*)$', ln)
            if not m: u['story'].append(ln); continue
            k, v = m.group(1), m.group(2)
            if k == 'D': u['discuss'].append(v)
            elif k == 'Q': u['q'].append([x.strip() for x in v.split('|')])
            else: u[{'T': 't', 'ONE': 'one', 'GOD': 'god', 'LIGHT': 'light', 'ASK': 'ask', 'PRAY': 'pray'}[k]] = v
        return u
    byera = {}; ubad = []
    for f in glob.glob(S + 'parts/*.txt'):
        uid = os.path.basename(f)[:-4]
        if uid not in zh_units: continue
        u = parse_one(f)
        if (not u or u['id'] != uid or any(k not in u for k in ('t', 'one', 'god', 'light', 'ask', 'pray')) or len(u['q']) != 5 or any(len(q) != 4 for q in u['q']) or not u['story'] or (L != 'ja' and hasz(PH.sub('', json.dumps(u, ensure_ascii=False))))):
            ubad.append(uid); continue
        z = zh_units[uid]
        u['k'] = z['k']; u['range'] = z['r']; u['refs'] = z['rf']
        u['story'] = [expand(x) for x in u['story']]
        for kk in ('god', 'light'): u[kk] = expand(u[kk])
        byera.setdefault(z['e'], []).append(u)
    if ubad: print('!! %s 故事格式有問題，沒有收' % L, sorted(ubad))
    uidx = []; have = set(); ufiles = []
    for en_ in sorted(byera):
        us = sorted(byera[en_], key=lambda u: int(u['id'].split('-')[1]))
        for u in us:
            z = zh_units[u['id']]
            uidx.append({'id': u['id'], 'e': en_, 'k': z['k'], 't': u['t'], 'one': u['one'], 'r': z['r'], 'rf': z['rf']}); have.add(u['id'])
        dump('u%02d.json' % en_, us); ufiles.append('u%02d.json' % en_)
    for f in glob.glob(ROOT + '/%s/data/u*.json' % L):
        if os.path.basename(f) not in ufiles: os.remove(f)
    PD = C['pd']
    def pdate(s):
        if s in PD['fix']: return PD['fix'][s]
        pre = ''
        if s.startswith('傳統說'): pre += PD['trad']; s = s[3:]
        if s.startswith('卒於'): pre += PD['d']; s = s[2:]
        if s.endswith(' 在位'): pre = PD['r'] + pre; s = s[:-3]
        if s.endswith(' 作先知'): pre = PD['prophet'] + pre; s = s[:-4]
        if s.startswith('約'): pre += PD['c']; s = s[1:]
        m = re.match(r'^主前 (\d+)[–-]主後 (\d+)$', s)
        if m: return pre + PD['cross'] % m.groups()
        m = re.match(r'^主(前|後) (\d+) 世紀(?:[–-]主後 (\d+) 世紀)?$', s)
        if m:
            if m.group(3): return pre + PD['cbc'] % m.group(2) + '–' + PD['cad'] % m.group(3)
            return pre + (PD['cbc'] if m.group(1) == '前' else PD['cad']) % m.group(2)
        m = re.match(r'^主前 ([\d–-]+)$', s)
        if m: return pre + PD['bc'] % m.group(1)
        m = re.match(r'^主後 ([\d–-]+)$', s)
        if m: return pre + PD['ad'] % m.group(1)
        return pre + s
    ok = lambda u: u if u in have else ''
    PR = [l.split('\t') for l in open(S + 'proph.tsv', encoding='utf-8').read().split('\n') if l.strip()]
    if len(PR) != len(PGROUPS) + len(PROPH): print('!! %s 預言行數不合' % L, len(PR))
    m3 = {'v': VER, 'units': uidx}
    m3['eras'] = [{'n': E['n'], 't': tr(E['t']), 'yr': tr(E['yr']), 'one': tr(E['one']), 'open': [[l, tr(t)] for l, t in E['open']]} for E in meta['eras']]
    m3['themes'] = [dict(T, t=tr(T['t']), d=tr(T['d']), u=[u for u in T['u'] if u in have]) for T in meta['themes']]
    m3['themes'] = [T for T in m3['themes'] if T['u']]
    m3['books'] = [[b[0], bname(AB[b[0]]['id']), b[2], b[3], tr(b[4])] for b in meta['books']]
    m3['people'] = [[tr(p[0]) if False else p[1], '', pdate(p[2]), p[3], p[4], tr(p[5]), ok(p[6])] for p in PEOPLE]
    m3['today'] = dict((k, [[t[0], t[1], tr(t[2]), tr(t[3]), ok(t[4])] for t in v]) for k, v in TODAY.items())
    m3['emp'] = {'s': [[s[0], tr(s[1]), tr(s[2]), tr(s[3]), tr(s[4]), s[5]] for s in EMP['s']],
                 'e': [[e[1], '', e[2], e[3], e[4], tr(e[5]), tr(e[6]), tr(e[7]), e[8], ok(e[9])] for e in EMP['e']],
                 'l': [[tr(l[0]), l[1], l[2], l[3], tr(l[4])] for l in EMP['l']]}
    ng = len(PGROUPS)
    m3['proph'] = {'g': [[g[0], PR[i][0], PR[i][1]] for i, g in enumerate(PGROUPS)], 'l': [dict(p, t=PR[ng + i][0], n=PR[ng + i][1]) for i, p in enumerate(PROPH)]}
    for p in m3['people']:
        if re.search(r'[主約傳卒]', p[2]) and L != 'ja': miss.append('人物年代 ' + p[2])
    dump('meta.json', m3)
    dump('events.json', [dict(ev, t=tr(ev['t']), **({'n': tr(ev['n'])} if ev.get('n') else {})) for ev in events])
    dump('verses.json', VX)
    dump('maps.json', [dict(m, g=tr(m['g']), t=tr(m['t']), one=tr(m['one']), tip=tr(m['tip']), lb=[[tr(b[0])] + b[1:] for b in m['lb']],
                            rt=[[r[0], tr(r[1])] + r[2:] for r in m['rt']], pts=[p[:2] + [tr(p[2]), p[3], tr(p[4])] + p[5:] for p in m['pts']],
                            us=[u for u in m['us'] if u in have]) for m in MAPS])
    if miss: print('!! %s 還沒翻的短文字' % L, len(miss), miss[:8])
    # 介面
    h = re.sub(r'/\*.*?\*/', '', tpl, flags=re.S)
    h = re.sub(r'WH_SAY=\[.*?\];', 'WH_SAY=[];', h, count=1, flags=re.S)
    h = re.sub(r'function vSay\(\)\{.*?(?=function stopSpeak\(\)\{)', 'function vSay(){}\n', h, flags=re.S)
    h = re.sub(r'function vNames\(\)\{.*?\n', 'function vNames(){}\n', h, count=1, flags=re.S)
    # 補丁換上去的各語言文字先用記號佔位，等介面字換完再放回去（免得日文漢字被當成還沒翻的中文再換一次）
    PB = []
    for a, b in _lang_patch(L):
        if a not in h:
            hit = [i for i, x in enumerate(PB) if a in x]      # 同一段程式被兩條補丁先後改到
            if hit: PB[hit[0]] = PB[hit[0]].replace(a, b); continue
            print('!! %s 樣板找不到' % L, a[:60])
        PB.append(b); h = h.replace(a, '\x01%d\x02' % (len(PB) - 1))
    UI = dict(l.split('\t', 1) for l in open(S + 'ui.tsv', encoding='utf-8').read().split('\n') if '\t' in l)
    R = re.compile(r'[\u3000-\u303f\u4e00-\u9fff\uff00-\uffef·…—]+(?:[ 0-9A-Za-z/]{0,6}[\u3000-\u303f\u4e00-\u9fff\uff00-\uffef·…—]+)*')
    left = []
    UIEN = dict(l.split('\t', 1) for l in open(ROOT + '/src/en/ui.tsv', encoding='utf-8').read().split('\n') if '\t' in l)
    SAME = set(k for k, v in UIEN.items() if v == k or not v.strip() or not re.search(r'[\u4e00-\u9fff]', k))   # 英文版原樣保留的（經文出處的書卷簡稱等），各語言也不動
    def ru(m):
        s = m.group(0)
        if s in SAME: return UIEN[s].replace("'", '’')
        if s in UI: return UI[s].replace("'", '’').replace('"', '”').replace('\\', '')
        left.append(s); return s
    # 先換介面字，再把補丁裡各語言的字放進去（用佔位記號避開，免得日文漢字被當成還沒翻的中文）
    keep = []
    def stash(m): keep.append(m.group(0)); return '\x00%d\x00' % (len(keep) - 1)
    h = R.sub(ru, h)
    left = [s for s in left if re.search(r'[\u4e00-\u9fff]', s) and not KANA.search(s)]
    if L != 'ja':
        if left: print('!! %s 介面還沒翻' % L, len(left), left[:12])
    for _i in range(len(PB) - 1, -1, -1): h = h.replace('\x01%d\x02' % _i, PB[_i])
    h = h.replace('@@LANGS@@', langs_json(L))
    for x, y in [('lang="zh-TW"', 'lang="%s"' % C['html']), ('href="favicon.png"', 'href="../favicon.png"'), ('href="apple-touch-icon.png"', 'href="../apple-touch-icon.png"'),
                 ('href="spk.css', 'href="../spk.css'), ('src="tts321.js', 'src="../tts321.js'), ('src="bgm321.js', 'src="../bgm321.js'),
                 ('img/cover-tc.jpg', '../img/cover-en.jpg'), ("icon:'icon-512.png'", "icon:'../icon-512.png'"), ("'version.json?t='", "'../version.json?t='"),
                 ("register('sw.js')", "register('../sw.js')")]:
        if x not in h: print('!! %s 樣板找不到' % L, x)
        h = h.replace(x, y)
    open(ROOT + '/%s/index.html' % L, 'w', encoding='utf-8').write(h)
    man = json.load(open(ROOT + '/manifest.json', encoding='utf-8'))
    man.update({'name': C['app'], 'short_name': C['short'], 'description': C['desc'], 'lang': C['html'], 'start_url': './index.html', 'scope': './'})
    for ic in man['icons']: ic['src'] = '../' + ic['src'].replace('../', '')
    json.dump(man, open(ROOT + '/%s/manifest.json' % L, 'w', encoding='utf-8'), ensure_ascii=False)
    # 使用說明書
    if os.path.exists(S + 'manual.txt'):
        sys.path.insert(0, ROOT + '/tools'); import lang_tool
        SS, flat = lang_tool.manual_strings(); tx = open(S + 'manual.txt', encoding='utf-8').read().rstrip('\n').split('\n')
        n = len(flat)
        if len(tx) != n + len(lang_tool.MAN_EXTRA): print('!! %s 說明書行數不合' % L, len(tx))
        else:
            it = iter(tx[:n]); X = tx[n:]; e_ = html_mod.escape
            css = re.search(r'CSS = """(.*?)"""', open(ROOT + '/tools/manual.py', encoding='utf-8').read(), re.S).group(1)
            hh = ['<!DOCTYPE html><html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>%s</title><link rel="icon" href="../favicon.ico"><style>%s%s</style></head><body id="top">' % (C['html'], e_(X[0]), css, C['css'].replace('#read p,.unit p,.one,.card,blockquote{text-align:left!important;hyphens:auto}', '').replace('#read p,.unit p,.one,.card,blockquote{text-align:left!important}', ''))]
            body = []; toc_ = []
            for nn, (i, t, items) in enumerate(SS):
                tt = next(it); toc_.append('<a href="#%s">%d&nbsp;&nbsp;%s</a>' % (i, nn + 1, e_(tt)))
                body.append('<section id="%s"><h2><b>%d</b>%s</h2>' % (i, nn + 1, e_(tt)))
                for x in items:
                    if x[0] == 'p': body.append('<p>%s</p>' % e_(next(it)))
                    elif x[0] == 's': body.append('<ol>' + ''.join('<li>%s</li>' % e_(next(it)) for _ in x[1]) + '</ol>')
                    elif x[0] == 'i': cap = e_(next(it)); body.append('<figure><img loading="lazy" src="img/man/%s.jpg" width="390" height="720" alt="%s"><figcaption>%s</figcaption></figure>' % (x[1], cap, cap))
                    elif x[0] == 't': body.append('<div class="tip">💡 %s</div>' % e_(next(it)))
                body.append('<p class="top"><a href="#top">%s</a></p></section>' % e_(X[4]))
            hh.append('<header><h1>%s<br>%s</h1><p>%s</p></header><main><div class="toc">' % (e_(X[1]), e_(X[2]), e_(X[3])))
            hh += toc_ + ['</div>'] + body
            hh.append('<footer>%s</footer></main><div class="back"><a href="index.html">%s</a></div></body></html>' % (e_(X[5]), e_(X[6])))
            open(ROOT + '/%s/manual.html' % L, 'w', encoding='utf-8').write('\n'.join(hh))
    print('%s 版' % L, len(uidx), '篇故事；短文字', len(D), '則；經文', len(VX))
    return True
import html as html_mod
for _L in XLANGS:
    if _lang_ready(_L): _lang_build(_L)
