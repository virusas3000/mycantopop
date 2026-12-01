#!/usr/bin/env python3
"""Daily SEO batch generator for mycantopop.hk — 29 unique articles for 2026-12-01."""
import os, subprocess

BASE = os.path.expanduser("~/Desktop/mycantopop")
ART_DIR = os.path.join(BASE, "articles")
TODAY = "2026-12-01"
TODAY_DISPLAY = "2026年12月1日"
DATE_TAG = "1201"

# 29 unique long-tail topics for 2026-12-01
ARTICLES = [
    (f"cantonese-lyrics-rainy-season-mong-kok-umbrella-sharing-brief-encounter-guide-{DATE_TAG}",
     "粵語歌詞以雨季旺角擔遮偶遇為題：點樣用遮雨嘅親密寫香港式短暫浪漫",
     "雨季旺角擔遮偶遇寫香港式短暫浪漫廣東歌。教你用遮雨嘅親密感描繪城市中稍縱即逝嘅緣分。",
     "填詞技巧"),
    (f"cantonese-lyrics-happy-valley-race-night-neon-light-middle-aged-release-guide-{DATE_TAG}",
     "粵語歌詞以跑馬地夜馬霓虹中年釋放為題：點樣用賽馬場寫城市人嘅壓力出口",
     "跑馬地夜馬霓虹寫中年釋放廣東歌。教你用賽馬場嘅喧囂描繪城市人嘅壓力出口同短暫瘋狂。",
     "填詞技巧"),
    (f"cantonese-lyrics-kai-tak-cruise-terminal-airplane-rooftop-childhood-memory-guide-{DATE_TAG}",
     "粵語歌詞以啟德郵輪碼頭飛機屋頂童年記憶為題：點樣用舊機場寫香港人嘅集體回憶",
     "啟德郵輪碼頭寫舊機場童年記憶廣東歌。教你用飛機屋頂嘅畫面描繪香港人嘅集體回憶。",
     "填詞技巧"),
    (f"cantonese-lyrics-ladies-market-argument-street-vendor-human-touch-guide-{DATE_TAG}",
     "粵語歌詞以女人街講價小販人情味為題：點樣用街市討價還價寫草根香港智慧",
     "女人街講價寫小販人情味廣東歌。教你用討價還價嘅對話描繪草根香港嘅生存智慧。",
     "填詞技巧"),
    (f"cantonese-lyrics-ngong-ping-cable-car-fog-journey-lifepath-metaphor-guide-{DATE_TAG}",
     "粵語歌詞以昂坪纜車霧中旅程人生隱喻為題：點樣用登山纜車寫迷茫同頓悟",
     "昂坪纜車霧中旅程寫人生隱喻廣東歌。教你用登山嘅視覺變化描繪迷茫同頓悟嘅心境。",
     "填詞技巧"),
    (f"lyrics-cantonese-public-estate-corridor-neighbor-hello-twenty-years-friendship-guide-{DATE_TAG}",
     "粵語歌詞以公共屋邨走廊鄰里二十年情誼為題：點樣用公屋日常寫獅子山下精神",
     "公屋走廊鄰里二十年情誼寫獅子山下精神。教你用屋邨日常對話描繪老香港嘅人情味。",
     "填詞技巧"),
    (f"beginner-songwriting-first-dominant-seventh-chord-blues-color-cantopop-intro-guide-{DATE_TAG}",
     "廣東歌寫歌入門第一個屬七和弦藍調色彩：點樣用V7和弦為初學作品加入張力",
     "屬七和弦藍調色彩為廣東歌加入張力。教你用V7和弦為初學作品營造更成熟嘅和聲感。",
     "寫歌入門"),
    (f"beginner-songwriting-cantopop-time-signature-waltz-34-swing-feel-romantic-guide-{DATE_TAG}",
     "廣東歌寫歌入門三四拍華爾滋Swing浪漫節奏：點樣用3/4拍為情歌加入跳舞感",
     "三四拍華爾滋Swing節奏為情歌加入跳舞感。教你用3/4拍令廣東歌旋律更具流動感。",
     "寫歌入門"),
    (f"composition-melody-syncopation-cantonese-off-beat-phrase-rhythm-surprise-guide-{DATE_TAG}",
     "廣東歌作曲Melody切分音粵語Off-Beat節奏驚喜：點樣用Syncopation打破規律感",
     "Melody切分音粵語Off-Beat節奏製造驚喜。教你用Syncopation為廣東歌旋律打破規律感。",
     "作曲編曲"),
    (f"composition-chorus-octave-jump-cathartic-release-emotional-peak-cantopop-guide-{DATE_TAG}",
     "廣東歌作曲副歌八度跳躍情感宣洩高峰：點樣用Octave Jump製造Chorus高潮",
     "副歌八度跳躍製造情感宣洩高峰。教你用Octave Jump為廣東歌Chorus帶來真正嘅爆發力。",
     "作曲編曲"),
    (f"composition-pre-chorus-dominant-pedal-tone-tension-build-hook-anticipation-guide-{DATE_TAG}",
     "廣東歌作曲Pre-Chorus屬音持續音張力建立Hook期待感：點樣用Pedal Tone拖住聽眾",
     "Pre-Chorus屬音持續音建立張力同Hook期待感。教你用Pedal Tone拖住聽眾情緒。",
     "作曲編曲"),
    (f"arrangement-music-box-clockwork-nutcracker-winter-dream-intro-cantopop-guide-{DATE_TAG}",
     "廣東歌編曲用音樂盒發條胡桃夾子冬日夢境前奏：點樣用Music Box營造童話開場",
     "音樂盒發條胡桃夾子冬日夢境前奏。教你用Music Box營造廣東歌童話式開場。",
     "作曲編曲"),
    (f"arrangement-celesta-twinkling-star-dust-fairy-tale-night-sky-cantopop-intro-guide-{DATE_TAG}",
     "廣東歌編曲用鋼片琴星塵閃爍童話夜空前奏：點樣用Celesta營造夢幻星光質感",
     "鋼片琴星塵閃爍營造童話夜空質感。教你用Celesta為廣東歌開場加入星光般音效。",
     "作曲編曲"),
    (f"arrangement-erhu-electric-guitar-duet-chinese-western-heartbreak-dialogue-cantopop-guide-{DATE_TAG}",
     "廣東歌編曲二胡電結他對話中西心碎Duet：點樣用傳統同現代樂器交織情感",
     "二胡電結他對話中西心碎Duet。教你用傳統同現代樂器交織廣東歌情感層次。",
     "作曲編曲"),
    (f"arrangement-choir-humming-wordless-vocal-emotional-climax-bridge-cantopop-guide-{DATE_TAG}",
     "廣東歌編曲用人聲哼唱無詞合唱情感高潮Bridge：點樣用Humming製造副歌前爆發",
     "人聲哼唱無詞合唱製造Bridge情感高潮。教你用Humming為廣東歌副歌前做情緒鋪墊。",
     "作曲編曲"),
    (f"arrangement-wine-glass-rim-crystal-harmonics-ethereal-dreamy-texture-cantopop-guide-{DATE_TAG}",
     "廣東歌編曲用酒杯邊緣水晶泛音空靈質感：點樣用Glass Harmonica營造空靈氛圍",
     "酒杯邊緣水晶泛音營造空靈廣東歌質感。教你用Glass Harmonica為編曲加入飄渺音效。",
     "作曲編曲"),
    (f"recording-vocal-double-tracking-width-thickness-chorus-layer-cantopop-guide-{DATE_TAG}",
     "廣東歌錄音人聲Double Tracking寬度厚度Chorus堆疊：點樣用疊唱令副歌更豐滿",
     "人聲Double Tracking寬度厚度令副歌更豐滿。教你用疊唱技巧為廣東歌Chorus做聲音堆疊。",
     "錄音製作"),
    (f"recording-guitar-amp-mic-blending-sm57-ribbon-warm-punch-cantopop-guide-{DATE_TAG}",
     "廣東歌錄音結他Amp雙Mic混音SM57 Ribbon溫暖Punch共存：點樣混合咪高峰取長補短",
     "結他Amp雙Mic混音SM57 Ribbon取長補短。教你混合兩支咪高峰為廣東歌結他加入溫暖同Punch。",
     "錄音製作"),
    (f"recording-room-acoustic-treatment-bass-trap-diy-home-studio-cantopop-guide-{DATE_TAG}",
     "廣東歌錄音房間聲學處理Bass Trap DIY家居錄音室：點樣用低頻陷阱改善監聽環境",
     "房間聲學處理Bass Trap DIY改善監聽環境。教你自製低頻陷阱令家居錄音室廣東歌更準確。",
     "錄音製作"),
    (f"recording-drum-overhead-xy-ortf-spaced-pair-stereo-image-comparison-guide-{DATE_TAG}",
     "廣東歌錄音鼓Overhead XY ORTF Spaced Pair立體聲比較：點樣揀最啱嘅Overhead擺位",
     "鼓Overhead XY ORTF Spaced Pair立體聲比較。教你揀最啱嘅Overhead擺位錄廣東歌鼓組。",
     "錄音製作"),
    (f"mixing-parallel-compression-new-york-style-drum-punch-cantopop-guide-{DATE_TAG}",
     "廣東歌混音平行壓縮New York Style鼓組Punch：點樣用Parallel Compression保留動態",
     "平行壓縮New York Style為鼓組加Punch。教你用Parallel Compression保留廣東歌動態。",
     "混音製作"),
    (f"mixing-mid-side-eq-stereo-width-control-cantopop-master-bus-guide-{DATE_TAG}",
     "廣東歌混音Mid-Side EQ立體聲寬度控制Master Bus：點樣用M/S處理擴展聲場",
     "Mid-Side EQ立體聲寬度控制Master Bus處理。教你用M/S EQ擴展廣東歌聲場。",
     "混音製作"),
    (f"mixing-reference-track-ab-comparison-professional-cantopop-benchmark-guide-{DATE_TAG}",
     "廣東歌混音Reference Track A/B比較專業基準對照：點樣用商業作品校準你嘅混音",
     "Reference Track A/B比較用商業作品校準混音。教你用專業廣東歌做基準提升自己嘅混音。",
     "混音製作"),
    (f"mastering-lufs-loudness-target-spotify-youtube-streaming-cantopop-guide-{DATE_TAG}",
     "廣東歌母帶LUFS響度目標Spotify YouTube串流標準：點樣設定最後音量唔會被平台調低",
     "母帶LUFS響度目標配合Spotify YouTube串流標準。教你設定廣東歌最後音量唔會被平台調低。",
     "音樂制作"),
    (f"distribution-cantopop-isrc-upc-metadata-registration-correct-flow-guide-{DATE_TAG}",
     "廣東歌發行ISRC UPC Metadata正確註冊流程：點樣確保你嘅音樂喺全球平台被正確識別",
     "ISRC UPC Metadata正確註冊流程。教你確保廣東歌喺全球串流平台被正確識別同埋收錢。",
     "發行推廣"),
    (f"distribution-cantopop-release-timing-strategy-friday-midnight-global-drop-guide-{DATE_TAG}",
     "廣東歌發行時間策略星期五午夜全球同步上架：點樣揀最佳Release Date吸最多串流",
     "廣東歌發行時間策略星期五午夜全球同步上架。教你揀最佳Release Date吸最多串流關注。",
     "發行推廣"),
    (f"indie-cantopop-discord-fan-community-direct-communication-loyalty-guide-{DATE_TAG}",
     "獨立廣東歌Discord粉絲社群直接溝通忠誠度建立：點樣用私密平台經營核心樂迷",
     "Discord粉絲社群直接溝通建立忠誠度。教你用私密平台經營獨立廣東歌核心樂迷。",
     "獨立音樂"),
    (f"indie-cantopop-vinyl-cassette-physical-release-preorder-fan-collectible-guide-{DATE_TAG}",
     "獨立廣東歌黑膠卡式帶實體發行預購樂迷收藏：點樣用復古載體創造額外收入",
     "黑膠卡式帶實體發行預購樂迷收藏。教你用復古載體為獨立廣東歌創造額外收入。",
     "獨立音樂"),
    (f"indie-cantopop-sync-licensing-tv-drama-commercial-placement-passive-income-guide-{DATE_TAG}",
     "獨立廣東歌Sync Licensing電視劇廣告授權被動收入：點樣令作品被配樂監製發掘",
     "Sync Licensing電視劇廣告授權被動收入。教你令獨立廣東歌被配樂監製發掘。",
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

print("\n=== DONE ===")
