#!/usr/bin/env python3
"""Daily SEO batch generator for mycantopop.hk — 29 unique articles for 2026-12-03."""
import os, subprocess

BASE = os.path.expanduser("~/Desktop/mycantopop")
ART_DIR = os.path.join(BASE, "articles")
TODAY = "2026-12-03"
TODAY_DISPLAY = "2026年12月3日"
DATE_TAG = "1203"

# 29 unique long-tail topics for 2026-12-03
ARTICLES = [
    (f"cantonese-lyrics-tsim-sha-tsui-pier-clock-tower-evening-date-anticipation-guide-{DATE_TAG}",
     "粵語歌詞以尖沙咀碼頭鐘樓傍晚約會期待為題：點樣用海景鐘聲寫心跳時刻",
     "尖沙咀碼頭鐘樓傍晚約會期待寫廣東歌。教你用海景同鐘聲描繪約會前嘅心跳。",
     "填詞技巧"),
    (f"cantonese-lyrics-sham-shui-po-fabric-market-grandma-sewing-childhood-memory-guide-{DATE_TAG}",
     "粵語歌詞以深水埗布市場婆婆車衣童年回憶為題：點樣用舊布味寫親情溫度",
     "深水埗布市場婆婆車衣童年回憶寫廣東歌。教你用舊布味描繪親情嘅溫度。",
     "填詞技巧"),
    (f"cantonese-lyrics-victoria-park-morning-tai-chi-elderly-slow-living-guide-{DATE_TAG}",
     "粵語歌詞以維園晨运太極長者慢活為題：點樣用公園晨光寫城市節奏",
     "維園晨运太極長者慢活寫廣東歌。教你用公園晨光描繪城市另一種節奏。",
     "填詞技巧"),
    (f"cantonese-lyrics-causeway-bay-bookstore-second-hand-book-page-scent-old-friend-guide-{DATE_TAG}",
     "粵語歌詞以銅鑼灣書店二手書頁香舊友重聚為題：點樣用紙味寫歲月友誼",
     "銅鑼灣書店二手書頁香舊友重聚寫廣東歌。教你用紙味描繪歲月同友誼。",
     "填詞技巧"),
    (f"cantonese-lyrics-temple-street-night-market-fortune-teller-music-card-game-uncle-guide-{DATE_TAG}",
     "粵語歌詞以廟街夜市算命檔音樂牌局阿叔為題：點樣用霓虹燈寫草根人生",
     "廟街夜市算命檔音樂牌局阿叔寫草根人生。教你用霓虹燈描繪廟街嘅江湖味。",
     "填詞技巧"),
    (f"cantonese-lyrics-sai-kung-seafood-restaurant-weekend-family-dinner-fisherman-guide-{DATE_TAG}",
     "粵語歌詞以西貢海鮮酒家週末家庭晚飯漁民為題：點樣用海味寫家庭溫飽",
     "西貢海鮮酒家週末家庭晚飯漁民寫廣東歌。教你用海味描繪家庭溫飽時光。",
     "填詞技巧"),
    (f"beginner-songwriting-cantopop-add9-chord-dreamy-color-modern-pop-guide-{DATE_TAG}",
     "廣東歌寫歌入門Add9和弦夢幻色彩現代流行：點樣用加九音營造空靈感",
     "Add9和弦夢幻色彩營造廣東歌空靈感。教你用加九音為現代流行曲加夢幻味道。",
     "寫歌入門"),
    (f"beginner-songwriting-cantopop-major-7-chord-jazz-pop-sophisticated-ballad-guide-{DATE_TAG}",
     "廣東歌寫歌入門Major 7和弦爵士流行優雅慢歌：點樣用大七音寫成熟情歌",
     "Major 7和弦爵士流行寫優雅慢歌。教你用大七音為廣東情歌加成熟味道。",
     "寫歌入門"),
    (f"composition-melody-cantonese-tone-scale-matching-avoid-awkward-melody-guide-{DATE_TAG}",
     "廣東歌作曲粵語聲調音階匹配避免倒字：點樣令旋律同聲調自然吻合",
     "粵語聲調音階匹配避免倒字。教你令廣東歌旋律同聲調自然吻合唔拗口。",
     "作曲編曲"),
    (f"composition-pre-chorus-build-up-tension-release-hook-setup-cantopop-guide-{DATE_TAG}",
     "廣東歌作曲Pre-Chorus鋪墊張力釋放Hook設計：點樣為副歌蓄勢待發",
     "Pre-Chorus鋪墊張力釋放Hook設計。教你為廣東歌副歌蓄勢待發增加期待感。",
     "作曲編曲"),
    (f"composition-chorus-repetition-technique-memorable-hook-cantopop-guide-{DATE_TAG}",
     "廣東歌作曲副歌重複技巧易記Hook打造：點樣用重複令聽眾一聽難忘",
     "副歌重複技巧打造易記Hook。教你用重複令廣東歌聽眾一聽難忘。",
     "作曲編曲"),
    (f"arrangement-harmonica-blues-harp-emotional-solo-cantopop-folk-guide-{DATE_TAG}",
     "廣東歌編曲口琴Blues Harp情感獨奏民謠感：點樣用藍調口琴吹出人情味",
     "口琴Blues Harp情感獨奏民謠感。教你用藍調口琴為廣東歌吹出人情味。",
     "作曲編曲"),
    (f"arrangement-ukulele-island-vibe-relaxed-happy-cantopop-summer-guide-{DATE_TAG}",
     "廣東歌編曲Ukulele海島風輕鬆開心夏日感：點樣用夏威夷小結他寫陽光",
     "Ukulele海島風輕鬆開心夏日感。教你用夏威夷小結他為廣東歌寫陽光氣息。",
     "作曲編曲"),
    (f"arrangement-vibraphone-jazz-ballad-elegant-midnight-cantopop-guide-{DATE_TAG}",
     "廣東歌編曲Vibraphone爵士慢歌優雅午夜氛圍：點樣用顫音琴營造酒吧感",
     "Vibraphone爵士慢歌優雅午夜氛圍。教你用顫音琴為廣東歌營造酒吧優雅感。",
     "作曲編曲"),
    (f"arrangement-handpan-hang-drum-meditation-spiritual-cantopop-ambient-guide-{DATE_TAG}",
     "廣東歌編曲Handpan手碟冥想靈性Ambient氛圍：點樣用手碟打開心靈空間",
     "Handpan手碟冥想靈性Ambient氛圍。教你用手碟為廣東歌打開心靈空間。",
     "作曲編曲"),
    (f"arrangement-erhu-cantonese-opera-traditional-melancholy-fusion-guide-{DATE_TAG}",
     "廣東歌編曲二胡粵劇傳統憂鬱融合：點樣用國樂器連繫廣東文化根源",
     "二胡粵劇傳統憂鬱融合廣東文化根。教你用國樂器為廣東歌連繫文化根源。",
     "作曲編曲"),
    (f"recording-vocal-pop-filter-distance-technique-home-studio-guide-{DATE_TAG}",
     "廣東歌錄音人聲防噴罩距離技巧家庭錄音室：點樣喺屋企錄出專業人聲",
     "防噴罩距離技巧家庭錄音室專業人聲。教你喺屋企為廣東歌錄出專業人聲。",
     "錄音製作"),
    (f"recording-acoustic-guitar-mic-placement-finger-nail-attack-guide-{DATE_TAG}",
     "廣東歌錄音木結他咪高峰擺位指甲觸弦聲：點樣捕捉結他真實質感",
     "木結他咪高峰擺位捕捉指甲觸弦聲。教你為廣東歌錄出結他真實質感。",
     "錄音製作"),
    (f"recording-piano-lid-position-room-reflection-control-guide-{DATE_TAG}",
     "廣東歌錄音鋼琴Lid角度房間反射控制：點樣錄出乾淨鋼琴聲",
     "鋼琴Lid角度房間反射控制。教你為廣東歌錄出乾淨鋼琴聲。",
     "錄音製作"),
    (f"recording-bass-drums-overhead-mic-stereo-width-guide-{DATE_TAG}",
     "廣東歌錄音鼓組Overhead咪高峰Stereo闊度：點樣用Overhead製造空間感",
     "鼓組Overhead咪高峰Stereo闊度製造空間感。教你用Overhead為廣東歌製造鼓組空間。",
     "錄音製作"),
    (f"mixing-vocal-automation-volume-ride-emotional-dynamics-guide-{DATE_TAG}",
     "廣東歌混音人聲Automation音量推高推低情感動態：點樣用人聲Automation帶聽眾情緒",
     "人聲Automation推高推低帶聽眾情緒。教你用手動Automation為廣東歌人聲加戲劇感。",
     "混音製作"),
    (f"mixing-eq-cut-vs-boost-frequency-carving-clean-mix-guide-{DATE_TAG}",
     "廣東歌混音EQ切削vs推昇頻率雕刻乾淨混音：點樣用EQ為每個樂器搵佢嘅位置",
     "EQ切削vs推昇頻率雕刻乾淨混音。教你用EQ為廣東歌每個樂器搵清楚位置。",
     "混音製作"),
    (f"mixing-compression-attack-release-preserve-transient-punch-guide-{DATE_TAG}",
     "廣東歌混音Compressor Attack Release保留Transient Punch：點樣壓縮鼓聲唔會壓死力度",
     "Compressor Attack Release保留Transient Punch。教你壓縮鼓聲唔會壓死廣東歌力度。",
     "混音製作"),
    (f"mixing-reverb-short-long-sense-of-space-depth-guide-{DATE_TAG}",
     "廣東歌混音Reverb短長空間深度層次：點樣用短Reverb定位長Reverb推遠",
     "Reverb短長空間深度層次。教你用短Reverb定位長Reverb推廣東歌深度。",
     "混音製作"),
    (f"mastering-cantopop-lufs-target-streaming-platform-loudness-guide-{DATE_TAG}",
     "廣東歌母帶LUFS目標串流平台響度標準：點樣為Spotify Apple Music調校響度",
     "LUFS目標串流平台響度標準。教你為Spotify Apple Music調校廣東歌響度。",
     "音樂制作"),
    (f"distribution-cantopop-instagram-reels-15-second-hook-video-promotion-guide-{DATE_TAG}",
     "廣東歌發行Instagram Reels十五秒Hook短片推廣：點樣用15秒搶佔聽眾注意力",
     "Instagram Reels十五秒Hook短片推廣。教你用15秒為廣東歌搶佔聽眾注意力。",
     "發行推廣"),
    (f"distribution-cantopop-telegram-channel-fan-community-direct-connection-guide-{DATE_TAG}",
     "廣東歌發行Telegram Channel樂迷群組直接聯繫：點樣用Telegram建立香港樂迷基地",
     "Telegram Channel建立香港樂迷基地。教你用Telegram為廣東歌建立直接聯繫樂迷。",
     "發行推廣"),
    (f"indie-cantopop-mirror-songwriting-competition-opportunity-exposure-guide-{DATE_TAG}",
     "獨立廣東歌MIRROR寫歌比賽機會曝光策略：點樣透過樂壇盛事提升自己",
     "MIRROR寫歌比賽機會曝光策略。教你透過樂壇盛事提升獨立廣東歌知名度。",
     "獨立音樂"),
    (f"indie-cantopop-vinyl-limited-edition-physical-collectible-fan-value-guide-{DATE_TAG}",
     "獨立廣東歌Vinyl限量版實體收藏樂迷價值：點樣用黑膠為樂迷製造珍藏",
     "Vinyl限量版實體收藏樂迷珍藏。教你用黑膠為獨立廣東歌樂迷製造珍藏價值。",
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
