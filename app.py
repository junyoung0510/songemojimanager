"""송이모지로 관리진 혜택 모음집 - Streamlit 앱
실행: streamlit run app.py
※ app.py 와 song-emoji.gif 를 같은 폴더(GitHub 저장소)에 함께 올려주세요.
"""
import base64
from pathlib import Path

# ▼▼▼ 여기만 수정하세요 (서버 이름 / 초대 링크 / 설명) ▼▼▼
SERVERS = [
    {"name": "관리진 혜택 서버 1", "url": "https://discord.gg/초대코드1", "desc": "첫 번째 혜택 서버", "emoji": "🍓", "color": "#FFD6E0"},
    {"name": "관리진 혜택 서버 2", "url": "https://discord.gg/초대코드2", "desc": "두 번째 혜택 서버", "emoji": "🍋", "color": "#FFF1B8"},
    {"name": "관리진 혜택 서버 3", "url": "https://discord.gg/초대코드3", "desc": "세 번째 혜택 서버", "emoji": "🫧", "color": "#CDEFF9"},
    {"name": "관리진 혜택 서버 4", "url": "https://discord.gg/초대코드4", "desc": "네 번째 혜택 서버", "emoji": "🍇", "color": "#E3D9FF"},
]
TITLE = "송이모지로"
SUBTITLE = "관리진 혜택 모음집"
BG_FILE = "song-emoji.gif"  # 배경 이미지 파일명
# ▲▲▲ 여기까지 ▲▲▲

FONT_IMPORT = "@import url('https://fonts.googleapis.com/css2?family=Jua&display=swap');"

CSS = """
.stApp, body {background-color:#F4A9C6; background-image:var(--bg); background-size:cover; background-position:center top; background-attachment:fixed; background-repeat:no-repeat;}
#MainMenu, footer, header {visibility:hidden;}
.block-container {max-width:880px !important; padding-top:0 !important;}
.hub {font-family:'Jua','Apple SD Gothic Neo','Malgun Gothic',sans-serif; color:#5B3A4A; text-align:center;}
.sr {position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0 0 0 0);}
.hero {min-height:78vh; display:flex; align-items:flex-end; justify-content:center; padding-bottom:10px;}
.sub {display:inline-block; padding:8px 24px; background:#FFFFFF; border:3px solid #B0125A; border-radius:999px; font-size:22px; color:#B0125A; box-shadow:4px 4px 0 #B0125A;}
.hint {display:inline-block; margin:22px 0 26px; padding:6px 18px; background:rgba(255,255,255,.85); border-radius:999px; font-size:17px;}
.grid {display:grid; grid-template-columns:repeat(auto-fit,minmax(250px,1fr)); gap:22px; padding:4px 6px 28px;}
.card {display:block; text-decoration:none !important; color:#5B3A4A !important; background:var(--c); border:3px solid #B0125A; border-radius:28px; padding:24px 18px 20px; box-shadow:6px 6px 0 #B0125A; transition:transform .15s, box-shadow .15s;}
.card:hover {transform:translate(-3px,-3px) rotate(-1deg); box-shadow:9px 9px 0 #B0125A;}
.card:active {transform:translate(4px,4px); box-shadow:2px 2px 0 #B0125A;}
.card:focus-visible {outline:4px dashed #FFFFFF; outline-offset:4px;}
.card .em {font-size:50px; display:block;}
.card .nm {font-size:24px; margin:8px 0 2px; display:block;}
.card .ds {font-size:16px; opacity:.75; display:block;}
.card .go {display:inline-block; margin-top:16px; padding:8px 24px; background:#FFFFFF; border:3px solid #B0125A; border-radius:999px; font-size:18px; color:#B0125A;}
.foot {display:inline-block; font-size:15px; color:#8A1448; background:rgba(255,255,255,.85); padding:4px 16px; border-radius:999px; margin-bottom:28px;}
@media (orientation:portrait) {
  .stApp, body {background-size:100% auto;}
  .hero {min-height:60vw;}
}
@media (prefers-reduced-motion: reduce) {.card{transition:none;}}
"""


def bg_css(path: Path) -> str:
    """배경 이미지를 base64 로 변환해서 CSS 변수로 만듭니다."""
    if not path.exists():
        return ":root{--bg:none;}"
    data = base64.b64encode(path.read_bytes()).decode()
    return f":root{{--bg:url('data:image/gif;base64,{data}');}}"


def build_body() -> str:
    cards = "".join(
        f'<a class="card" style="--c:{s["color"]}" href="{s["url"]}" target="_blank" rel="noopener noreferrer">'
        f'<span class="em">{s["emoji"]}</span><span class="nm">{s["name"]}</span>'
        f'<span class="ds">{s["desc"]}</span><span class="go">입장하기</span></a>'
        for s in SERVERS
    )
    return (
        '<div class="hub">'
        f'<h1 class="sr">{TITLE} {SUBTITLE}</h1>'
        f'<div class="hero"><div class="sub">{SUBTITLE}</div></div>'
        '<p class="hint">들어가고 싶은 서버를 콕! 눌러주세요 ✨</p>'
        f'<div class="grid">{cards}</div>'
        f'<div class="foot">© {TITLE} 🌷</div>'
        '</div>'
    )


def main():
    import streamlit as st

    st.set_page_config(page_title=f"{TITLE} {SUBTITLE}", page_icon="🌸", layout="centered")

    @st.cache_data
    def load_bg():
        return bg_css(Path(__file__).parent / BG_FILE)

    st.markdown(f"<style>{FONT_IMPORT}{load_bg()}{CSS}</style>", unsafe_allow_html=True)
    st.markdown(build_body(), unsafe_allow_html=True)


if __name__ == "__main__":
    main()
