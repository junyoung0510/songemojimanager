"""송이모지로 관리진 혜택 모음집 - Streamlit 앱
실행: streamlit run app.py
※ app.py / song-emoji.gif / requirements.txt 를 같은 폴더(GitHub 저장소)에 함께 올려주세요.
"""
import base64
from pathlib import Path

# ▼▼▼ 여기만 수정하세요 ▼▼▼
TITLE = "송이모지로"
SUBTITLE = "관리진 혜택 모음집"
BG_FILE = "song-emoji.gif"  # 맨 위 배너 이미지

# 서버 정보: url = 실제 초대 링크 / details = '상세보기'를 눌렀을 때 나오는 내용
SERVERS = [
    {"name": "관리진 혜택 서버 1", "url": "https://discord.gg/초대코드1", "desc": "첫 번째 혜택 서버", "emoji": "🍓", "color": "#FFD6E0",
     "details": ["서버 소개를 여기에 적어주세요", "제공되는 혜택을 적어주세요", "입장 조건을 적어주세요"]},
    {"name": "관리진 혜택 서버 2", "url": "https://discord.gg/초대코드2", "desc": "두 번째 혜택 서버", "emoji": "🍋", "color": "#FFF1B8",
     "details": ["서버 소개를 여기에 적어주세요", "제공되는 혜택을 적어주세요", "입장 조건을 적어주세요"]},
    {"name": "관리진 혜택 서버 3", "url": "https://discord.gg/초대코드3", "desc": "세 번째 혜택 서버", "emoji": "🫧", "color": "#CDEFF9",
     "details": ["서버 소개를 여기에 적어주세요", "제공되는 혜택을 적어주세요", "입장 조건을 적어주세요"]},
    {"name": "관리진 혜택 서버 4", "url": "https://discord.gg/초대코드4", "desc": "네 번째 혜택 서버", "emoji": "🍇", "color": "#E3D9FF",
     "details": ["서버 소개를 여기에 적어주세요", "제공되는 혜택을 적어주세요", "입장 조건을 적어주세요"]},
]

BENEFITS = [
    ("🎀", "전용 역할", "관리진만 받을 수 있는 특별 역할을 드려요."),
    ("💌", "전용 채널", "관리진끼리 소통하는 비밀 채널을 이용해요."),
    ("🎁", "이벤트 우선 안내", "새 소식과 이벤트를 가장 먼저 만나요."),
]

STEPS = [
    ("서버 고르기", "아래에서 가고 싶은 서버를 골라요."),
    ("입장하기", "버튼을 누르면 서버 초대 화면이 열려요."),
    ("규칙 확인", "서버 규칙 채널을 읽고 동의해요."),
    ("혜택 받기", "관리진 역할로 혜택을 바로 이용해요."),
]

FAQ = [
    ("서버는 모두 들어가야 하나요?", "아니요, 원하는 서버만 골라서 입장하면 돼요."),
    ("초대 링크가 만료됐어요.", "관리진에게 새 링크를 요청해주세요."),
    ("혜택은 언제부터 받을 수 있나요?", "서버 입장 후 역할이 확인되면 바로 이용할 수 있어요."),
]
# ▲▲▲ 여기까지 ▲▲▲

FONT_IMPORT = "@import url('https://fonts.googleapis.com/css2?family=Jua&display=swap');"

CSS = """
.stApp, body {background:#FFFFFF;}
#MainMenu, footer, header, [data-testid="stHeader"] {display:none !important;}
.block-container {max-width:100% !important; padding:0 !important;}
.hub {font-family:'Jua','Apple SD Gothic Neo','Malgun Gothic',sans-serif; color:#5B3A4A; font-size:16px; text-align:center;}
.hub a {text-decoration:none !important;}
.hub ul, .hub ol {margin:0; padding:0; list-style:none;}
.sr {position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0 0 0 0);}
.in {max-width:1000px; margin:0 auto; padding:0 20px;}
.nav {display:flex; flex-wrap:wrap; align-items:center; justify-content:space-between; gap:8px 20px; max-width:1000px; margin:0 auto; padding:14px 20px;}
.brand {font-size:24px; color:#E0457F;}
.links a {margin-left:18px; color:#5B3A4A !important; font-size:17px;}
.links a:hover {color:#E0457F !important;}
.banner {height:min(56.25vw,700px); background-color:#F4A9C6; background-image:var(--bg); background-size:cover; background-position:center;}
.intro {padding:44px 0 34px;}
.intro .big {font-size:clamp(28px,6vw,44px); color:#E0457F;}
.intro p {margin:10px 0 22px; color:#8D6677; font-size:18px;}
.btn {display:inline-block; padding:12px 32px; background:#FF6FA5; color:#FFFFFF !important; border:3px solid #B0125A; border-radius:999px; font-size:20px; box-shadow:4px 4px 0 #B0125A; transition:transform .15s, box-shadow .15s;}
.btn:hover {transform:translate(-2px,-2px); box-shadow:6px 6px 0 #B0125A;}
.btn:focus-visible, .go:focus-visible, summary:focus-visible, .links a:focus-visible {outline:3px dashed #E0457F; outline-offset:3px;}
.sec {padding:46px 0;}
.alt {background:#FFF4F8;}
.ttl {font-size:clamp(26px,5vw,34px); color:#5B3A4A; margin-bottom:6px;}
.lead {color:#8D6677; margin-bottom:28px;}
.grid {display:grid; grid-template-columns:repeat(auto-fit,minmax(230px,1fr)); gap:22px; align-items:start;}
.card {background:var(--c); border:3px solid #B0125A; border-radius:26px; padding:22px 16px 18px; box-shadow:6px 6px 0 #B0125A;}
.card .em {font-size:46px; display:block;}
.card .nm {font-size:22px; margin:6px 0 2px; display:block;}
.card .ds {font-size:15px; opacity:.75; display:block;}
.go {display:inline-block; margin:14px 0 10px; padding:8px 26px; background:#FFFFFF; border:3px solid #B0125A; border-radius:999px; font-size:18px; color:#B0125A !important;}
.go:hover {background:#B0125A; color:#FFFFFF !important;}
details {text-align:left;}
summary {cursor:pointer; list-style:none; text-align:center; font-size:16px; color:#5B3A4A; padding:6px;}
summary::-webkit-details-marker {display:none;}
summary .ar {display:inline-block; margin-left:6px; transition:transform .2s;}
details[open] > summary .ar {transform:rotate(180deg);}
.card ul {margin-top:8px; background:rgba(255,255,255,.7); border-radius:16px; padding:12px 14px; font-size:15px;}
.card li {padding:4px 0 4px 20px; position:relative;}
.card li::before {content:"♡"; position:absolute; left:0; color:#E0457F;}
.ben {background:#FFFFFF; border:3px solid #FFC2D9; border-radius:24px; padding:22px 16px;}
.ben .em {font-size:40px; display:block;}
.ben b {display:block; font-weight:400; font-size:20px; margin:6px 0 4px; color:#E0457F;}
.ben span.d {color:#8D6677; font-size:15px;}
.steps {counter-reset:s; display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:18px;}
.steps li {counter-increment:s; background:#FFF4F8; border-radius:22px; padding:20px 14px;}
.steps li::before {content:counter(s); display:flex; align-items:center; justify-content:center; width:38px; height:38px; margin:0 auto 10px; border-radius:50%; background:#FF6FA5; color:#FFFFFF; font-size:20px;}
.steps b {display:block; font-weight:400; font-size:19px;}
.steps span {font-size:15px; color:#8D6677;}
.faq {max-width:700px; margin:0 auto;}
.faq details {background:#FFFFFF; border:3px solid #FFC2D9; border-radius:20px; margin-bottom:12px; padding:4px 18px;}
.faq summary {text-align:left; font-size:18px; padding:12px 0;}
.faq p {margin:0 0 14px; color:#8D6677; font-size:16px;}
.foot {padding:30px 20px 36px; font-size:15px; color:#B494A3; border-top:3px dotted #FFC2D9;}
@media (prefers-reduced-motion: reduce) {.btn, summary .ar {transition:none;}}
"""


def bg_css(path: Path) -> str:
    """배너 이미지를 base64 로 변환해서 CSS 변수로 만듭니다."""
    if not path.exists():
        return ":root{--bg:none;}"
    data = base64.b64encode(path.read_bytes()).decode()
    return f":root{{--bg:url('data:image/gif;base64,{data}');}}"


def build_body() -> str:
    nav = (f'<nav class="nav"><span class="brand">🌸 {TITLE}</span><span class="links">'
           '<a href="#servers">서버</a><a href="#benefits">혜택</a><a href="#howto">이용방법</a><a href="#faq">FAQ</a></span></nav>')
    banner = f'<div class="banner" role="img" aria-label="{TITLE} 배너"></div>'
    intro = (f'<div class="in intro"><div class="big">{SUBTITLE}</div>'
             '<p>관리진을 위한 특별한 혜택 서버를 한 곳에 모았어요 ✨</p>'
             '<a class="btn" href="#servers">서버 보러가기</a></div>')
    cards = "".join(
        f'<div class="card" style="--c:{s["color"]}"><span class="em">{s["emoji"]}</span>'
        f'<span class="nm">{s["name"]}</span><span class="ds">{s["desc"]}</span>'
        f'<a class="go" href="{s["url"]}" target="_blank" rel="noopener noreferrer">입장하기</a>'
        f'<details><summary>상세보기<span class="ar">▾</span></summary>'
        f'<ul>{"".join(f"<li>{d}</li>" for d in s["details"])}</ul></details></div>'
        for s in SERVERS
    )
    servers = ('<section class="sec" id="servers"><div class="in"><div class="ttl" role="heading" aria-level="2">서버 입장하기 🚪</div>'
               f'<p class="lead">입장하기를 누르면 새 창에서 서버가 열려요</p><div class="grid">{cards}</div></div></section>')
    ben = "".join(f'<div class="ben"><span class="em">{e}</span><b>{t}</b><span class="d">{d}</span></div>' for e, t, d in BENEFITS)
    benefits = ('<section class="sec alt" id="benefits"><div class="in"><div class="ttl" role="heading" aria-level="2">관리진 혜택 🎁</div>'
                f'<p class="lead">관리진이라면 모두 받을 수 있어요</p><div class="grid">{ben}</div></div></section>')
    st_ = "".join(f"<li><b>{t}</b><span>{d}</span></li>" for t, d in STEPS)
    howto = ('<section class="sec" id="howto"><div class="in"><div class="ttl" role="heading" aria-level="2">이용 방법 📖</div>'
             f'<p class="lead">4단계면 끝!</p><ol class="steps">{st_}</ol></div></section>')
    fq = "".join(f'<details><summary>{q}<span class="ar">▾</span></summary><p>{a}</p></details>' for q, a in FAQ)
    faq = ('<section class="sec alt" id="faq"><div class="in"><div class="ttl" role="heading" aria-level="2">자주 묻는 질문 💬</div>'
           f'<p class="lead">궁금한 점을 눌러 확인해보세요</p><div class="faq">{fq}</div></div></section>')
    foot = f'<div class="foot">© {TITLE} 🌷 {SUBTITLE}</div>'
    return f'<div class="hub"><h1 class="sr">{TITLE} {SUBTITLE}</h1>{nav}{banner}{intro}{servers}{benefits}{howto}{faq}{foot}</div>'


def main():
    import streamlit as st

    st.set_page_config(page_title=f"{TITLE} {SUBTITLE}", page_icon="🌸", layout="wide")

    @st.cache_data
    def load_bg():
        return bg_css(Path(__file__).parent / BG_FILE)

    st.markdown(f"<style>{FONT_IMPORT}{load_bg()}{CSS}</style>", unsafe_allow_html=True)
    st.markdown(build_body(), unsafe_allow_html=True)


if __name__ == "__main__":
    main()
