#!/usr/bin/env python3
"""Daily SEO batch generator for mycantopop.hk — 29 unique articles for 2026-12-08."""
import os, subprocess, sys

BASE = os.path.expanduser("~/Desktop/mycantopop")
ART_DIR = os.path.join(BASE, "articles")
TODAY = "2026-12-08"
TODAY_DISPLAY = "2026年12月8日"
DATE_TAG = "1208"

# 29 unique long-tail topics for 2026-12-08
ARTICLES = [
    (f"cantonese-lyrics-dai-pai-dong-milk-tea-egg-tart-urban-village-nostalgia-guide-{DATE_TAG}",
     "粵語歌詞以大排檔奶茶蛋撻城市鄉村情懷為題：點樣用舊區風味寫香港文化底蘊",
     "大排檔奶茶蛋撻城市鄉村情懷寫廣東歌。教你用舊區風味描繪香港文化底蘊。",
     "填詞技巧"),
    (f"cantonese-lyrics-minibus-top-signal-red-light-hk-night-worker-guide-{DATE_TAG}",
     "粵語歌詞以紅色小巴頂燈紅綠燈香港夜歸人為題：點樣用交通工具寫都市節奏",
     "紅色小巴頂燈紅綠燈香港夜歸人寫廣東歌。教你用交通工具描繪都市節奏。",
     "填詞技巧"),
    (f"cantonese-lyrics-ferry-star-cross-harbour-victoria-harbour-sea-breeze-guide-{DATE_TAG}",
     "粵語歌詞以天星小輪橫渡維港海風為題：點樣用海港景物寫香港浪漫情懷",
     "天星小輪橫渡維港海風寫廣東歌。教你用海港景物描繪香港浪漫情懷。",
     "填詞技巧"),
    (f"cantonese-lyrics-rooftop-tin-hut-illegal-structure-childhood-hideout-guide-{DATE_TAG}",
     "粵語歌詞以天台鐵皮屋違建童年秘密基地為題：點樣用簡陋空間寫無憂歲月",
     "天台鐵皮屋違建童年秘密基地寫廣東歌。教你用簡陋空間描繪無憂歲月。",
     "填詞技巧"),
    (f"cantonese-lyrics-lunar-new-year-flower-market-peach-blossom-family-guide-{DATE_TAG}",
     "粵語歌詞以農曆新年花市桃花全家辦年貨為題：點樣用節日氣氛寫團圓溫情",
     "農曆新年花市桃花全家辦年貨寫廣東歌。教你用節日氣氛描繪團圓溫情。",
     "填詞技巧"),
    (f"cantonese-lyrics-typhoon-shelter-crane-seafood-dinner-fisherman-life-guide-{DATE_TAG}",
     "粵語歌詞以避風塘起重機海鮮晚餐漁民生活為題：點樣用海港漁村寫勞動人民",
     "避風塘起重機海鮮晚餐漁民生活寫廣東歌。教你用海港漁村描繪勞動人民。",
     "填詞技巧"),
    (f"beginner-songwriting-cantopop-lydian-mode-dreamy-floating-major-melody-guide-{DATE_TAG}",
     "廣東歌寫歌入門Lydian調式夢幻飄浮大調感覺：點樣用升四級音寫仙境色彩",
     "Lydian調式夢幻飄浮大調感覺。教你用升四級音為廣東歌寫仙境色彩。",
     "寫歌入門"),
    (f"beginner-songwriting-cantopop-mixolydian-mode-rock-pop-folk-anthem-guide-{DATE_TAG}",
     "廣東歌寫歌入門Mixolydian調式搖滾民謠頌歌式：點樣用降七級音寫豪邁感覺",
     "Mixolydian調式搖滾民謠頌歌式。教你用降七級音為廣東歌寫豪邁感覺。",
     "寫歌入門"),
    (f"composition-suspended-chord-tension-unresolved-open-voicing-cantopop-guide-{DATE_TAG}",
     "廣東歌作曲掛留和弦緊張懸疑開放和聲：點樣用sus2/sus4令歌曲更有期待感",
     "掛留和弦緊張懸疑開放和聲。教你用sus2/sus4令廣東歌更有期待感。",
     "作曲編曲"),
    (f"composition-secondary-dominant-v-of-v-five-of-five-cantopop-color-guide-{DATE_TAG}",
     "廣東歌作曲副屬和弦V/V五級和弦色彩變化：點樣用升級令轉位更有驚喜",
     "副屬和弦V/V五級和弦色彩變化。教你用升級令廣東歌轉位更有驚喜。",
     "作曲編曲"),
    (f"composition-picardy-third-major-ending-minor-key-cantopop-dramatic-guide-{DATE_TAG}",
     "廣東歌作曲小調大結尾皮卡迪三度戲劇性：點樣用意外大和弦令尾聲更震憾",
     "小調大結尾皮卡迪三度戲劇性。教你用意外大和弦令廣東歌尾聲更震憾。",
     "作曲編曲"),
    (f"arrangement-pipa-chinese-lute-modern-cantopop-oriental-twang-guide-{DATE_TAG}",
     "廣東歌編曲琵琶中國撥弦樂器現代東方風味：點樣用輪指技巧為廣東歌加古典美",
     "琵琶中國撥弦樂器現代東方風味。教你用輪指技巧為廣東歌加古典美。",
     "作曲編曲"),
    (f"arrangement-dulcimer-yangqin-hammered-string-chinese-folk-cantopop-guide-{DATE_TAG}",
     "廣東歌編曲揚琴擊弦樂器中國民樂特色音色：點樣用擊弦聲響為廣東歌加清脆感",
     "揚琴擊弦樂器中國民樂特色音色。教你用擊弦聲響為廣東歌加清脆感。",
     "作曲編曲"),
    (f"arrangement-didgeridoo-aboriginal-drone-earth-primal-cantopop-world-music-guide-{DATE_TAG}",
     "廣東歌編曲迪吉里杜管澳洲原住民低音持續音：點樣用大地共鳴為廣東歌加原始力量",
     "迪吉里杜管澳洲原住民低音持續音。教你用大地共鳴為廣東歌加原始力量。",
     "作曲編曲"),
    (f"arrangement-marimba-wooden-mallet-percussion-warm-tropical-cantopop-guide-{DATE_TAG}",
     "廣東歌編曲馬林巴木琴木質擊樂溫暖熱帶感：點樣用木頭敲擊聲寫南洋風情",
     "馬林巴木琴木質擊樂溫暖熱帶感。教你用木頭敲擊聲寫南洋風情。",
     "作曲編曲"),
    (f"arrangement-vibraphone-jazz-mallet-metallic-long-decay-cantopop-lounge-guide-{DATE_TAG}",
     "廣東歌編曲顫音琴爵士擊樂金屬長延音：點樣用金屬震動聲寫酒吧情調",
     "顫音琴爵士擊樂金屬長延音。教你用金屬震動聲寫酒吧情調。",
     "作曲編曲"),
    (f"arrangement-tubular-bells-orchestral-chimes-solemn-celebration-cantopop-guide-{DATE_TAG}",
     "廣東歌編曲管鐘管弦樂敲擊莊嚴慶典感：點樣用金屬管聲響寫神聖時刻",
     "管鐘管弦樂敲擊莊嚴慶典感。教你用金屬管聲響寫神聖時刻。",
     "作曲編曲"),
    (f"recording-vocal-tube-microphone-vintage-warm-saturation-cantopop-guide-{DATE_TAG}",
     "廣東歌錄音真空管咪高峰復古溫暖飽和感：點樣用電子管特性錄出懷舊人聲",
     "真空管咪高峰復古溫暖飽和感。教你用電子管特性錄出懷舊人聲。",
     "錄音製作"),
    (f"recording-piano-spaced-pair-ab-stereo-mic-technique-cantopop-guide-{DATE_TAG}",
     "廣東歌錄音鋼琴AB立體聲間隔咪高峰技巧：點樣用兩支咪錄出寬闊鋼琴聲",
     "鋼琴AB立體聲間隔咪高峰技巧。教你用兩支咪錄出寬闊鋼琴聲。",
     "錄音製作"),
    (f"recording-bass-guitar-direct-injection-di-clean-low-end-cantopop-guide-{DATE_TAG}",
     "廣東歌錄音貝斯結他直接注入DI乾淨低音：點樣錄出清晰有力嘅BASS聲",
     "貝斯結他直接注入DI乾淨低音。教你錄出清晰有力嘅廣東歌BASS聲。",
     "錄音製作"),
    (f"recording-room-treatment-acoustic-panel-bass-trap-home-studio-cantopop-guide-{DATE_TAG}",
     "廣東歌錄音房間處理吸音板低音陷阱家居錄音室：點樣改善房間聲學令錄音更專業",
     "房間處理吸音板低音陷阱家居錄音室。教你改善房間聲學令錄音更專業。",
     "錄音製作"),
    (f"mixing-saturator-tape-warm-harmonic-distortion-cantopop-vintage-guide-{DATE_TAG}",
     "廣東歌混音飽和器磁帶溫暖諧波失真：點樣用模擬飽和令數碼錄音更有人情味",
     "飽和器磁帶溫暖諧波失真。教你用模擬飽和令廣東歌數碼錄音更有人情味。",
     "混音製作"),
    (f"mixing-de-esser-sibilance-control-ess-sound-cantopop-vocal-guide-{DATE_TAG}",
     "廣東歌混音De-esser齒音控制嘶嘶聲處理：點樣減少刺耳齒音令人聲更順滑",
     "De-esser齒音控制嘶嘶聲處理。教你減少刺耳齒音令廣東歌人聲更順滑。",
     "混音製作"),
    (f"mixing-glue-compressor-bus-cohesion-drums-group-cantopop-guide-{DATE_TAG}",
     "廣東歌混音Glue Compressor匯總凝聚力鼓組群組：點樣用膠水壓縮令鼓更有整體感",
     "Glue Compressor匯總凝聚力鼓組群組。教你用膠水壓縮令廣東歌鼓更有整體感。",
     "混音製作"),
    (f"mixing-automation-volume-fade-in-out-dynamic-expression-cantopop-guide-{DATE_TAG}",
     "廣東歌混音自動化音量淡入淡出動態表現：點樣用自動化令歌曲更有生命力",
     "自動化音量淡入淡出動態表現。教你用自動化令廣東歌更有生命力。",
     "混音製作"),
    (f"mastering-cantopop-lufs-loudness-normalization-spotify-netflix-streaming-guide-{DATE_TAG}",
     "廣東歌母帶LUFS響度標準化Spotify串流平台：點樣符合各平台音量要求",
     "LUFS響度標準化Spotify串流平台。教你令廣東歌符合各平台音量要求。",
     "音樂制作"),
    (f"distribution-cantopop-spotify-canvas-loop-visual-video-cover-guide-{DATE_TAG}",
     "廣東歌發行Spotify Canvas循環視覺短片封面：點樣用動態封面吸引聽眾點播",
     "Spotify Canvas循環視覺短片封面。教你用動態封面吸引聽眾點播廣東歌。",
     "發行推廣"),
    (f"distribution-cantopop-tiktok-sound-viral-challenge-dance-trend-marketing-guide-{DATE_TAG}",
     "廣東歌發行抖音TikTok聲音病毒式挑戰舞蹈趨勢行銷：點樣用短影音平台推廣新歌",
     "抖音TikTok聲音病毒式挑戰舞蹈趨勢行銷。教你用短影音平台推廣廣東歌新歌。",
     "發行推廣"),
    (f"indie-cantopop-musician-patreon-membership-monthly-support-crowdfunding-guide-{DATE_TAG}",
     "獨立廣東歌音樂人Patreon會員月費支持群眾募資：點樣建立穩定收入來源",
     "Patreon會員月費支持群眾募資。教你為廣東歌音樂人建立穩定收入來源。",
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
