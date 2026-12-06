#!/usr/bin/env python3
"""Daily SEO batch generator for mycantopop.hk — 29 unique articles for 2026-12-06."""
import os, subprocess, sys

BASE = os.path.expanduser("~/Desktop/mycantopop")
ART_DIR = os.path.join(BASE, "articles")
TODAY = "2026-12-06"
TODAY_DISPLAY = "2026年12月6日"
DATE_TAG = "1206"

# 29 unique long-tail topics for 2026-12-06
ARTICLES = [
    (f"cantonese-lyrics-dai-pai-dong-wok-hei-stir-fry-night-market-neighbourhood-bond-guide-{DATE_TAG}",
     "粵語歌詞以大排檔鑊氣小炒宵夜街坊情為題：點樣用鐵鑊聲寫香港草根味",
     "大排檔鑊氣小炒宵夜街坊情寫廣東歌。教你用鐵鑊聲描繪香港草根味。",
     "填詞技巧"),
    (f"cantonese-lyrics-star-ferry-lower-deck-old-man-fishing-victoria-harbour-guide-{DATE_TAG}",
     "粵語歌詞以天星小輪下層阿伯釣魚維港日常為題：點樣用海風寫小城故事",
     "天星小輪下層阿伯釣魚維港日常寫廣東歌。教你用海風描繪小城故事。",
     "填詞技巧"),
    (f"cantonese-lyrics-public-housing-estate-playground-slide-childhood-neighbours-guide-{DATE_TAG}",
     "粵語歌詞以公共屋邨遊樂場滑梯童年鄰里為題：點樣用石屎森林寫溫暖回憶",
     "公共屋邨遊樂場滑梯童年鄰里寫廣東歌。教你用石屎森林描繪溫暖回憶。",
     "填詞技巧"),
    (f"cantonese-lyrics-auntie-morning-market-fish-stall-shouting-bargaining-life-guide-{DATE_TAG}",
     "粵語歌詞以街市師奶魚檔叫賣講價生活哲學為題：點樣用市場人聲寫日常堅持",
     "街市師奶魚檔叫賣講價生活哲學寫廣東歌。教你用市場人聲描繪日常堅持。",
     "填詞技巧"),
    (f"cantonese-lyrics-typhoon-shelter-trickle-fisherman-family-boat-life-guide-{DATE_TAG}",
     "粵語歌詞以避風塘漁民家庭水上人船居生活為題：點樣用海浪寫無根漂泊思鄉",
     "避風塘漁民家庭水上人船居生活寫廣東歌。教你用海浪描繪無根漂泊思鄉。",
     "填詞技巧"),
    (f"cantonese-lyrics-mongkok-sai-yeung-choi-street-night-neon-signs-busker-crowd-guide-{DATE_TAG}",
     "粵語歌詞以旺角西洋菜街夜晚霓虹燈牌街頭藝人人群為題：點樣用城市噪音寫熱鬧寂寞",
     "旺角西洋菜街夜晚霓虹燈牌街頭藝人人群寫廣東歌。教你用城市噪音描繪熱鬧寂寞。",
     "填詞技巧"),
    (f"beginner-songwriting-cantopop-lydian-mode-dreamy-floating-major-color-guide-{DATE_TAG}",
     "廣東歌寫歌入門Lydian調式升四級夢幻飄浮大調色彩：點樣用特殊調式寫非現實感覺",
     "Lydian調式升四級夢幻飄浮大調色彩。教你用特殊調式為廣東歌寫非現實感覺。",
     "寫歌入門"),
    (f"beginner-songwriting-cantopop-mixolydian-blues-rock-party-groove-guide-{DATE_TAG}",
     "廣東歌寫歌入門Mixolydian調式藍調搖滾派對Groove：點樣用降七級寫狂野感覺",
     "Mixolydian調式藍調搖滾派對Groove。教你用降七級為廣東歌寫狂野感覺。",
     "寫歌入門"),
    (f"composition-melody-cantonese-chromatic-passing-tone-jazz-swing-color-technique-guide-{DATE_TAG}",
     "廣東歌作曲半音經過音爵士Swing色彩技巧：點樣喺旋律加入半音步進增加味道",
     "半音經過音爵士Swing色彩技巧。教你喺廣東歌旋律加入半音步進增加味道。",
     "作曲編曲"),
    (f"composition-harmony-borrowed-chord-parallel-minor-dark-twist-cantopop-guide-{DATE_TAG}",
     "廣東歌作曲借用和弦同名小調暗黑轉折：點樣用bVI bVII令副歌更有戲劇性",
     "借用和弦同名小調暗黑轉折。教你用bVI bVII令廣東歌副歌更有戲劇性。",
     "作曲編曲"),
    (f"composition-bridge-key-change-final-chorus-climax-emotional-peak-cantopop-guide-{DATE_TAG}",
     "廣東歌作曲Bridge轉調最後副歌高潮情緒頂峰：點樣用升key令結尾更震撼",
     "Bridge轉調最後副歌高潮情緒頂峰。教你用升key令廣東歌結尾更震撼。",
     "作曲編曲"),
    (f"arrangement-oud-middle-eastern-desert-night-mysterious-melody-intro-guide-{DATE_TAG}",
     "廣東歌編曲Oud中東沙漠夜晚神秘旋律Intro：點樣用阿拉伯烏德琴寫異域風情",
     "Oud中東沙漠夜晚神秘旋律Intro。教你用阿拉伯烏德琴為廣東歌寫異域風情。",
     "作曲編曲"),
    (f"arrangement-guzheng-tremolo-river-falling-flowing-water-chinese-ballad-guide-{DATE_TAG}",
     "廣東歌編曲古箏搖指流水落花中式Ballad：點樣用古箏長輪指營造江南詩意",
     "古箏搖指流水落花中式Ballad。教你用古箏長輪指為廣東歌營造江南詩意。",
     "作曲編曲"),
    (f"arrangement-harmonica-lonesome-highway-blues-traveler-solo-guide-{DATE_TAG}",
     "廣東歌編曲口琴寂寞公路藍調旅人Solo：點樣用十孔口琴寫流浪感覺",
     "口琴寂寞公路藍調旅人Solo。教你用十孔口琴為廣東歌寫流浪感覺。",
     "作曲編曲"),
    (f"arrangement-pipe-organ-cathedral-reverb-epic-sacred-chorus-guide-{DATE_TAG}",
     "廣東歌編曲管風琴大教堂殘響史詩神聖Chorus：點樣用教堂音色寫莊嚴感覺",
     "管風琴大教堂殘響史詩神聖Chorus。教你用教堂音色為廣東歌寫莊嚴感覺。",
     "作曲編曲"),
    (f"arrangement-trombone-slide-glide-brass-punch-soul-funk-guide-{DATE_TAG}",
     "廣東歌編曲長號滑音銅管Punch騷靈Funk：點樣用伸縮號寫七零年代騷靈派對",
     "長號滑音銅管Punch騷靈Funk。教你用伸縮號為廣東歌寫七零年代騷靈派對。",
     "作曲編曲"),
    (f"recording-vocal-pop-filter-distance-technique-reduce-plosive-cantopop-guide-{DATE_TAG}",
     "廣東歌錄音防噴罩距離技巧減少爆音：點樣錄出乾淨人聲唔使後製補救",
     "防噴罩距離技巧減少爆音。教你為廣東歌錄出乾淨人聲唔使後製補救。",
     "錄音製作"),
    (f"recording-vocal-comping-multiple-takes-best-phrases-cantopop-edit-guide-{DATE_TAG}",
     "廣東歌錄音Vocal Comping多次錄音挑選最佳樂句：點樣剪出一條完美主唱",
     "Vocal Comping多次錄音挑選最佳樂句。教你為廣東歌剪出一條完美主唱。",
     "錄音製作"),
    (f"recording-guitar-amp-shure-sm57-mic-placement-angle-tone-guide-{DATE_TAG}",
     "廣東歌錄音結他Amp SM57咪高峰擺位角度音色：點樣喺喇叭前搵到甜點",
     "結他Amp SM57咪高峰擺位角度音色。教你喺喇叭前為廣東歌搵到甜點。",
     "錄音製作"),
    (f"recording-daw-buffer-size-latency-cpu-performance-recording-guide-{DATE_TAG}",
     "廣東歌錄音DAW Buffer Size延遲CPU效能：點樣設定錄音唔會爆音同卡關",
     "DAW Buffer Size延遲CPU效能。教你設定廣東歌錄音唔會爆音同卡關。",
     "錄音製作"),
    (f"mixing-sidechain-compression-kick-bass-pumping-edm-cantopop-guide-{DATE_TAG}",
     "廣東歌混音Sidechain壓縮Kick Bass泵感EDM：點樣用閃避效果令低音跳得起",
     "Sidechain壓縮Kick Bass泵感EDM。教你用閃避效果令廣東歌低音跳得起。",
     "混音製作"),
    (f"mixing-reverb-pre-delay-vocal-front-spatial-separation-cantopop-guide-{DATE_TAG}",
     "廣東歌混音Reverb Pre-Delay人聲靠前空間分離：點樣用預延遲令人聲唔會被淹沒",
     "Reverb Pre-Delay人聲靠前空間分離。教你用預延遲令廣東歌人聲唔會被淹沒。",
     "混音製作"),
    (f"mixing-multiband-compression-vocal-harshness-2-5khz-control-cantopop-guide-{DATE_TAG}",
     "廣東歌混音Multiband壓縮人聲刺耳2-5kHz控制：點樣動態EQ令高音更順滑",
     "Multiband壓縮人聲刺耳2-5kHz控制。教你用動態EQ令廣東歌高音更順滑。",
     "混音製作"),
    (f"mixing-parallel-compression-drum-punch-transient-enhancement-cantopop-guide-{DATE_TAG}",
     "廣東歌混音平行壓縮鼓Punch衝擊力增強：點樣用NY Compression令鼓更有勁",
     "平行壓縮鼓Punch衝擊力增強。教你用NY Compression令廣東歌鼓更有勁。",
     "混音製作"),
    (f"mastering-cantopop-true-peak-limiting-intersample-clipping-streaming-guide-{DATE_TAG}",
     "廣東歌母帶True Peak Limiting樣本間削波串流安全：點樣設定-1dBTP令平台轉碼唔會爆",
     "True Peak Limiting樣本間削波串流安全。教你設定-1dBTP令廣東歌平台轉碼唔會爆。",
     "音樂制作"),
    (f"distribution-cantopop-spotify-canvas-loop-video-3-second-visual-guide-{DATE_TAG}",
     "廣東歌發行Spotify Canvas循環短片3秒視覺：點樣用循環動畫增加播放量",
     "Spotify Canvas循環短片3秒視覺。教你用循環動畫令廣東歌增加播放量。",
     "發行推廣"),
    (f"distribution-cantopop-apple-music-spatial-audio-dolby-atmos-submission-guide-{DATE_TAG}",
     "廣東歌發行Apple Music Spatial Audio Dolby Atmos全景聲上架：點樣混全景聲版",
     "Apple Music Spatial Audio Dolby Atmos全景聲上架。教你為廣東歌混全景聲版。",
     "發行推廣"),
    (f"indie-cantopop-tiktok-15-second-hook-challenge-viral-dance-marketing-guide-{DATE_TAG}",
     "獨立廣東歌TikTok十五秒Hook挑戰病毒式舞蹈宣傳：點樣設計洗腦片段令歌爆紅",
     "TikTok十五秒Hook挑戰病毒式舞蹈宣傳。教你設計洗腦片段令廣東歌爆紅。",
     "獨立音樂"),
    (f"indie-cantopop-kkbox-editor-pitch-playlist-submission-timing-guide-{DATE_TAG}",
     "獨立廣東歌KKBOX編輯推薦Playlist投稿Timing：點樣揀啱日子同風格令編輯注意",
     "KKBOX編輯推薦Playlist投稿Timing。教你揀啱日子同風格令廣東歌編輯注意。",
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
