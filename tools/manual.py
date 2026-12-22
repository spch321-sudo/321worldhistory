# 使用手冊：python3 tools/manual.py → manual.html、sc/manual.html
# 截圖另由 tools/manshots.py 產生（img/man、sc/img/man）
import os, re, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = []   # (id, 標題, [項目])；項目：('p',文字) ('s',[步驟]) ('i',圖檔,說明) ('t',提醒)
def sec(i, t, *items): S.append((i, t, items))

sec('a', '先認識這個 App',
 ('p', '321世界歷史把聖經、教會歷史和世界歷史放在同一條時間線上，讓我們看見：歷史不是一堆年代，是「祂的故事」。'),
 ('i', 'splash', '打開 App 會先看到這個畫面，按「進入」。'),
 ('p', 'App 裡有五條線，各有一個顏色：'),
 ('s', ['金色：救恩主軸——聖經與教會歷史。', '紫色：以色列——這個民族的歷史。', '酒紅色：預言——神事先說的話，和後來的應驗。', '藍色：世界——各國的大事。', '綠色：東方——中國與亞洲。']),
 ('p', '畫面最下面有五個按鈕：長河、時代、那一年、預言、我的。想去哪裡，按一下就到。'))

sec('b', '把 App 放到手機桌面',
 ('p', '放到桌面以後，就像一般的 App，點一下就打開，沒有網路的時候也能讀已經看過的內容。'),
 ('p', 'iPhone、iPad：'),
 ('s', ['用 Safari 打開 App 的網址。', '按畫面下方中間的「分享」按鈕（一個方框加向上的箭頭）。', '往下找到「加入主畫面」，按下去。', '按右上角的「加入」。桌面上就會出現 321世界歷史的圖示。']),
 ('p', 'Android 手機：'),
 ('s', ['用 Chrome 打開 App 的網址。', '按右上角的三個點。', '按「加到主畫面」或「安裝應用程式」。', '按「安裝」或「新增」。']),
 ('t', '如果是在 LINE 或微信裡打開的連結，請先按右上角選「用瀏覽器開啟」，再照上面的步驟做。'))

sec('c', '歷史長河：五條線一起看',
 ('i', 'river', '按最下面的「長河」，就看到整條時間線。'),
 ('s', ['上面一排彩色按鈕是五條線。按一下可以關掉那條線，再按一下又打開。', '第二排的「大事、要事、全部」決定要看多少。剛開始建議選「大事」，熟了再選「要事」或「全部」。', '按「✝ 回到中心」，畫面會跳到耶穌降生的那個時候。', '往上往下滑，就是在時間裡往前往後走。']),
 ('i', 'event', '點任何一件事，下面會跳出說明和經文。'),
 ('s', ['讀完按右上角的「✕」關掉。', '說明下面的按鈕，可以直接去讀那個時代的故事。']))

sec('d', '十二個時代，一百二十一個故事',
 ('i', 'eras', '按最下面的「時代」。'),
 ('p', '這一頁由上到下有：歷史上的今天、人物卡、五條主題線，再往下是十二個時代。'),
 ('i', 'era', '點進一個時代，先看到「同一個時候」：那時候聖經裡、世界上、東方各發生了什麼事。下面是這個時代的故事。'),
 ('i', 'unit', '點一個故事就可以開始讀。'),
 ('p', '每一篇故事由上到下有這幾段：'),
 ('s', ['同一個時候：這個故事發生時，世界上還有哪些事。', '故事：用說故事的方式講這段歷史。', '神的作為：在這件事裡，神作了什麼。', '321亮光：這段歷史對我們生命的提醒。', '默想、小家討論、禱告。', '經文：點一下經文的名字，就能看到經文。']))

sec('e', '用聽的：朗讀與背景音樂',
 ('p', '眼睛累了，或是在走路、作家事，可以用聽的。'),
 ('s', ['打開一篇故事，按標題下面的「▶ 朗讀這一篇」。', 'App 會一句一句唸，唸到哪一句，那一句會亮起來。', '朗讀的時候會自動配上輕柔的背景音樂。', '按「🎵 背景音樂」可以換音樂、調大小聲，或關掉音樂。', '想停下來，按畫面下方朗讀列的暫停或停止。']),
 ('p', '想換聲音或速度：按最下面的「我的」，在「設定」裡選「朗讀的聲音」（曉辰、雲哲、雲帆）和「朗讀的速度」（慢、適中、快）。'),
 ('t', '朗讀需要網路。第一次按朗讀如果沒有聲音，請看看手機是不是開了靜音，再按一次。'))

sec('f', '畫線和寫下領受',
 ('p', '讀到有感動的句子，可以畫線，也可以寫下自己的領受。'),
 ('i', 'hl', '在故事裡點一下那一句，下面會跳出這個畫面。'),
 ('s', ['選一個喜歡的顏色，那一句就畫上線了。', '想寫幾句話，就在「我的領受」的格子裡打字，再按「儲存」。', '按「從這一句朗讀」，App 會從這一句開始唸。', '不要這條線了，再點一下那一句，按「刪除畫線」。']),
 ('p', '畫過的線都收在「我的」那一頁，隨時可以回去看。'))

sec('g', '小測驗和獎章',
 ('i', 'unitbtn', '每一篇故事讀到最後，有「讀完了，打個勾」和「✎ 小測驗（5 題）」。'),
 ('i', 'quiz', '按「小測驗」，一次出一題，三個答案選一個。'),
 ('i', 'quiz2', '選了以後馬上知道對不對，正確的答案會變成綠色。按「下一題」繼續。'),
 ('s', ['五題答對四題以上，就算通過，這一篇會自動打勾。', '沒有通過不要緊，回去再讀一遍故事，按「再試一次」。', '一個時代的故事全部通過，就得到那個時代的獎章。']),
 ('i', 'me', '按最下面的「我的」，可以看到讀了幾篇、通過幾篇，還有十二個時代的獎章。'))

sec('h', '人物卡',
 ('i', 'people', '在「時代」那一頁按「👤 人物卡」。'),
 ('s', ['在格子裡打名字，例如「保羅」「孔子」，就能找到那個人。', '按彩色的按鈕，可以只看某一條線的人物。']),
 ('i', 'person', '點一個人，會看到他是誰、活在什麼時候。'),
 ('s', ['按「讀故事」，去讀有他的那一篇。', '按「看他那個時候的世界」，看看他活著的時候，世界上還有誰、發生了什麼事。']))

sec('i', '歷史上的今天',
 ('p', '「時代」那一頁最上面有一張卡片，告訴你今天這個日子，歷史上發生過什麼事。'),
 ('i', 'today', '點進去可以看詳細的說明。'),
 ('s', ['按「讀故事」去讀相關的那一篇。', '按「看那一年的世界」，看同一年其他地方的事。', '按下面左右兩個日期，可以看前一個、後一個有記載的日子。', '按「回到今天」回到今天的日期。']),
 ('t', '不是每一天都有。沒有的那一天，卡片會告訴你最近的一個日子。'))

sec('i2', '帝國興衰',
 ('p', '在「時代」那一頁按「🏛 帝國興衰」。這一頁把聖經裡和歷史上的大帝國排在一起，讓我們看見：沒有一個存到今天。'),
 ('i', 'emp2', '最上面是但以理書二章，巴比倫王夢見的大像：金頭、銀胸、銅腹、鐵腿、半鐵半泥的腳，還有一塊石頭。'),
 ('i', 'emp3', '點任何一段，就看到它指的是哪一國，和聖經的原文。'),
 ('s', ['往下滑是「聖經裡的六個帝國」：埃及、亞述、巴比倫、波斯、希臘、羅馬。', '每一張卡片上有一條橫線，藍色的一段是這個帝國存在的年代，金色的直線是主耶穌降生。', '點一張卡片，可以看它說過什麼話、怎樣遇見神的百姓、最後怎樣結束。', '再往下是「後來的帝國」，最後是「存到永遠的國」。']))

sec('i3', '歷史地圖',
 ('p', '故事發生在真實的地方。在「時代」那一頁按「🗺 歷史地圖」。'),
 ('i', 'maps', '一共十張地圖：亞伯拉罕的路、出埃及、被擄與歸回、保羅的四次行程、福音東傳、直到地極。'),
 ('i', 'map', '點一張地圖進去。圖上的數字，是路上的每一站，照先後順序排。'),
 ('s', ['按「下一站 ›」，一站一站往前走；每走一站，下面會說明在這裡發生了什麼事，還有經文。', '也可以直接點圖上的數字，或是點下面「每一站」的名字。', '字太小看不清楚，按「🔍 放大地圖」，再用手指左右上下滑動。', '按「看那時候的世界」，看同一個時候別的地方在發生什麼事。', '最下面有「相關的故事」，可以接著去讀。']),
 ('i', 'map2', '現在走到的那一站，會變成金色。'),
 ('t', '地圖上的路線是照聖經和史書提到的地方連起來的示意，不是精確的道路。'))

sec('j', '那一年：世界上正在發生什麼',
 ('i', 'year', '按最下面的「那一年」。'),
 ('s', ['先選「主前」或「主後」，再打年份，按「查」。', '不知道年份也沒關係，下面有現成的按鈕：大衛作王、孔子、耶穌降生、馬丁路德……點一下就到。', '用「前後 10 年、25 年、50 年、100 年」決定要看多寬的範圍。', '最上面的「📖 從經文進來」：選一卷書、一章，就能看到這段經文在歷史的哪裡。']))

sec('k', '預言與應驗',
 ('i', 'proph', '按最下面的「預言」。'),
 ('s', ['最上面有三個數字：已經應驗、正在應驗、還要成就各有幾則。', '下面一排按鈕可以選主題：以色列的道路、列國與帝國、基督的降生、事奉、受難、復活與升天、聖靈教會與福音、現在、將來。', '點任何一則，就打開對照：上面是「先說的話」（預言的經文和年代），下面是「後來成就的事」（應驗的經文、年代和說明）。', '按「看那一年」，可以看應驗的那一年世界上正在發生什麼；按「上一則」「下一則」可以一則一則讀下去。', '最下面的「在年表上看預言線」，是照年代先後排的預言年表。']),
 ('t', '「將來」這一段只列出聖經明說的事，不排時間表。「但那日子，那時辰，沒有人知道，連天上的使者也不知道，子也不知道，惟獨父知道。」（馬太福音24章36節）'))

sec('l', '找東西、調字體、換語言',
 ('p', '畫面最上面右邊有三個按鈕：'),
 ('s', ['🔍 搜尋：打人名、事件或經文，例如「大衛」，故事、人物、年表裡的事都會找出來。', 'Aa：調字的大小。按一下大一級，共有標準、大、特大三種。', '🌐：換語言。有繁體中文、簡體中文、English 三種，按一下想要的那一種。']),
 ('p', '在「我的」那一頁的「設定」，還可以選淺色或深色的畫面。'))

sec('l2', '把「同一個時候」做成圖片',
 ('p', '每一篇故事、每一個時代上面都有「同一個時候」，「歷史上的今天」也有。這些都可以做成一張圖片，傳到群組裡。'),
 ('i', 'card', '按「🖼 做成圖片分享」，圖片就做好了。'),
 ('s', ['按「分享到群組」，選 LINE、微信或其他 App，傳出去。', '按「存到手機」，圖片會存到手機裡。', '如果按了沒有反應，用手指按住圖片不放，選「儲存影像」或「分享」。']))

sec('m', '帶小家一起讀',
 ('s', ['每一篇故事後面都有三題「小家討論」。', '按「分享討論題」，可以把這一篇的標題和討論題傳到 LINE 或微信的群組。', '聚會的時候，可以先一起聽一段朗讀，再照討論題分享，最後用那一篇的禱告一起禱告。']))

sec('n', '常見的問題',
 ('p', '畫面沒有更新到最新的內容？'),
 ('s', ['按最下面的「我的」，滑到最下面，按「檢查更新」。', '或是把 App 整個關掉再打開一次。']),
 ('p', '沒有網路可以用嗎？'),
 ('s', ['讀過的故事和年表，沒有網路也能看。', '朗讀和背景音樂需要網路。']),
 ('p', '換了手機，進度和畫線還在嗎？'),
 ('s', ['進度、獎章和畫線存在這一支手機裡，換手機或清除瀏覽器資料就會不見。重要的領受，建議另外抄在筆記本上。']),
 ('p', '朗讀把人名、地名唸錯了？'),
 ('s', ['按最下面的「我的」，滑到最下面，按「🔊 專名發音表」。', '表裡列出人名、地名和容易唸錯的詞，還有注音。按「▶ 試聽」，聽這個詞在句子裡怎麼唸。', '聽到不對的，或是表裡沒有的詞，請告訴帶領的同工，我們會補上。']),
 ('p', '發現錯字或年代有問題？'),
 ('s', ['歡迎告訴帶領的同工，我們會盡快更正。']))

CSS = """*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:#faf6ee;color:#1b2140;font:22px/1.9 -apple-system,"PingFang TC","Noto Sans TC","Microsoft JhengHei",sans-serif}
header{background:#0f1c4d;color:#fff;padding:22px 18px 26px;text-align:center}
header h1{margin:0;font-size:1.5em;line-height:1.4}header p{margin:6px 0 0;color:#f0d68a;font-size:.9em}
main{max-width:760px;margin:0 auto;padding:14px 16px 90px}
.toc a{display:block;background:#fff;border:2px solid #e3d9c2;border-left:8px solid #b8860b;border-radius:14px;padding:14px 16px;margin:10px 0;color:#0f1c4d;text-decoration:none;font-weight:700}
section{background:#fff;border-radius:18px;padding:8px 18px 20px;margin:22px 0;box-shadow:0 2px 10px rgba(0,0,0,.06)}
h2{font-size:1.35em;line-height:1.45;color:#8a6400;border-bottom:3px solid #ecdcae;padding:14px 0 8px;margin:0 0 10px}
h2 b{display:inline-block;min-width:1.7em;height:1.7em;line-height:1.7em;text-align:center;background:#0f1c4d;color:#fff;border-radius:50%;margin-right:10px;font-size:.85em}
p{margin:14px 0}
ol{list-style:none;padding:0;margin:10px 0;counter-reset:s}
ol li{counter-increment:s;position:relative;padding:10px 0 10px 58px;border-bottom:1px dashed #e6dcc6}
ol li:last-child{border-bottom:0}
ol li:before{content:counter(s);position:absolute;left:0;top:10px;width:42px;height:42px;line-height:42px;text-align:center;border-radius:50%;background:#b8860b;color:#fff;font-weight:700}
figure{margin:18px 0;text-align:center}
figure img{width:100%;max-width:360px;height:auto;border:3px solid #0f1c4d;border-radius:22px;box-shadow:0 6px 18px rgba(0,0,0,.18)}
figcaption{margin-top:10px;font-weight:700;color:#0f1c4d;text-align:left}
.tip{background:#fff6d8;border-left:8px solid #b8860b;border-radius:12px;padding:12px 16px;margin:16px 0}
.back{position:fixed;left:0;right:0;bottom:0;background:#0f1c4d;padding:10px 16px;text-align:center}
.back a{display:inline-block;background:#b8860b;color:#fff;text-decoration:none;font-weight:700;border-radius:14px;padding:10px 26px;margin:0 6px}
.top{text-align:right}.top a{color:#8a6400;font-weight:700}
footer{text-align:center;color:#6b6f85;font-size:.8em;margin-top:26px}
@media print{.back{display:none}section{box-shadow:none;break-inside:avoid}}"""

def build(conv, lb, ln, out):
    e = html.escape
    h = ['<!DOCTYPE html><html lang="%s"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>321世界歷史 使用手冊</title><link rel="icon" href="%sfavicon.ico"><style>%s</style></head><body id="top">' % ('zh-Hans' if conv else 'zh-Hant', '../' if conv else '', CSS)]
    h.append('<header><h1>321世界歷史<br>使用手冊</h1><p>一步一步，帶你用這個 App</p></header><main><div class="toc">')
    for n, (i, t, items) in enumerate(S):
        h.append('<a href="#%s">%d　%s</a>' % (i, n + 1, e(t)))
    h.append('</div>')
    for n, (i, t, items) in enumerate(S):
        h.append('<section id="%s"><h2><b>%d</b>%s</h2>' % (i, n + 1, e(t)))
        for it in items:
            if it[0] == 'p': h.append('<p>%s</p>' % e(it[1]))
            elif it[0] == 's': h.append('<ol>' + ''.join('<li>%s</li>' % e(x) for x in it[1]) + '</ol>')
            elif it[0] == 'i': h.append('<figure><img loading="lazy" src="img/man/%s.jpg" width="390" height="720" alt="%s"><figcaption>%s</figcaption></figure>' % (it[1], e(it[2]), e(it[2])))
            elif it[0] == 't': h.append('<div class="tip">💡 %s</div>' % e(it[1]))
        h.append('<p class="top"><a href="#top">↑ 回到目錄</a></p></section>')
    h.append('<footer>貴格會新埔教會 · 國度321空中團契</footer></main><div class="back"><a href="index.html">‹ 回到 App</a></div></body></html>')
    s = '\n'.join(h)
    if conv:
        from opencc import OpenCC
        import sys; sys.path.insert(0, ROOT + '/tools'); import sc321
        s = sc321.convert(s)
        for a, b in [('「加入主画面」', '「添加到主屏幕」'), ('按右上角的「加入」', '按右上角的「添加」'), ('「加到主画面」或「安装应用程序」', '「添加到主屏幕」或「安装应用」'), ('「安装」或「新增」', '「安装」或「添加」'), ('加到主画面', '添加到主屏幕'), ('手机桌面', '手机桌面')]: s = s.replace(a, b)
    s = s.replace('@@LB@@', lb).replace('@@LN@@', ln)
    open(os.path.join(ROOT, out), 'w', encoding='utf-8').write(s)
build(False, '简', '簡體版', 'manual.html')
build(True, '繁', '繁体版', 'sc/manual.html')
print('manual ok', len(S), '節')
