"""Monsoon Brawl 3D, played inside a Streamlit app.

Run it on your computer:
    pip install streamlit
    streamlit run streamlit_app.py

Or deploy it free on Streamlit Community Cloud (see README.md).
"""
import json
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Monsoon Brawl 3D",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

GAME_FILE = Path(__file__).with_name("game.html")

FIGHTERS = [
    {"name": "Veda", "from": "Mumbai", "style": "Kalaripayattu", "role": "All-rounder", "color": "#ffb238",
     "stats": (3, 3, 4), "special": "Monsoon Wave", "special_desc": "Throws a spinning orb of water", "super": "Monsoon Fury"},
    {"name": "Kaal", "from": "Varanasi", "style": "Mallakhamb power", "role": "Power", "color": "#2fd6c3",
     "stats": (5, 2, 3), "special": "Thunder Uppercut", "special_desc": "A rising uppercut that beats jump-ins", "super": "Storm of Kaal"},
    {"name": "Zara", "from": "Bengaluru", "style": "Street kickboxing", "role": "Speed", "color": "#b48cff",
     "stats": (2, 5, 3), "special": "Lightning Dash", "special_desc": "Rushes across the floor with an elbow", "super": "Neon Rush"},
    {"name": "Dara", "from": "Punjab", "style": "Pehlwani wrestling", "role": "Grappler", "color": "#ff6b6b",
     "stats": (5, 1, 2), "special": "Pehlwan Slam", "special_desc": "Grabs from close range and slams. Cannot be blocked", "super": "Mountain Breaker"},
    {"name": "Iron Raja", "from": "The Desert Fort", "style": "Royal armour", "role": "Boss (unlocks after Arcade)", "color": "#f4c542",
     "stats": (5, 3, 4), "special": "Desert Quake", "special_desc": "Stomps a shockwave along the ground. Block it low", "super": "Iron Decree"},
]

STAGES = [
    ("Mumbai Rooftop", "Night, monsoon rain", "Fairy lights, heavy rain and thunder over the city."),
    ("Goa Beach", "Sunset", "Palm trees, a fishing boat and a beach shack."),
    ("Old Train Station", "Dusk", "Iron pillars, a station clock and dust in the lamplight."),
    ("Desert Fort", "Twilight", "Torches flicker on the sandstone walls. Iron Raja's home."),
]

CSS = """
<style>
.block-container { padding-top: 1.2rem; padding-bottom: 2rem; max-width: 1280px; }
.mb-hero { border-radius: 14px; padding: 18px 22px; margin-bottom: 12px;
  background: linear-gradient(120deg, #0b0f26 0%, #1c1446 55%, #3a1630 100%); color: #f6eedf;
  border: 1px solid rgba(255,255,255,.08); }
.mb-hero h1 { margin: 0; font-size: 2.1rem; line-height: 1.05; letter-spacing: .04em; color: #f6eedf; padding: 0; }
.mb-hero h1 em { font-style: normal; color: #ffb238; }
.mb-hero p { margin: .35rem 0 0; color: #c9c4e6; font-size: .98rem; }
.mb-chips { margin-top: .6rem; display: flex; flex-wrap: wrap; gap: 6px; }
.mb-chips span { font-size: .78rem; padding: 3px 10px; border-radius: 99px; background: rgba(255,255,255,.08);
  color: #f6eedf; border: 1px solid rgba(255,255,255,.12); }
.mb-tip { font-size: .88rem; opacity: .8; margin-top: .3rem; }
.mb-card { border-radius: 12px; padding: 12px 14px 4px; border: 1px solid rgba(128,128,128,.25); margin-bottom: 8px; }
.mb-card h4 { margin: 0 0 2px; padding: 0; }
.mb-card .sub { font-size: .85rem; opacity: .75; margin-bottom: 6px; }
.mb-card .sp { font-size: .9rem; margin: 6px 0 8px; }
iframe { border-radius: 12px; }
</style>
"""


# Runs inside the game's frame. It lets the game fill the phone screen, which the small embedded box cannot do.
FULLSCREEN_JS = r"""
(function () {
  var fe = null;
  try { fe = window.frameElement; } catch (e) {}
  if (!fe) return;
  var pd = fe.ownerDocument, pw = pd.defaultView, mode = '', saved = null, btn = null;
  var C = window.MB_CONFIG || {};
  function fsEl() { return pd.fullscreenElement || pd.webkitFullscreenElement || null; }
  function isFull() { return mode === 'overlay' || fsEl() === fe; }
  function refresh() {
    if (!btn) return;
    btn.textContent = isFull() ? '✕' : '⛶';
    btn.setAttribute('aria-label', isFull() ? 'Exit full screen' : 'Full screen');
  }
  function nudge() { setTimeout(function () { window.dispatchEvent(new Event('resize')); refresh(); }, 120); }
  function overlayOn() {
    if (mode === 'overlay') return;
    mode = 'overlay'; saved = fe.getAttribute('style');
    fe.style.cssText = 'position:fixed!important;top:0!important;left:0!important;width:100vw!important;height:100vh!important;' +
      'height:100dvh!important;max-width:none!important;max-height:none!important;z-index:2147483000!important;' +
      'border:0!important;border-radius:0!important;background:#000!important';
    nudge();
  }
  function overlayOff() {
    if (mode !== 'overlay') return;
    mode = '';
    if (saved === null) fe.removeAttribute('style'); else fe.setAttribute('style', saved);
    nudge();
  }
  function enter() {
    var req = fe.requestFullscreen || fe.webkitRequestFullscreen, pr = null;
    if (req) { try { pr = req.call(fe); } catch (e) { pr = null; } }
    var landscape = function () {
      try { var o = pw.screen.orientation; if (o && o.lock) o.lock('landscape').catch(function () {}); } catch (e) {}
    };
    if (pr && pr.then) pr.then(landscape, overlayOn);
    setTimeout(function () { if (!isFull()) overlayOn(); else landscape(); refresh(); }, 400);
  }
  function leave() {
    var ex = pd.exitFullscreen || pd.webkitExitFullscreen;
    if (fsEl() && ex) { try { ex.call(pd); } catch (e) {} }
    overlayOff();
    try { pw.screen.orientation.unlock(); } catch (e) {}
    nudge();
  }
  function toggle() { if (isFull()) leave(); else enter(); }
  window.MB_FULL = toggle;
  pd.addEventListener('fullscreenchange', function () { nudge(); });
  pd.addEventListener('webkitfullscreenchange', function () { nudge(); });
  function build() {
    btn = document.createElement('button');
    btn.type = 'button';
    btn.style.cssText = 'position:fixed;left:50%;bottom:calc(8px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);' +
      'z-index:99999;width:40px;height:40px;border-radius:50%;border:1px solid rgba(255,255,255,.4);' +
      'background:rgba(10,12,30,.6);color:#fff;font:700 18px/1 system-ui,sans-serif;padding:0;opacity:.75;cursor:pointer;touch-action:manipulation';
    btn.addEventListener('click', function (e) { e.stopPropagation(); toggle(); });
    document.body.appendChild(btn);
    refresh();
  }
  if (document.body) build(); else document.addEventListener('DOMContentLoaded', build);
  // on a phone, the first tap makes the game fill the screen (a tap is needed: browsers refuse full screen without one)
  if (matchMedia('(pointer: coarse)').matches && C.autofill !== false) {
    var once = function () {
      document.removeEventListener('touchend', once, true);
      document.removeEventListener('click', once, true);
      if (!isFull()) enter();
    };
    document.addEventListener('touchend', once, true);
    document.addEventListener('click', once, true);
  }
})();
"""

@st.cache_data(show_spinner=False)
def load_game(mtime: float) -> str:
    return GAME_FILE.read_text(encoding="utf-8")


def game_html(config: dict) -> str:
    html = load_game(GAME_FILE.stat().st_mtime)
    # the game reads window.MB_CONFIG on start, so put it before any of the game's scripts
    inject = "<script>window.MB_CONFIG = " + json.dumps(config) + ";</script>\n<script>" + FULLSCREEN_JS + "</script>"
    return html.replace("<head>", "<head>\n" + inject, 1)


st.markdown(CSS, unsafe_allow_html=True)

if not GAME_FILE.exists():
    st.error("game.html is missing. Upload game.html to the same folder as app.py, then reload this page.")
    st.stop()

# ---------- sidebar: settings ----------
with st.sidebar:
    st.header("Game settings")
    st.caption("Changing a setting restarts the game.")
    difficulty = st.select_slider("CPU difficulty", options=["easy", "normal", "hard"], value="normal")
    graphics = st.radio(
        "Graphics",
        ["Auto", "Fast", "Sharp"],
        index=0,
        help="Fast: lower resolution, no shadows. Best for phones and older laptops. "
             "Sharp: full resolution with shadows. Auto picks Fast on touch screens.",
    )
    music = st.toggle("Music", value=True)
    sound = st.toggle("Sound effects", value=True)
    voice = st.toggle("Announcer voice", value=False, help="Can cause small pauses on some Android phones.")
    autofill = st.toggle("Full screen on phones", value=True,
                         help="The first tap on a phone makes the game fill the whole screen. Tap the round button at the bottom to come back.")
    st.divider()
    height = st.slider("Game height (pixels)", min_value=360, max_value=960, value=620, step=20)
    st.divider()
    st.download_button(
        "Download the game (one HTML file)",
        data=load_game(GAME_FILE.stat().st_mtime),
        file_name="monsoon-brawl.html",
        mime="text/html",
        use_container_width=True,
    )
    st.caption("Open the downloaded file in any browser to play offline.")

config = {"difficulty": difficulty, "music": music, "sound": sound, "voice": voice, "autofill": autofill}
if graphics == "Fast":
    config["quality"] = "low"
elif graphics == "Sharp":
    config["quality"] = "high"

# ---------- header ----------
st.markdown(
    """
<div class="mb-hero">
  <h1>MONSOON <em>BRAWL</em> 3D</h1>
  <p>Street fighting in the Indian monsoon. Five original fighters, four stages, combos, specials and supers.</p>
  <div class="mb-chips"><span>Arcade</span><span>Versus CPU</span><span>2 Players</span><span>Training</span>
  <span>Keyboard</span><span>Gamepad</span><span>Touch</span></div>
</div>
""",
    unsafe_allow_html=True,
)

# ---------- the game ----------
components.html(game_html(config), height=height, scrolling=False)
st.markdown(
    '<div class="mb-tip">Tap the game to start. On a phone it fills the screen: turn the phone sideways, and tap the round '
    "button at the bottom (✕) to come back. The ⛶ button does the same on a computer. "
    "Open the sidebar (top left arrow) for difficulty, graphics and sound.</div>",
    unsafe_allow_html=True,
)

st.write("")
tab_play, tab_moves, tab_fighters, tab_stages = st.tabs(["How to play", "Moves & combos", "Fighters", "Stages"])

with tab_play:
    st.markdown(
        """
| | Keyboard (1 player) | Keyboard (2 players) | Gamepad |
|---|---|---|---|
| Move | WASD or arrows | P1: WASD · P2: arrows | Stick or d-pad |
| Punch (P) | J or Z | P1: F · P2: J or Numpad 1 | X / □ |
| Kick (K) | K or X | P1: G · P2: K or Numpad 2 | A / ✕ |
| Block (B) | L or C | P1: H · P2: L or Numpad 3 | B / ○ or RB |
| Throw | P + K together | P + K together | Y / △ |
| Pause | Esc | Esc | Start |
"""
    )
    st.markdown(
        "**On a phone or tablet:** drag on the left half of the screen to move, and use the **P**, **K**, **B** and "
        "**P+K** buttons on the right. Hold the phone sideways for the biggest view.\n\n"
        "**Modes:** *Arcade* is three rivals and then the boss. *Versus CPU* lets you pick both fighters and the stage. "
        "*2 Players* works on one keyboard, two gamepads or one tablet. *Training* has a dummy and combo trials."
    )

with tab_moves:
    st.caption("Arrows assume you face right. → always means toward your opponent.")
    st.markdown(
        """
| Move | Input | Notes |
|---|---|---|
| Uppercut | ↓ + P | Launches them for a juggle |
| Sweep | ↓ + K | Low hit that knocks down. Block it by crouching (↓ + B) |
| Step kick | → + K | Lunges forward |
| Air attacks | P or K while jumping | Overhead: only a standing block stops it |
| Dash / back-dash | → → / ← ← | |
| Throw | P + K up close | Beats an opponent who keeps blocking |
| **Triple Strike** | P, P, K | Press the next button as each hit lands |
| **Whirlwind** | P, K, K | Ends in a spinning launcher |
| **Double Kick** | K, K | |
| Special | ↓ → P | Each fighter's own move |
| Special cancel | any hit, then ↓ → P | Hits flow straight into your special |
| Super | ↓ → ↓ → P | Needs a full SUPER bar |
"""
    )

with tab_fighters:
    cols = st.columns(len(FIGHTERS))
    for col, f in zip(cols, FIGHTERS):
        with col:
            st.markdown(
                f'<div class="mb-card" style="border-top: 4px solid {f["color"]}">'
                f'<h4>{f["name"]}</h4><div class="sub">{f["from"]} · {f["style"]}<br>{f["role"]}</div>'
                f'<div class="sp"><b>{f["special"]}</b> (↓ → P)<br>{f["special_desc"]}<br>'
                f'<b>Super:</b> {f["super"]}</div></div>',
                unsafe_allow_html=True,
            )
            for label, v in zip(("Power", "Speed", "Range"), f["stats"]):
                st.progress(v / 5, text=f"{label} {v}/5")

with tab_stages:
    cols = st.columns(len(STAGES))
    for col, (name, time, desc) in zip(cols, STAGES):
        with col:
            st.markdown(f'<div class="mb-card"><h4>{name}</h4><div class="sub">{time}</div><p>{desc}</p></div>',
                        unsafe_allow_html=True)

st.caption("All fighters, stages, music and code are original.")
