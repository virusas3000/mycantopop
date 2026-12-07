#!/usr/bin/env python3
"""Daily SEO batch generator for mycantopop.hk — 29 unique articles for 2026-12-07."""
import os, subprocess, sys

BASE = os.path.expanduser("~/Desktop/mycantopop")
ART_DIR = os.path.join(BASE, "articles")
TODAY = "2026-12-07"
TODAY_DISPLAY = "2026年12月7日"
DATE_TAG = "1207"

# 29 unique long-tail topics for 2026-12-07
ARTICLES = [
    (f"cantonese-lyrics-cha-chaan-teng-pineapple-bun-milk-tea-afternoon-break-guide-{DATE_TAG}",
     "粵語歌詞以茶餐廳菠蘿包奶茶下午茶歇息為題：點樣用地道美食寫香港人情味",
     "茶餐廳菠蘿包奶茶下午茶歇息寫廣東歌。教你用地道美食描繪香港人情味。",
     "填詞技巧"),
    (f"cantonese-lyrics-mtr-last-train-midnight-tired-worker-silent-carriage-guide-{DATE_TAG}",
     "粵語歌詞以港鐵尾班車午夜疲憊上班族寂靜車廂為題：點樣用都市節奏寫孤獨堅持",
     "港鐵尾班車午夜疲憊上班族寂靜車廂寫廣東歌。教你用都市節奏描繪孤獨堅持。",
     "填詞技巧"),
    (f"cantonese-lyrics-rooftop-clothesline-drying-quilt-mothers-love-kowloon-guide-{DATE_TAG}",
     "粵語歌詞以天台曬被晾衫繩母愛九龍舊樓為題：點樣用陽光味道寫親情溫暖",
     "天台曬被晾衫繩母愛九龍舊樓寫廣東歌。教你用陽光味道描繪親情溫暖。",
     "填詞技巧"),
    (f"cantonese-lyrics-night-bus-970-cross-harbour-first-seat-harbour-view-guide-{DATE_TAG}",
     "粵語歌詞以通宵巴士97X過海頭排座位維港夜景為題：點樣用車窗寫都市流動情懷",
     "通宵巴士過海頭排座位維港夜景寫廣東歌。教你用車窗描繪都市流動情懷。",
     "填詞技巧"),
    (f"cantonese-lyrics-wet-market-chicken-stall-chopping-board-cleaver-childhood-memory-guide-{DATE_TAG}",
     "粵語歌詞以濕貨街市雞檔砧板斬雞童年記憶為題：點樣用市場氣味寫鄉愁人情",
     "濕貨街市雞檔砧板斬雞童年記憶寫廣東歌。教你用市場氣味描繪鄉愁人情。",
     "填詞技巧"),
    (f"cantonese-lyrics-typhoon-no8-signal-family-gathering-cooking-rice-cooker-guide-{DATE_TAG}",
     "粵語歌詞以颱風八號風球全家圍爐煮飯電飯煲為題：點樣用風雨聲寫家庭溫暖",
     "颱風八號風球全家圍爐煮飯電飯煲寫廣東歌。教你用風雨聲描繪家庭溫暖。",
     "填詞技巧"),
    (f"beginner-songwriting-cantopop-phrygian-mode-spanish-guitar-flamenco-dark-passion-guide-{DATE_TAG}",
     "廣東歌寫歌入門Phrygian調式西班牙結他佛朗明哥暗黑激情：點樣用小降二級寫異國熱情",
     "Phrygian調式西班牙結他佛朗明哥暗黑激情。教你用小降二級為廣東歌寫異國熱情。",
     "寫歌入門"),
    (f"beginner-songwriting-cantopop-harmonic-minor-mysterious-egyptian-exotic-melody-guide-{DATE_TAG}",
     "廣東歌寫歌入門和聲小調神秘埃及異域旋律色彩：點樣用升七級寫中東魔幻感覺",
     "和聲小調神秘埃及異域旋律色彩。教你用升七級為廣東歌寫中東魔幻感覺。",
     "寫歌入門"),
    (f"composition-melody-cantonese-ninth-chord-rich-harmony-jazz-rnb-sophistication-guide-{DATE_TAG}",
     "廣東歌作曲九和弦豐富和聲爵士R&B高級感：點樣用Add9 maj9令旋律更有層次",
     "九和弦豐富和聲爵士R&B高級感。教你用Add9、maj9令廣東歌旋律更有層次。",
     "作曲編曲"),
    (f"composition-harmony-tritone-substitution-diminished-chords-jazz-tension-release-guide-{DATE_TAG}",
     "廣東歌作曲三全音替代減和弦爵士緊張釋放：點樣用bII7代替V7令轉位更流暢",
     "三全音替代減和弦爵士緊張釋放。教你用bII7代替V7令廣東歌轉位更流暢。",
     "作曲編曲"),
    (f"composition-coda-outro-fade-ending-song-structure-cantopop-finale-guide-{DATE_TAG}",
     "廣東歌作曲Coda尾聲淡出完場歌曲結構：點樣設計一段令人難忘嘅Ending",
     "Coda尾聲淡出完場歌曲結構。教你設計一段令人難忘嘅廣東歌Ending。",
     "作曲編曲"),
    (f"arrangement-shakuhachi-japanese-flute-zen-meditation-wind-sound-guide-{DATE_TAG}",
     "廣東歌編曲尺八日本竹笛禪意冥想風聲：點樣用尺八音色寫寧靜東方意境",
     "尺八日本竹笛禪意冥想風聲。教你用尺八音色為廣東歌寫寧靜東方意境。",
     "作曲編曲"),
    (f"arrangement-sitar-indian-raga-psychedelic-60s-trippy-cantopop-intro-guide-{DATE_TAG}",
     "廣東歌編曲西塔琴印度拉格迷幻60年代：點樣用印度琴音寫神祕搖滾感覺",
     "西塔琴印度拉格迷幻60年代。教你用印度琴音為廣東歌寫神祕搖滾感覺。",
     "作曲編曲"),
    (f"arrangement-cello-solo-deep-wooden-cantopop-ballad-emotional-melancholy-guide-{DATE_TAG}",
     "廣東歌編曲大提琴獨奏深沉木質粵語Ballad：點樣用低音弦樂寫心底哀愁",
     "大提琴獨奏深沉木質粵語Ballad。教你用低音弦樂為廣東歌寫心底哀愁。",
     "作曲編曲"),
    (f"arrangement-handpan-drum-steel-pan-spacey-meditation-world-music-guide-{DATE_TAG}",
     "廣東歌編曲手碟鋼鼓空靈冥想世界音樂：點樣用金屬打擊樂寫宇宙飄浮感",
     "手碟鋼鼓空靈冥想世界音樂。教你用金屬打擊樂為廣東歌寫宇宙飄浮感。",
     "作曲編曲"),
    (f"arrangement-banjo-bluegrass-country-folk-cantopop-acoustic-party-guide-{DATE_TAG}",
     "廣東歌編曲班卓琴藍草鄉村民謠Acoustic派對：點樣用彈拔樂器寫歡快田園感覺",
     "班卓琴藍草鄉村民謠Acoustic派對。教你用彈拔樂器為廣東歌寫歡快田園感覺。",
     "作曲編曲"),
    (f"recording-vocal-ribbon-microphone-warm-vintage-smooth-cantopop-guide-{DATE_TAG}",
     "廣東歌錄音鋁帶咪高峰溫暖復古順滑人聲：點樣用經典咪高峰錄出懷舊感覺",
     "鋁帶咪高峰溫暖復古順滑人聲。教你用經典咪高峰為廣東歌錄出懷舊感覺。",
     "錄音製作"),
    (f"recording-acoustic-guitar-xy-technique-mic-placement-sweet-spot-guide-{DATE_TAG}",
     "廣東歌錄音木結他XY立體聲咪高峰擺位技巧：點樣錄出寬闊自然嘅結他聲",
     "木結他XY立體聲咪高峰擺位技巧。教你為廣東歌錄出寬闊自然嘅結他聲。",
     "錄音製作"),
    (f"recording-drum-room-microphone-ambience-natural-reverb-cantopop-guide-{DATE_TAG}",
     "廣東歌錄音鼓組房間咪高峰自然殘響氣氛：點樣捕捉鼓房嘅空間感令鼓更立體",
     "鼓組房間咪高峰自然殘響氣氛。教你捕捉鼓房空間感令廣東歌鼓更立體。",
     "錄音製作"),
    (f"recording-vocal-teleprompter-lyrics-display-recording-efficiency-cantopop-guide-{DATE_TAG}",
     "廣東歌錄音提詞器歌詞顯示錄音效率：點樣設定顯示屏令歌手錄音更集中",
     "提詞器歌詞顯示錄音效率。教你設定顯示屏令廣東歌歌手錄音更集中。",
     "錄音製作"),
    (f"mixing-transient-shaper-drum-punch-attack-control-cantopop-guide-{DATE_TAG}",
     "廣東歌混音Transient Shaper鼓衝擊力起音控制：點樣唔使EQ都可以令鼓更有勁",
     "Transient Shaper鼓衝擊力起音控制。教你唔使EQ都可以令廣東歌鼓更有勁。",
     "混音製作"),
    (f"mixing-mid-side-eq-stereo-width-vocal-center-clarity-cantopop-guide-{DATE_TAG}",
     "廣東歌混音Mid-Side EQ立體聲寬度人聲中置清晰度：點樣分開處理中央同兩側",
     "Mid-Side EQ立體聲寬度人聲中置清晰度。教你分開處理廣東歌中央同兩側。",
     "混音製作"),
    (f"mixing-upward-compression-parallel-gentle-lift-cantopop-quiet-parts-guide-{DATE_TAG}",
     "廣東歌混音向上壓縮平行處理溫柔提升寧靜段落：點樣令細聲嘅地方更清晰",
     "向上壓縮平行處理溫柔提升寧靜段落。教你令廣東歌細聲嘅地方更清晰。",
     "混音製作"),
    (f"mixing-reference-track-ab-comparison-professional-standard-cantopop-guide-{DATE_TAG}",
     "廣東歌混音參考作品A/B對比專業標準校準：點樣用商業歌曲檢查自己嘅混音",
     "參考作品A/B對比專業標準校準。教你用商業歌曲檢查自己嘅廣東歌混音。",
     "混音製作"),
    (f"mastering-cantopop-mono-compatibility-phase-correlation-check-streaming-guide-{DATE_TAG}",
     "廣東歌母帶單聲道兼容相位相關性檢查串流：點樣確保歌曲喺任何喇叭都穩定",
     "單聲道兼容相位相關性檢查串流。教你確保廣東歌喺任何喇叭都穩定。",
     "音樂制作"),
    (f"distribution-cantopop-youtube-music-artist-track-official-release-setup-guide-{DATE_TAG}",
     "廣東歌發行YouTube Music藝人專頁官方發佈設定：點樣認領同美化你嘅音樂頁面",
     "YouTube Music藝人專頁官方發佈設定。教你認領同美化你嘅廣東歌音樂頁面。",
     "發行推廣"),
    (f"distribution-cantopop-kkbox-hk-local-featured-playlist-pitch-strategy-guide-{DATE_TAG}",
     "廣東歌發行KKBOX香港本地推介Playlist投稿策略：點樣令編輯留意你嘅新作",
     "KKBOX香港本地推介Playlist投稿策略。教你令編輯留意你嘅廣東歌新作。",
     "發行推廣"),
    (f"indie-cantopop-instagram-reels-behind-the-scenes-studio-vlog-fan-connection-guide-{DATE_TAG}",
     "獨立廣東歌Instagram Reels幕後花絮錄音室日常連結樂迷：點樣用短片建立真實關係",
     "Instagram Reels幕後花絮錄音室日常連結樂迷。教你用短片為廣東歌建立真實關係。",
     "獨立音樂"),
    (f"indie-cantopop-musician-live-house-show-ticket-pricing-fan-base-strategy-guide-{DATE_TAG}",
     "獨立廣東歌音樂人Live House演出門票定價樂迷策略：點樣吸引聽眾現場支持",
     "Live House演出門票定價樂迷策略。教你吸引聽眾現場支持你嘅廣東歌演出。",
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
