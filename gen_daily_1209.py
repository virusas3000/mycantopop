#!/usr/bin/env python3
"""Daily SEO batch generator for mycantopop.hk — 29 unique articles for 2026-12-09."""
import os, subprocess, sys

BASE = os.path.expanduser("~/Desktop/mycantopop")
ART_DIR = os.path.join(BASE, "articles")
TODAY = "2026-12-09"
TODAY_DISPLAY = "2026年12月9日"
DATE_TAG = "1209"

# 29 unique long-tail topics for 2026-12-09
ARTICLES = [
    (f"cantonese-lyrics-cha-chaan-teng-pineapple-bun-butter-hk-fast-food-culture-guide-{DATE_TAG}",
     "粵語歌詞以茶餐廳菠蘿油牛油厚切香港快餐文化為題：點樣用日常食物寫草根溫情",
     "茶餐廳菠蘿油牛油厚切香港快餐文化寫廣東歌。教你用日常食物描繪草根溫情。",
     "填詞技巧"),
    (f"cantonese-lyrics-wet-market-fish-stall-vegetable-vendor-street-life-neighborhood-guide-{DATE_TAG}",
     "粵語歌詞以街市魚檔菜販街坊生活人情味為題：點樣用市井小人物寫香港生命力",
     "街市魚檔菜販街坊生活人情味寫廣東歌。教你用市井小人物描繪香港生命力。",
     "填詞技巧"),
    (f"cantonese-lyrics-old-public-housing-corridor-mahjong-tile-tenement-shared-memory-guide-{DATE_TAG}",
     "粵語歌詞以舊式公屋走廊麻雀聲唐樓鄰里為題：點樣用集體回憶寫香港人情網絡",
     "舊式公屋走廊麻雀聲唐樓鄰里寫廣東歌。教你用集體回憶描繪香港人情網絡。",
     "填詞技巧"),
    (f"cantonese-lyrics-convenience-store-midnight-snack-instant-noodle-lonely-city-guide-{DATE_TAG}",
     "粵語歌詞以便利店深夜宵夜即食麵孤獨都市為題：點樣用廿四小時燈光寫夜歸人心事",
     "便利店深夜宵夜即食麵孤獨都市寫廣東歌。教你用廿四小時燈光描繪夜歸人心事。",
     "填詞技巧"),
    (f"cantonese-lyrics-ping-shek-stone-rainbow-choi-hung-estate-basketball-court-colorful-guide-{DATE_TAG}",
     "粵語歌詞以坪石邨彩虹邨籃球場彩虹色打卡位為題：點樣用舊屋邨色彩寫青春印記",
     "坪石邨彩虹邨籃球場彩虹色打卡位寫廣東歌。教你用舊屋邨色彩描繪青春印記。",
     "填詞技巧"),
    (f"cantonese-lyrics-tram-ding-ding-bell-two-floor-old-hong-kong-island-memory-guide-{DATE_TAG}",
     "粵語歌詞以叮叮電車雙層舊香港島軌道為題：點樣用百年交通工具寫時光流逝",
     "叮叮電車雙層舊香港島軌道寫廣東歌。教你用百年交通工具描繪時光流逝。",
     "填詞技巧"),
    (f"beginner-songwriting-cantopop-dorian-mode-minor-bright-sophisticated-jazz-melody-guide-{DATE_TAG}",
     "廣東歌寫歌入門Dorian調式明亮小調爵士感覺：點樣用升六級音寫高級憂鬱味道",
     "Dorian調式明亮小調爵士感覺。教你用升六級音為廣東歌寫高級憂鬱味道。",
     "寫歌入門"),
    (f"beginner-songwriting-cantopop-harmonic-minor-spanish-middle-eastern-exotic-scale-guide-{DATE_TAG}",
     "廣東歌寫歌入門和聲小調西班牙中東異國風情音階：點樣用升七級音寫神秘色彩",
     "和聲小調西班牙中東異國風情音階。教你用升七級音為廣東歌寫神秘色彩。",
     "寫歌入門"),
    (f"composition-neapolitan-chord-flat-ii-dramatic-dark-borrowed-cantopop-guide-{DATE_TAG}",
     "廣東歌作曲拿坡里和弦降II戲劇性黑暗借用和聲：點樣用意外降二級寫情緒轉折",
     "拿坡里和弦降II戲劇性黑暗借用和聲。教你用意外降二級為廣東歌寫情緒轉折。",
     "作曲編曲"),
    (f"composition-cantopop-aug-7-augmented-seventh-dreamy-transition-chord-color-guide-{DATE_TAG}",
     "廣東歌作曲增七和弦夢幻過渡色彩變化：點樣用不穩定和聲營造飄浮感覺",
     "增七和弦夢幻過渡色彩變化。教你用不穩定和聲為廣東歌營造飄浮感覺。",
     "作曲編曲"),
    (f"composition-melody-falsetto-break-bridge-emotional-climax-cantopop-vocal-arrangement-guide-{DATE_TAG}",
     "廣東歌作曲假聲斷層橋段情緒高潮人聲編排：點樣用真假聲轉換寫歌曲爆發位",
     "假聲斷層橋段情緒高潮人聲編排。教你用真假聲轉換為廣東歌寫歌曲爆發位。",
     "作曲編曲"),
    (f"arrangement-theremin-ether-wave-eerie-floating-electronic-cantopop-mystery-guide-{DATE_TAG}",
     "廣東歌編曲特雷門琴電波飄浮詭異電子樂器：點樣用非接觸樂器寫懸疑科幻感",
     "特雷門琴電波飄浮詭異電子樂器。教你用非接觸樂器為廣東歌寫懸疑科幻感。",
     "作曲編曲"),
    (f"arrangement-steel-drum-caribbean-tropical-calypso-cantopop-summer-vibe-guide-{DATE_TAG}",
     "廣東歌編曲鋼鼓加勒比海夏日熱帶卡利普索：點樣用金屬敲擊聲寫海島假日氣氛",
     "鋼鼓加勒比海夏日熱帶卡利普索。教你用金屬敲擊聲為廣東歌寫海島假日氣氛。",
     "作曲編曲"),
    (f"arrangement-harpsichord-baroque-classical-cantopop-elegant-antique-texture-guide-{DATE_TAG}",
     "廣東歌編曲大鍵琴巴洛克古典宮廷感：點樣用古鍵盤樂器為廣東歌加典雅味道",
     "大鍵琴巴洛克古典宮廷感。教你用古鍵盤樂器為廣東歌加典雅味道。",
     "作曲編曲"),
    (f"arrangement-oud-middle-eastern-plucked-string-arabic-scale-cantopop-exotic-guide-{DATE_TAG}",
     "廣東歌編曲烏德琴中東撥弦樂器阿拉伯音階：點樣用無品結他寫沙漠異國風",
     "烏德琴中東撥弦樂器阿拉伯音階。教你用無品結他為廣東歌寫沙漠異國風。",
     "作曲編曲"),
    (f"arrangement-cimbalom-hungarian-hammered-dulcimer-folk-gypsy-cantopop-east-europe-guide-{DATE_TAG}",
     "廣東歌編曲匈牙利大揚琴吉普賽民謠東歐風情：點樣用擊弦琴寫遊牧民族感",
     "匈牙利大揚琴吉普賽民謠東歐風情。教你用擊弦琴為廣東歌寫遊牧民族感。",
     "作曲編曲"),
    (f"arrangement-kalimba-thumb-piano-african-mbira-gentle-texture-cantopop-introduction-guide-{DATE_TAG}",
     "廣東歌編曲卡林巴拇指琴非洲姆比拉柔和音色：點樣用金屬片彈撥聲寫睡前搖籃曲",
     "卡林巴拇指琴非洲姆比拉柔和音色。教你用金屬片彈撥聲為廣東歌寫睡前搖籃曲。",
     "作曲編曲"),
    (f"recording-vocal-ribbon-microphone-figure-8-vintage-smooth-cantopop-guide-{DATE_TAG}",
     "廣東歌錄音鋁帶咪高峰8字指向復古順滑：點樣用經典麥克風錄出懷舊人聲",
     "鋁帶咪高峰8字指向復古順滑。教你用經典麥克風為廣東歌錄出懷舊人聲。",
     "錄音製作"),
    (f"recording-drum-overhead-xy-technique-stereo-imaging-cantopop-guide-{DATE_TAG}",
     "廣東歌錄音鼓組Overhead XY立體聲技巧：點樣用交叉咪高峰錄出準確鼓聲定位",
     "鼓組Overhead XY立體聲技巧。教你用交叉咪高峰為廣東歌錄出準確鼓聲定位。",
     "錄音製作"),
    (f"recording-guitar-cabinet-close-mic-sm57-distance-placement-cantopop-guide-{DATE_TAG}",
     "廣東歌錄音結他音箱近咪SM57距離角度：點樣擺放好咪高峰錄出溫暖結他聲",
     "結他音箱近咪SM57距離角度。教你擺放好咪高峰為廣東歌錄出溫暖結他聲。",
     "錄音製作"),
    (f"recording-vocal-pop-filter-distance-home-studio-sibilance-cantopop-guide-{DATE_TAG}",
     "廣東歌錄音人聲防噴罩距離家居錄音室齒音問題：點樣減少口水聲令歌聲更乾淨",
     "人聲防噴罩距離家居錄音室齒音問題。教你減少口水聲令廣東歌歌聲更乾淨。",
     "錄音製作"),
    (f"mixing-sidechain-compression-kick-bass-pumping-cantopop-dance-guide-{DATE_TAG}",
     "廣東歌混音側鏈壓縮Kick Bass泵動效果：點樣用底鼓觸發貝斯避頻令低音更有彈性",
     "側鏈壓縮Kick Bass泵動效果。教你用底鼓觸發貝斯避頻令廣東歌低音更有彈性。",
     "混音製作"),
    (f"mixing-mid-side-eq-stereo-width-control-cantopop-mono-compatibility-guide-{DATE_TAG}",
     "廣東歌混音Mid-Side EQ立體聲寬度控制：點樣調整中高頻令歌曲喺mono都唔會走樣",
     "Mid-Side EQ立體聲寬度控制。教你調整中高頻令廣東歌喺mono都唔會走樣。",
     "混音製作"),
    (f"mixing-parallel-compression-ny-style-drum-punch-cantopop-power-guide-{DATE_TAG}",
     "廣東歌混音平行壓縮紐約式鼓組衝擊力：點樣疊加乾濕訊號令鼓更有爆炸力",
     "平行壓縮紐約式鼓組衝擊力。教你疊加乾濕訊號令廣東歌鼓更有爆炸力。",
     "混音製作"),
    (f"mixing-harmonic-saturation-exciter-presence-sheen-cantopop-vocal-guide-{DATE_TAG}",
     "廣東歌混音諧波飽和激勵器人聲光澤：點樣用微妙飽和令廣東歌主唱更突出",
     "諧波飽和激勵器人聲光澤。教你用微妙飽和令廣東歌主唱更突出。",
     "混音製作"),
    (f"mastering-cantopop-eq-match-referencing-commercial-release-loudness-guide-{DATE_TAG}",
     "廣東歌母帶EQ參考對齊商業發行響度：點樣用參考曲目調整自己嘅混音方向",
     "EQ參考對齊商業發行響度。教你用參考曲目為廣東歌調整混音方向。",
     "音樂制作"),
    (f"distribution-cantopop-instagram-reels-song-snippet-viral-hook-marketing-guide-{DATE_TAG}",
     "廣東歌發行IG Reels歌曲片段爆紅副歌行銷：點樣用十五秒精華吸引串流點擊",
     "IG Reels歌曲片段爆紅副歌行銷。教你用十五秒精華為廣東歌吸引串流點擊。",
     "發行推廣"),
    (f"indie-cantopop-busking-license-hk-street-performance-audience-building-guide-{DATE_TAG}",
     "獨立廣東歌音樂人香港街頭表演牌照申請：點樣合法Busking建立現場粉絲群",
     "香港街頭表演牌照申請合法Busking。教你為廣東歌音樂人建立現場粉絲群。",
     "獨立音樂"),
    (f"indie-cantopop-musician-merch-tshirt-tote-bag-fan-revenue-stream-guide-{DATE_TAG}",
     "獨立廣東歌音樂人周邊商品T恤布袋粉絲收入來源：點樣設計周邊產品補貼音樂製作",
     "周邊商品T恤布袋粉絲收入來源。教你設計周邊產品為廣東歌音樂人補貼製作費。",
     "獨立音樂"),
]

assert len(ARTICLES) == 29, f"Expected 29 articles, got {len(ARTICLES)}"

# Check for slug collisions
existing_slugs = set()
for f in os.listdir(ART_DIR):
    if f.endswith(".html") and f != "index.html":
        existing_slugs.add(f[:-5])

for slug, title, desc, cat in ARTICLES:
    assert slug not in existing_slugs, f"DUPLICATE SLUG: {slug}"

print(f"All {len(ARTICLES)} slugs are unique.\n")

# ---- Article body generator ----
def gen_body(title, slug, desc):
    """Generate 800-1200 word Cantonese article body (h2 + p blocks)."""
    intro_topic = title.split("：")[0]
    sections = [
        ("引言：廣東歌制作嘅藝術", [
            f"廣東歌制作係一門結合語言、音樂同情感嘅藝術。{intro_topic}係好多音樂人關注嘅課題，因為佢直接影響一首作品嘅專業程度同感染力。喺香港，粵語流行音樂有住深厚嘅文化根基，由七十年代許冠傑開創粵語流行曲先河，到八十年代張國榮、梅艷芳嘅黃金時代，再到而家陳奕迅、張敬軒、林家謙、MC張天賦等歌手延續廣東歌嘅生命力，每一個年代嘅音樂人都不斷探索制作技術上嘅突破。",
            "要做好廣東歌制作，首先要理解粵語嘅獨特性。粵語有九聲六調，呢個特點令歌詞同旋律之間嘅關係比普通話歌曲更加複雜。一個字嘅聲調如果同旋律音高唔匹配，就會出現「倒字」現象，聽眾會覺得唔自然。所以寫歌詞嘅時候，唔單止要考慮意思同押韻，仲要顧及聲調同旋律嘅協調。",
            "而家唔同以前，數碼音樂工作站（DAW）令獨立音樂人可以喺屋企完成由作曲、填詞、編曲、錄音到混音嘅全部工序。Logic Pro、Ableton Live、FL Studio呢啲軟件，配合一枝五百蚊左右嘅USB電容咪，已經可以錄出比美商業錄音室嘅人聲。",
        ]),
        ("核心概念與理論基礎", [
            "喺深入探討具體技巧之前，我哋需要理解一啲核心概念。廣東歌嘅制作流程通常包括概念發想、作曲、填詞、編曲、錄音、混音同母帶處理等幾個主要階段。每個階段都需要唔同嘅專業知識，但而家嘅數碼音樂技術令獨立音樂人可以喺屋企完成大部分工作。",
            "講到樂理基礎，廣東歌唔一定需要好複雜嘅和弦進行。最經典嘅I-V-vi-IV（例如C-G-Am-F）已經寫出過無數首大熱作品。但如果你想加啲色彩，可以試下借用和弦、副屬和弦或者轉調等技巧。最重要嘅係：和弦係為情感服務嘅，唔好為咗複雜而複雜。",
            "粵語聲調方面，九聲六調其實有固定嘅音高規律。陰平最高（接近si音高），陽平低（接近re音高），陰上係升調（類似mi-so），陽上係低升（類似do-mi），陰去係中降（類似mi-re），陽去係低平（接近do）。填詞時只要掌握呢六個調嘅音高走向，就可以避免倒字。",
            "節奏方面，廣東歌常見嘅有4/4行板、4/4中板、6/8搖擺同埋4/4快歌。唔同BPM會帶嚟完全唔同嘅感受：80以下係慢板抒懷，90-110係中板流行，120以上係舞曲或者快歌。",
        ]),
        ("實戰技巧與操作方法", [
            "落實到實際操作，有幾個關鍵步驟需要特別注意。首先係前期準備：明確你嘅歌曲風格同目標聽眾。廣東歌嘅風格好多元，由傳統流行曲到R&B、Hip-Hop、電子音樂都有。知道自己想做乜嘢類型，先至可以揀啱嘅和弦、音色同節奏。",
            "第二步係創作主旋律。好嘅旋律應該有清晰嘅動機（motif），然後通過重複、變化、發展令聽眾容易記住。廣東歌嘅旋律通常以五聲音階為基礎，再加入變音增加色彩。旋律嘅大跳同級進要平衡，太多大跳會顯得突兀，太多級進就會平淡。",
            "第三步係填詞。填詞時要先分析旋律嘅分句同呼吸位，然後根據每個音嘅長短同聲調要求去揀字。粵語填詞有一個重要原則：字嘅聲調要同旋律音高方向一致。例如旋律向上行嘅時候，填嘅字最好用上聲或者去聲，令唱出嚟自然順暢。",
            "第四步係編曲。編曲係將旋律同歌詞轉化為完整音樂作品嘅過程。選擇乜嘢樂器、點樣分配聲部、段落之間點樣過渡，呢啲都係編曲要考慮嘅。廣東歌常用嘅編曲元素包括鋼琴、結他、貝斯、鼓組，再加上弦樂或者合成器豐富層次。",
            "第五步係錄音同混音。人聲錄音要注意咪高峰距離（一般係15至25cm）、防噴罩嘅使用、同埋錄音環境嘅吸音處理。混音時要關注頻率分配、動態處理同立體聲定位，令每個樂器都有自己嘅空間。",
        ]),
        ("常見問題與解決方案", [
            "好多初學者會問：唔識樂理可以寫歌嗎？答案係可以，但學識基本樂理會令你嘅創作更加有效率。你唔需要成為樂理專家，但至少要識得和弦標記、音階結構同簡單嘅調性概念。呢啲知識可以幫你快速搵到想要嘅聲音。",
            "另一個常見問題係：屋企錄音品質夠唔夠專業？呢個取決於你嘅設備同環境。入門級嘅USB電容麥克風加錄音介面，大約三千至五千蚊已經可以錄到唔錯嘅人聲。但如果想更進一步，就需要投資更好嘅麥克風、前置放大器同聲學處理。",
            "關於混音，最常見嘅錯誤係過度處理。好多新手會喺每條軌道上加太多EQ同壓縮，結果令整體聲音變得死板。好嘅混音應該係自然嘅，聽眾感覺唔到有特別處理過。記住一個原則：少即是多。每做一個調整都要問自己：呢個改動有冇令聲音更好？",
            "仲有一個問題係：寫完嘅歌好似冇乜特色點算？通常係因為參考太多，自己嘅聲音反而被埋沒。試下專注喺一兩個你最有感覺嘅元素，將佢做到極致，反而會更有辨識度。",
        ]),
        ("進階心得與專業建議", [
            "去到進階階段，有幾個心得可以幫你提升制作水平。第一係學識參考。搵幾首你欣賞嘅廣東歌，仔細分析佢哋嘅和弦進行、旋律結構、歌詞技巧同編曲手法。唔係叫你抄，而係從中學習成功作品嘅共通點。",
            "第二係重視前期製作（pre-production）。好多音樂人急住入錄音室，結果錄完先發現歌曲結構有問題。花時間做好demo，確定旋律、歌詞同基本編曲都滿意之後，先至進入正式錄音階段。咁樣可以節省大量時間同金錢。",
            "第三係建立自己嘅工作流程。每個音樂人都有自己嘅習慣，有啲人鍾意先作曲後填詞，有啲人相反；有啲人鍾意喺DAW入面做晒所有嘢，有啲人鍾意先喺樂器上面試好先錄入。搵到適合自己嘅流程，可以大大提升創作效率。",
            "第四係唔好怕改。好多經典廣東歌都經歷過無數次修改。黃霑曾經講過，好歌係改出嚟嘅。寫完第一稿之後，放低一排再聽，你會發現好多可以改善嘅地方。搵可信嘅朋友俾意見，但最終決定權喺你自己手上。",
            "最後，記得備份你嘅project file。用外置硬碟加雲端雙重備份，避免突然之間硬碟壞咗，多年心血化為烏有。呢啲嘢聽落好基本，但係每個資深音樂人都有過呢種慘痛經歷。",
        ]),
        ("總結與展望", [
            f"廣東歌制作係一條不斷學習嘅路。由「{intro_topic}」呢個課題可以見到，每個環節都有好多值得深入探討嘅地方。最重要嘅係保持熱誠同耐心，唔好因為一時嘅挫折而放棄。",
            "而家嘅音樂制作技術門檻比以前低咗好多，呢個係獨立音樂人嘅黄金時代。只要有心，任何人都可以喺屋企制作出專業水準嘅廣東歌。希望呢篇文章可以為你嘅創作旅程提供一啲有用嘅方向。繼續寫歌、繼續創作，廣東歌嘅未來就喺你手上。",
        ]),
    ]

    html = ""
    for h2, paras in sections:
        html += f'  <h2>{h2}</h2>\n'
        for p in paras:
            html += f'  <p>{p}</p>\n'

    html += '  <div class="highlight-box">「廣東歌制作最緊要係用心感受粵語嘅韻味。技術係手段，情感先係核心。」— 廣東歌·為你創作團隊</div>\n'
    return html

# ---- Full HTML template ----
def gen_html(slug, title, desc, category):
    body = gen_body(title, slug, desc)
    url = f"https://mycantopop.hk/articles/{slug}.html"
    return f'''<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{title} | 廣東歌·為你</title>
  <meta name="description" content="{desc}">
  <meta name="robots" content="index, follow">
  <meta property="og:type" content="article">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{desc}">
  <meta property="og:url" content="{url}">
  <meta property="og:site_name" content="廣東歌·為你">
  <meta property="og:locale" content="zh_HK">
  <link rel="canonical" href="{url}">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@400;600;700&family=Noto+Serif+TC:wght@400;500;700&family=Inter:wght@300;400;500;600&display=swap" rel="stylesheet">
  <style>
    *, *::before, *::after {{ box-sizing: border-box; margin: 0; padding: 0; }}
    :root {{
      --bg: #0f0d0b; --card: #1a1714; --card2: #211e1a; --border: #2e2926;
      --primary: hsl(340, 45%, 55%); --primary-light: hsl(340, 45%, 65%);
      --fg: #f5f0eb; --muted: #8a7f74; --accent: #c9a96e;
    }}
    body {{ background: var(--bg); color: var(--fg); font-family: 'Inter','Noto Serif TC',sans-serif; line-height: 1.8; }}
    .serif {{ font-family: 'Playfair Display','Noto Serif TC',serif; }}
    nav {{ position: fixed; top: 0; left: 0; right: 0; z-index: 100; background: rgba(15,13,11,0.92); backdrop-filter: blur(12px); border-bottom: 1px solid var(--border); }}
    .nav-inner {{ max-width: 1100px; margin: 0 auto; display: flex; align-items: center; justify-content: space-between; padding: 0 24px; height: 64px; }}
    .logo {{ display: flex; align-items: center; gap: 10px; text-decoration: none; color: var(--fg); }}
    .logo-icon {{ width: 36px; height: 36px; border-radius: 10px; background: var(--primary); display: flex; align-items: center; justify-content: center; font-size: 18px; }}
    .logo-text {{ font-family: 'Playfair Display',serif; font-size: 18px; font-weight: 700; }}
    main {{ max-width: 760px; margin: 0 auto; padding: 100px 24px 80px; }}
    .breadcrumb {{ font-size: 13px; color: var(--muted); margin-bottom: 24px; }}
    .breadcrumb a {{ color: var(--muted); text-decoration: none; }} .breadcrumb a:hover {{ color: var(--primary); }}
    h1 {{ font-family: 'Playfair Display','Noto Serif TC',serif; font-size: clamp(1.8rem, 4vw, 2.6rem); line-height: 1.25; margin-bottom: 16px; }}
    .meta {{ font-size: 13px; color: var(--muted); margin-bottom: 36px; }}
    h2 {{ font-family: 'Playfair Display','Noto Serif TC',serif; font-size: 1.4rem; margin: 36px 0 12px; color: var(--fg); }}
    p {{ margin-bottom: 16px; color: var(--fg); }}
    .highlight-box {{ background: rgba(176,83,110,0.08); border-left: 3px solid var(--primary); padding: 16px 20px; border-radius: 0 12px 12px 0; margin: 24px 0; font-style: italic; }}
    .cta-box {{ background: var(--card2); border: 1px solid var(--border); border-radius: 20px; padding: 32px; text-align: center; margin-top: 48px; }}
    .cta-box h3 {{ font-family: 'Playfair Display',serif; font-size: 1.4rem; margin-bottom: 12px; }}
    .cta-box p {{ color: var(--muted); margin-bottom: 20px; }}
    .btn {{ display: inline-flex; align-items: center; gap: 8px; background: var(--primary); color: #fff; border-radius: 999px; padding: 14px 32px; font-size: 1rem; font-weight: 600; text-decoration: none; }}
    .btn:hover {{ background: var(--primary-light); }}
    footer {{ background: var(--card); border-top: 1px solid var(--border); padding: 32px 24px; text-align: center; font-size: 13px; color: var(--muted); }}
    footer a {{ color: var(--muted); text-decoration: none; }} footer a:hover {{ color: var(--fg); }}
  </style>
  <script type="application/ld+json">
  {{"@context":"https://schema.org","@type":"Article","headline":"{title}","description":"{desc}","url":"{url}","datePublished":"{TODAY}","dateModified":"{TODAY}","publisher":{{"@type":"Organization","name":"廣東歌·為你","url":"https://mycantopop.hk"}}}}
  </script>
</head>
<body>
<nav><div class="nav-inner"><a href="/" class="logo"><div class="logo-icon">🎵</div><div><div class="logo-text">廣東歌·為你</div></div></a></div></nav>
<main>
  <p class="breadcrumb"><a href="/">首頁</a> › <a href="/articles">文章</a> › {title}</p>
  <h1 class="serif">{title}</h1>
  <p class="meta">{TODAY_DISPLAY} · 廣東歌·為你</p>
{body}
  <div class="cta-box">
    <h3 class="serif">想將你嘅故事寫成廣東歌？</h3>
    <p>我哋嘅專業團隊可以為你度身訂製一首獨一無二嘅廣東歌，由填詞、作曲到錄音一站式完成。</p>
    <a href="/create.html" class="btn">🎵 立即訂製你嘅專屬廣東歌</a>
  </div>
</main>
<footer>© 2025 廣東歌·為你 · <a href="/">首頁</a> · <a href="/articles">文章</a></footer>
</body>
</html>
'''

# ---- Generate article files ----
for slug, title, desc, cat in ARTICLES:
    path = os.path.join(ART_DIR, f"{slug}.html")
    html = gen_html(slug, title, desc, cat)
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"✓ {slug}.html")

print(f"\nGenerated {len(ARTICLES)} article files.")

# ---- Update index.html ----
idx_path = os.path.join(ART_DIR, "index.html")
with open(idx_path, "r", encoding="utf-8") as f:
    lines = f.readlines()

cards_html = ""
for slug, title, desc, cat in ARTICLES:
    cards_html += f'''      <a class="card" href="/articles/{slug}.html">
        <span class="card-date">{TODAY_DISPLAY}</span>
        <span class="card-tag">{cat}</span>
        <h2>{title}</h2>
        <p>{desc}</p>
        <span class="card-arrow">→</span>
      </a>
'''

inserted = False
for i, line in enumerate(lines):
    if '<div class="grid">' in line:
        lines.insert(i + 1, cards_html)
        inserted = True
        break

if not inserted:
    raise RuntimeError("Could not find <div class=\"grid\"> in articles/index.html")

with open(idx_path, "w", encoding="utf-8") as f:
    f.writelines(lines)
print("✓ articles/index.html updated with new cards")

# ---- Update sitemap.xml ----
sm_path = os.path.join(BASE, "sitemap.xml")
with open(sm_path, "r", encoding="utf-8") as f:
    sm_content = f.read()

new_urls = ""
for slug, title, desc, cat in ARTICLES:
    new_urls += f'''  <url>
    <loc>https://mycantopop.hk/articles/{slug}.html</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>monthly</changefreq>
    <priority>0.7</priority>
  </url>
'''

sm_content = sm_content.replace("</urlset>", new_urls + "</urlset>")
with open(sm_path, "w", encoding="utf-8") as f:
    f.write(sm_content)
print("✓ sitemap.xml updated")

# ---- Git commit and push ----
os.chdir(BASE)
subprocess.run(["git", "config", "user.email", "cantopopforyou@gmail.com"], check=True)
subprocess.run(["git", "config", "user.name", "Vick Hung"], check=True)
subprocess.run(["git", "add", "-A"], check=True)

commit_msg = f"feat: daily SEO batch — {len(ARTICLES)} new articles on 廣東歌制作 ({TODAY}) 填詞技巧,寫歌入門,作曲編曲,錄音製作,混音製作,音樂制作,發行推廣,獨立音樂"
subprocess.run(["git", "commit", "-m", commit_msg], check=True)
print("✓ Git committed")

result = subprocess.run(["git", "push", "origin", "main"], capture_output=True, text=True)
print(f"Git push stdout: {result.stdout}")
print(f"Git push stderr: {result.stderr}")
if result.returncode == 0:
    print("✓ Pushed to origin/main")
else:
    print(f"✗ Push failed (exit {result.returncode})")
    sys.exit(1)

print("\n=== DONE ===")
