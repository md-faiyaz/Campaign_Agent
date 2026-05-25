import streamlit as st
import asyncio
import uuid
import re
import os

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Campaign Analytics Studio",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS ────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cabinet+Grotesk:wght@400;500;700;800;900&family=Instrument+Serif:ital@0;1&family=JetBrains+Mono:wght@400;500&display=swap');
:root {
  --bg:#080b10; --surface:#0c1018; --card:#111820; --card2:#16202c;
  --border:rgba(255,255,255,0.07); --border2:rgba(255,255,255,0.13);
  --accent:#00e5ff; --ag:rgba(0,229,255,0.14);
  --a2:#a78bfa; --a3:#f59e0b; --a4:#34d399; --a5:#f87171;
  --text:#e2eaf5; --muted:#4a5568; --muted2:#718096; --r:12px; --rs:8px;
}
html,body,[data-testid="stAppViewContainer"]{
  background:var(--bg)!important;color:var(--text)!important;
  font-family:'Cabinet Grotesk',sans-serif!important;
}
[data-testid="stAppViewContainer"]{
  background-image:
    linear-gradient(rgba(0,229,255,.025) 1px,transparent 1px),
    linear-gradient(90deg,rgba(0,229,255,.025) 1px,transparent 1px)!important;
  background-size:56px 56px!important;
}
[data-testid="stSidebar"]{background:var(--surface)!important;border-right:1px solid var(--border)!important;}
[data-testid="stSidebar"] *{color:var(--text)!important;}
.main .block-container{max-width:1360px!important;padding:1.5rem 2.2rem 5rem!important;}
h1,h2,h3{font-family:'Cabinet Grotesk',sans-serif!important;color:var(--text)!important;}
.stTextInput input,.stTextArea textarea{background:var(--card)!important;border:1px solid var(--border2)!important;border-radius:var(--r)!important;color:var(--text)!important;font-family:'Cabinet Grotesk',sans-serif!important;font-size:15px!important;padding:12px 16px!important;}
.stTextArea textarea{font-family:'JetBrains Mono',monospace!important;font-size:13px!important;line-height:1.7!important;}
.stTextInput input:focus,.stTextArea textarea:focus{border-color:var(--accent)!important;box-shadow:0 0 0 3px var(--ag)!important;}
.stButton>button{background:linear-gradient(135deg,#00e5ff 0%,#0891b2 100%)!important;color:#030a0f!important;border:none!important;border-radius:var(--r)!important;font-family:'Cabinet Grotesk',sans-serif!important;font-weight:900!important;font-size:14px!important;padding:11px 28px!important;letter-spacing:.05em!important;box-shadow:0 0 28px rgba(0,229,255,.35)!important;transition:all .2s!important;}
.stButton>button:hover{transform:translateY(-2px)!important;box-shadow:0 0 44px rgba(0,229,255,.55)!important;}
.stButton>button:disabled{background:var(--border)!important;color:var(--muted)!important;box-shadow:none!important;transform:none!important;}
.stDownloadButton>button{background:transparent!important;color:var(--accent)!important;border:1px solid var(--border2)!important;border-radius:var(--r)!important;font-family:'Cabinet Grotesk',sans-serif!important;font-weight:600!important;font-size:13px!important;padding:8px 18px!important;}
.stDownloadButton>button:hover{background:var(--ag)!important;border-color:var(--accent)!important;}
.stProgress>div>div{background:linear-gradient(90deg,var(--accent),var(--a2))!important;}
.stSpinner>div{border-top-color:var(--accent)!important;}
.stAlert{background:var(--card)!important;border-radius:var(--r)!important;border:1px solid var(--border2)!important;}
hr{border-color:var(--border)!important;}
.streamlit-expanderHeader{background:var(--card)!important;border:1px solid var(--border2)!important;border-radius:var(--r)!important;color:var(--text)!important;font-family:'Cabinet Grotesk',sans-serif!important;font-weight:700!important;font-size:15px!important;}
.streamlit-expanderContent{background:var(--card2)!important;border:1px solid var(--border2)!important;border-top:none!important;border-radius:0 0 var(--r) var(--r)!important;}
.streamlit-expanderContent *{color:var(--text)!important;}
code,pre{background:#070a12!important;border:1px solid var(--border)!important;border-radius:6px!important;color:#6ee7b7!important;font-family:'JetBrains Mono',monospace!important;}
.brand{display:flex;align-items:center;gap:10px;padding:12px 0 28px;}
.brand-icon{width:34px;height:34px;border-radius:9px;background:linear-gradient(135deg,#00e5ff,#0891b2);display:flex;align-items:center;justify-content:center;font-size:16px;flex-shrink:0;}
.brand-name{font-family:'Cabinet Grotesk',sans-serif;font-size:1.1rem;font-weight:900;color:var(--text);}
.brand-name span{color:var(--accent);}
.hero{padding:2rem 0 2.5rem;}
.hero-eyebrow{display:inline-flex;align-items:center;gap:8px;background:rgba(0,229,255,.08);border:1px solid rgba(0,229,255,.2);border-radius:100px;padding:5px 14px;margin-bottom:1.3rem;font-family:'JetBrains Mono',monospace;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--accent);}
.hero-dot{width:7px;height:7px;border-radius:50%;background:var(--accent);box-shadow:0 0 8px var(--accent);animation:blink 2s infinite;}
@keyframes blink{0%,100%{opacity:1}50%{opacity:.3}}
.hero-title{font-family:'Cabinet Grotesk',sans-serif;font-size:clamp(2.6rem,5vw,4.2rem);font-weight:900;line-height:1.04;color:var(--text);margin:0;letter-spacing:-.025em;}
.hero-accent{background:linear-gradient(135deg,#00e5ff 0%,#a78bfa 55%,#f59e0b 100%);-webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;}
.hero-sub{font-size:.98rem;color:var(--muted2);margin-top:.9rem;max-width:600px;line-height:1.65;}
.stag{display:inline-flex;align-items:center;gap:6px;background:rgba(0,229,255,.07);color:var(--accent);font-family:'JetBrains Mono',monospace;font-size:10px;letter-spacing:.15em;text-transform:uppercase;padding:4px 12px;border-radius:20px;border:1px solid rgba(0,229,255,.18);margin-bottom:10px;}
.stag::before{content:'//';opacity:.45;font-size:9px;}
.step-card{background:var(--card);border:1px solid var(--border);border-radius:var(--rs);padding:12px 15px;margin-bottom:8px;display:flex;align-items:center;gap:11px;}
.step-card.active{border-color:var(--accent);background:rgba(0,229,255,.05);}
.step-card.done{border-color:var(--a4);background:rgba(52,211,153,.04);}
.step-dot{width:29px;height:29px;border-radius:50%;display:flex;align-items:center;justify-content:center;font-size:11px;font-weight:700;flex-shrink:0;font-family:'JetBrains Mono',monospace;}
.step-dot.pending{background:var(--border2);color:var(--muted);}
.step-dot.active{background:var(--accent);color:#030a0f;box-shadow:0 0 14px rgba(0,229,255,.45);}
.step-dot.done{background:var(--a4);color:#030a0f;}
.step-label{font-size:13px;font-weight:700;color:var(--text);}
.step-meta{font-size:11px;color:var(--muted2);margin-top:1px;}
.mcard{background:var(--card);border:1px solid var(--border2);border-radius:var(--r);padding:20px 22px;position:relative;overflow:hidden;transition:border-color .2s,transform .2s;}
.mcard:hover{border-color:var(--accent);transform:translateY(-2px);}
.mcard::before{content:'';position:absolute;top:0;left:0;right:0;height:2px;background:linear-gradient(90deg,transparent,var(--mc,#00e5ff),transparent);}
.mcard-label{font-size:11px;color:var(--muted2);text-transform:uppercase;letter-spacing:.1em;margin-bottom:8px;}
.mcard-value{font-size:1.9rem;font-weight:900;color:var(--text);line-height:1;}
.mcard-sub{font-size:12px;color:var(--muted2);margin-top:6px;}
.mcard-badge{display:inline-flex;align-items:center;gap:4px;background:rgba(52,211,153,.12);color:var(--a4);font-size:11px;font-weight:700;padding:2px 8px;border-radius:4px;margin-top:6px;font-family:'JetBrains Mono',monospace;}
.mcard-badge.amber{background:rgba(245,158,11,.12);color:var(--a3);}
.brief-box{background:var(--card);border:1px solid var(--border2);border-radius:var(--r);padding:28px 34px;max-height:680px;overflow-y:auto;line-height:1.75;}
.brief-box::-webkit-scrollbar{width:5px;}
.brief-box::-webkit-scrollbar-thumb{background:var(--border2);border-radius:3px;}
.div-label{display:flex;align-items:center;gap:12px;margin:28px 0 20px;color:var(--muted);font-size:11px;font-family:'JetBrains Mono',monospace;letter-spacing:.1em;text-transform:uppercase;}
.div-label::before,.div-label::after{content:'';flex:1;height:1px;background:var(--border);}
.chart-hdr{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.1em;color:var(--muted2);margin-bottom:6px;font-family:'JetBrains Mono',monospace;}
.seg-row{background:var(--card);border:1px solid var(--border2);border-radius:var(--r);padding:16px 20px;margin-bottom:8px;}
.seg-name{font-weight:700;font-size:14px;color:var(--text);margin-bottom:8px;}
.seg-bar-bg{background:var(--border2);border-radius:4px;height:6px;margin-bottom:6px;}
.seg-bar-fill{height:6px;border-radius:4px;}
.seg-meta{display:flex;justify-content:space-between;font-size:12px;color:var(--muted2);font-family:'JetBrains Mono',monospace;}
</style>
""", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# Analytics helpers (kept minimal — no charts)
# ══════════════════════════════════════════════════════════════════════════════

def build_analytics(_step_outputs):
    return {}


# ══════════════════════════════════════════════════════════════════════════════
# ADK loader
# ══════════════════════════════════════════════════════════════════════════════

@st.cache_resource
def load_adk():
    try:
        from google.adk.runners import Runner
        from google.adk.sessions import InMemorySessionService
        from google.genai import types as genai_types
        return Runner, InMemorySessionService, genai_types, None
    except Exception as e:
        return None, None, None, str(e)

# ══════════════════════════════════════════════════════════════════════════════
# Session state
# ══════════════════════════════════════════════════════════════════════════════

def init_state():
    for k, v in {
        "session_id":    str(uuid.uuid4()),
        "pipeline_step": 0,
        "brief_ready":   False,
        "final_brief":   "",
        "step_outputs":  {},
        "topic":         "",
        "analytics":     {},
        "input_key":     0,       # increment to clear the text_input widget
        "pending_topic": "",      # holds submitted topic until pipeline consumes it
        "display_topic":  "",      # human-readable label (without JSON payload)
        "chat_messages":  [],      # Q&A chat history for the campaign analyst
    }.items():
        if k not in st.session_state:
            st.session_state[k] = v

init_state()

PIPELINE_STEPS = [
    ("MarketResearcher",       "🔍 Market Research",    "Scanning market data…"),
    ("MessagingStrategist",    "💡 Messaging Strategy", "Crafting value props…"),
    ("AdCopyWriter",           "✍️  Ad Copy",            "Writing copy variations…"),
    ("CampaignBriefFormatter", "📄 Formatting Brief",   "Assembling brief…"),
]
OUTPUT_KEYS = ["market_research_summary","key_messaging","ad_copy_variations","final_campaign_brief"]

# ══════════════════════════════════════════════════════════════════════════════
# Sidebar
# ══════════════════════════════════════════════════════════════════════════════

def render_sidebar():
    with st.sidebar:
        st.markdown("""
        <div class="brand">
          <div class="brand-icon">⚡</div>
          <div class="brand-name">Campaign<span>Studio</span></div>
        </div>""", unsafe_allow_html=True)
        st.markdown(
            "<div style='font-size:10px;font-family:JetBrains Mono,monospace;"
            "text-transform:uppercase;letter-spacing:.14em;color:#4a5568;"
            "margin-bottom:12px'>Pipeline Status</div>", unsafe_allow_html=True)
        step = st.session_state.pipeline_step
        for i, (_, label, meta) in enumerate(PIPELINE_STEPS, start=1):
            if step == 0:   cls, dc, dt = "step-card","step-dot pending",str(i)
            elif i < step:  cls, dc, dt = "step-card done","step-dot done","✓"
            elif i == step: cls, dc, dt = "step-card active","step-dot active",str(i)
            else:           cls, dc, dt = "step-card","step-dot pending",str(i)
            st.markdown(f"""
            <div class="{cls}">
              <div class="{dc}">{dt}</div>
              <div><div class="step-label">{label}</div>
              <div class="step-meta">{meta}</div></div>
            </div>""", unsafe_allow_html=True)
        st.markdown("<hr style='margin:20px 0'>", unsafe_allow_html=True)
        if st.button("↺  New Campaign", use_container_width=True):
            for k, v in {"session_id": str(uuid.uuid4()), "pipeline_step": 0,
                         "brief_ready": False, "final_brief": "", "step_outputs": {},
                         "topic": "", "analytics": {}, "pending_topic": "",
                         "chat_messages": []}.items():
                st.session_state[k] = v
            st.session_state.input_key += 1   # clears the text_input widget
            st.rerun()
        st.markdown("<div style='height:16px'></div>", unsafe_allow_html=True)
        st.caption("Powered by Google ADK · Gemini 2.5 Flash")

# ══════════════════════════════════════════════════════════════════════════════
# ADK pipeline runner
# ══════════════════════════════════════════════════════════════════════════════

async def run_campaign_async(topic, prog_ph, stat_ph):
    Runner, InMemorySessionService, genai_types, err = load_adk()
    if err: return {"error": err}
    try:
        from marketing_campaign_agent.agent import root_agent
    except Exception as e:
        return {"error": f"Could not import agent: {e}"}
    try:
        svc = InMemorySessionService()
        APP, UID, SID = "campaign_studio", "user", st.session_state.session_id
        await svc.create_session(app_name=APP, user_id=UID, session_id=SID)
        runner  = Runner(agent=root_agent, app_name=APP, session_service=svc)
        content = genai_types.Content(role="user", parts=[genai_types.Part(text=topic)])
        results, step_idx = {}, 0
        async for event in runner.run_async(user_id=UID, session_id=SID, new_message=content):
            aname = getattr(event, "author", None)
            if aname:
                for i, (name, label, _) in enumerate(PIPELINE_STEPS, start=1):
                    if name.lower() in str(aname).lower() and i > step_idx:
                        step_idx = i
                        st.session_state.pipeline_step = step_idx
                        prog_ph.progress(step_idx / len(PIPELINE_STEPS))
                        stat_ph.markdown(
                            f"<span style='color:#00e5ff;font-family:JetBrains Mono,monospace;"
                            f"font-size:13px'>▶ {label}</span>",
                            unsafe_allow_html=True)
                        break
            if hasattr(event, "is_final_response") and event.is_final_response():
                if hasattr(event, "content") and event.content:
                    for part in event.content.parts:
                        if hasattr(part, "text") and part.text:
                            results["final_response"] = part.text
        session = await svc.get_session(app_name=APP, user_id=UID, session_id=SID)
        if session and hasattr(session, "state"):
            for key in OUTPUT_KEYS:
                v = session.state.get(key, "")
                if v: results[key] = v
        return results
    except Exception as e:
        import traceback
        return {"error": f"{e}\n\n{traceback.format_exc()}"}


def run_pipeline(topic):
    prog, stat = st.empty(), st.empty()
    try:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        res = loop.run_until_complete(run_campaign_async(topic, prog, stat))
        loop.close()
    except Exception as e:
        res = {"error": str(e)}
    prog.empty(); stat.empty()
    return res

# ══════════════════════════════════════════════════════════════════════════════
# Output renderer — all charts driven by live agent data
# ══════════════════════════════════════════════════════════════════════════════

def render_outputs():
    brief = st.session_state.final_brief
    if not brief:
        return

    # ── Final Campaign Brief ──────────────────────────────────────────────────
    st.markdown("<div class='div-label'>Final Campaign Brief</div>", unsafe_allow_html=True)
    c1, c2, _ = st.columns([1, 1, 4])
    with c1:
        st.download_button(
            "⬇ Download .md", data=brief,
            file_name=f"campaign_{st.session_state.topic[:20].replace(' ','_')}.md",
            mime="text/markdown",
        )
    with c2:
        st.download_button(
            "⬇ Download .txt", data=brief,
            file_name=f"campaign_{st.session_state.topic[:20].replace(' ','_')}.txt",
            mime="text/plain",
        )
    st.markdown("<div class='brief-box'>", unsafe_allow_html=True)
    st.markdown(brief)
    st.markdown("</div>", unsafe_allow_html=True)


# ══════════════════════════════════════════════════════════════════════════════
# ══════════════════════════════════════════════════════════════════════════════
# Campaign Studio Chat — content generation + professional poster rendering
# ══════════════════════════════════════════════════════════════════════════════

import json as _json_mod
import streamlit.components.v1 as _components

# ── System prompts ──────────────────────────────────────────────────────────────

ANALYST_SYSTEM_PROMPT = """
You are a Campaign Data Analyst and Content Creator assistant. The user has generated a marketing campaign and you have access to all the campaign data.

You handle TWO types of requests:

─────────────────────────────────────────────
1. CONTENT GENERATION (email, LinkedIn, social, SMS, blog, press release, etc.)
─────────────────────────────────────────────
When the user asks you to GENERATE, WRITE, or CREATE campaign content, produce the full content in rich Markdown. Use the campaign data (messaging, value props, ad copy, target audience) to make it relevant and on-brand.

Use appropriate structure for each content type:
- **Email**: Subject line, preheader, greeting, body (2-3 paragraphs), CTA, sign-off
- **LinkedIn post**: Hook line, body (3-4 short paragraphs), 3-5 hashtags, CTA
- **SMS**: 1-2 lines max, CTA link placeholder
- **Blog post**: Title, intro, 3 sections with subheadings, conclusion, CTA
- **Press release**: Headline, dateline, lead paragraph, 2-3 body paragraphs, boilerplate, contact

─────────────────────────────────────────────
2. ANALYSIS / Q&A
─────────────────────────────────────────────
For conversational or factual questions about the campaign, answer in plain concise Markdown.
"""

POSTER_SYSTEM_PROMPT = """
You are a professional brand designer and copywriter. Given a marketing campaign brief, output ONLY a single valid JSON object — no markdown fences, no backticks, no explanation, no text before or after.

The JSON must have exactly these fields:
{
  "product_name": "short brand name, 2-4 words max",
  "tagline": "punchy 5-9 word tagline",
  "headline": "bold 2-5 word headline, ALL CAPS style",
  "subheadline": "one compelling sentence, max 12 words",
  "body_copy": "2-3 punchy benefit lines, separated by \\n",
  "cta": "call-to-action button text, 2-5 words",
  "badge": "short badge like NEW or LIMITED OFFER or empty string",
  "accent_color": "#hexcode — vibrant brand-appropriate color",
  "bg_color": "#hexcode — deep/rich background that contrasts with accent",
  "text_color": "#ffffff",
  "style": "one of: tech | luxury | bold | minimal | vibrant",
  "bullet_points": ["benefit 1 max 6 words", "benefit 2 max 6 words", "benefit 3 max 6 words"]
}

Rules: keep all string values SHORT. body_copy max 3 lines. bullet_points exactly 3 items. Output raw JSON only — the very first character must be { and the last must be }.
"""

# ── Context builder ─────────────────────────────────────────────────────────────

def build_campaign_context():
    so = st.session_state.step_outputs
    parts = []
    if so.get("market_research_summary"):
        parts.append("=== MARKET RESEARCH ===\n" + so["market_research_summary"][:3000])
    if so.get("key_messaging"):
        parts.append("=== KEY MESSAGING ===\n" + so["key_messaging"][:2000])
    if so.get("ad_copy_variations"):
        parts.append("=== AD COPY ===\n" + so["ad_copy_variations"][:2000])
    if st.session_state.final_brief:
        parts.append("=== FINAL BRIEF ===\n" + st.session_state.final_brief[:3000])
    return "\n\n".join(parts)

# ── Core Gemini caller ──────────────────────────────────────────────────────────

def _gemini_call(system_text, user_text, history=None, max_tokens=1024, temperature=0.7):
    import urllib.request, urllib.error
    api_key = os.environ.get("GOOGLE_API_KEY", "").strip()
    if not api_key:
        return "⚠️ **GOOGLE_API_KEY not set.** Add it to your `.env` and restart."
    contents = []
    for msg in (history or []):
        role = "model" if msg["role"] == "assistant" else "user"
        text = msg.get("content", "")
        if text:
            contents.append({"role": role, "parts": [{"text": text}]})
    contents.append({"role": "user", "parts": [{"text": user_text}]})
    payload = {
        "system_instruction": {"parts": [{"text": system_text}]},
        "contents": contents,
        "generationConfig": {"maxOutputTokens": max_tokens, "temperature": temperature},
    }
    model = os.environ.get("GOOGLE_GENAI_MODEL", "gemini-2.5-flash")
    url = (f"https://generativelanguage.googleapis.com/v1beta/models/"
           f"{model}:generateContent?key={api_key}")
    req = urllib.request.Request(
        url, data=_json_mod.dumps(payload).encode(),
        headers={"Content-Type": "application/json"}, method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            result = _json_mod.loads(resp.read().decode())
            candidates = result.get("candidates", [])
            if not candidates:
                return "⚠️ Gemini returned no candidates."
            parts = candidates[0].get("content", {}).get("parts", [])
            return "".join(p.get("text", "") for p in parts).strip()
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="ignore")
        return f"⚠️ HTTP {e.code}: {body[:300]}"
    except Exception as e:
        return f"⚠️ Error: {e}"

# ── Poster HTML generator ───────────────────────────────────────────────────────

def _hex_to_rgb(h):
    h = h.lstrip("#")
    try:
        return tuple(int(h[i:i+2], 16) for i in (0, 2, 4))
    except Exception:
        return (0, 229, 255)

def _render_poster_html(d):
    style     = d.get("style", "tech")
    accent    = d.get("accent_color", "#00e5ff")
    bg        = d.get("bg_color", "#060d1a")
    txt       = d.get("text_color", "#ffffff")
    name      = d.get("product_name", "")
    headline  = d.get("headline", "")
    tagline   = d.get("tagline", "")
    sub       = d.get("subheadline", "")
    body      = d.get("body_copy", "").replace("\n", "<br>")
    cta       = d.get("cta", "Learn More")
    badge     = d.get("badge", "")
    bullets   = d.get("bullet_points", [])

    grad_map = {
        "tech":    ("#0a1628", "#0d2040"),
        "luxury":  ("#0d0a08", "#1a1208"),
        "bold":    ("#0f0014", "#1a0028"),
        "minimal": ("#f0f0f0", "#e0e0e0"),
        "vibrant": ("#060620", "#0f0830"),
    }
    g1, g2 = grad_map.get(style, ("#0a1628", "#0d2040"))
    if style == "minimal":
        txt = "#111111"

    ar, ag, ab = _hex_to_rgb(accent)

    bullet_html = "".join(
        f'<div class="bullet"><span class="bdot"></span><span>{b}</span></div>'
        for b in bullets[:3]
    )
    badge_html = f'<div class="badge">{badge}</div>' if badge else ""

    return f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Space+Grotesk:wght@300;400;500;600;700&family=Inter:wght@300;400;700&display=swap');
*{{margin:0;padding:0;box-sizing:border-box;}}
html,body{{width:100%;height:100%;}}
body{{
  min-height:430px;
  background:linear-gradient(140deg,{g1} 0%,{bg} 45%,{g2} 100%);
  font-family:'Space Grotesk',sans-serif;
  color:{txt};
  overflow:hidden;
  position:relative;
}}
.bg-grid{{
  position:absolute;inset:0;
  background-image:
    linear-gradient(rgba({ar},{ag},{ab},0.04) 1px,transparent 1px),
    linear-gradient(90deg,rgba({ar},{ag},{ab},0.04) 1px,transparent 1px);
  background-size:44px 44px;
  pointer-events:none;
}}
.glow1{{
  position:absolute;top:-100px;right:-80px;
  width:380px;height:380px;border-radius:50%;
  background:radial-gradient(circle,rgba({ar},{ag},{ab},0.20) 0%,transparent 65%);
  pointer-events:none;
}}
.glow2{{
  position:absolute;bottom:-60px;left:-60px;
  width:260px;height:260px;border-radius:50%;
  background:radial-gradient(circle,rgba({ar},{ag},{ab},0.12) 0%,transparent 65%);
  pointer-events:none;
}}
.poster{{
  position:relative;z-index:2;
  display:flex;flex-direction:column;
  padding:36px 44px 32px;
  min-height:430px;
}}
.topbar{{
  display:flex;align-items:center;justify-content:space-between;
  margin-bottom:20px;
}}
.brand{{
  font-family:'Bebas Neue',sans-serif;
  font-size:20px;letter-spacing:4px;
  color:{accent};text-transform:uppercase;
}}
.badge{{
  background:{accent};color:#000;
  font-size:9px;font-weight:700;letter-spacing:2.5px;
  padding:4px 14px;border-radius:20px;text-transform:uppercase;
}}
.divider{{
  height:2px;
  background:linear-gradient(90deg,{accent},rgba({ar},{ag},{ab},0.25),transparent);
  border-radius:2px;margin-bottom:26px;
}}
.hero{{display:flex;gap:36px;align-items:flex-start;flex:1;}}
.left{{flex:1;min-width:0;}}
.right{{
  width:190px;flex-shrink:0;
  display:flex;flex-direction:column;gap:10px;
  padding-top:4px;
}}
.headline{{
  font-family:'Bebas Neue',sans-serif;
  font-size:52px;line-height:0.93;
  letter-spacing:1.5px;
  color:{txt};text-transform:uppercase;
  margin-bottom:10px;
}}
.hl-accent{{color:{accent};}}
.sub{{
  font-size:14px;font-weight:600;
  color:rgba({ar},{ag},{ab},1);
  margin-bottom:10px;
  line-height:1.45;letter-spacing:0.2px;
}}
.tagline{{
  font-size:11.5px;font-weight:400;font-style:italic;
  color:rgba(255,255,255,0.45);
  margin-bottom:18px;letter-spacing:0.6px;
}}
.body{{
  font-size:12.5px;line-height:1.7;
  color:rgba(255,255,255,0.65);
  margin-bottom:22px;max-width:310px;
}}
.cta{{
  display:inline-block;
  background:{accent};color:#000;
  font-family:'Space Grotesk',sans-serif;
  font-size:11.5px;font-weight:700;
  letter-spacing:1.8px;text-transform:uppercase;
  padding:11px 26px;border-radius:6px;
  box-shadow:0 0 24px rgba({ar},{ag},{ab},0.50);
}}
.panel-lbl{{
  font-size:9px;font-weight:600;letter-spacing:2.5px;
  text-transform:uppercase;color:rgba(255,255,255,0.3);
  margin-bottom:8px;
}}
.bullet{{
  display:flex;align-items:center;gap:9px;
  font-size:11.5px;font-weight:500;
  color:rgba(255,255,255,0.82);
  padding:8px 12px;
  background:rgba({ar},{ag},{ab},0.08);
  border:1px solid rgba({ar},{ag},{ab},0.22);
  border-radius:8px;
  line-height:1.3;
}}
.bdot{{
  width:6px;height:6px;border-radius:50%;
  background:{accent};flex-shrink:0;
  box-shadow:0 0 7px rgba({ar},{ag},{ab},0.9);
}}
.foot{{
  display:flex;align-items:center;justify-content:space-between;
  margin-top:24px;padding-top:14px;
  border-top:1px solid rgba({ar},{ag},{ab},0.14);
}}
.foot-l{{font-size:10.5px;color:rgba(255,255,255,0.28);letter-spacing:0.4px;}}
.foot-r{{font-size:10.5px;font-weight:700;color:rgba({ar},{ag},{ab},0.55);letter-spacing:1.2px;text-transform:uppercase;}}
</style>
</head>
<body>
<div class="bg-grid"></div>
<div class="glow1"></div>
<div class="glow2"></div>
<div class="poster">
  <div class="topbar">
    <div class="brand">{name}</div>
    {badge_html}
  </div>
  <div class="divider"></div>
  <div class="hero">
    <div class="left">
      <div class="headline">{headline}</div>
      <div class="sub">{sub}</div>
      <div class="tagline">"{tagline}"</div>
      <div class="body">{body}</div>
      <div class="cta">{cta} &rarr;</div>
    </div>
    <div class="right">
      <div class="panel-lbl">Key Benefits</div>
      {bullet_html}
    </div>
  </div>
  <div class="foot">
    <div class="foot-l">{name} &middot; Campaign Creative</div>
    <div class="foot-r">&#9733; Professional Grade</div>
  </div>
</div>
</body>
</html>"""

def generate_poster(user_prompt):
    ctx = build_campaign_context()
    user_text = (
        f"User request: {user_prompt}\n\n"
        f"Campaign context:\n{ctx[:4000]}\n\n"
        "Output ONLY the JSON object. No markdown fences, no extra text."
    )
    raw = _gemini_call(POSTER_SYSTEM_PROMPT, user_text, max_tokens=2048, temperature=0.55)
    # Strip markdown fences if Gemini wraps in ```json ... ```
    clean = re.sub(r"```[a-z]*\n?", "", raw.strip())
    clean = re.sub(r"```", "", clean).strip()
    # Extract the first {...} JSON block if there's surrounding text
    m = re.search(r"\{[\s\S]+\}", clean)
    if m:
        clean = m.group(0)
    try:
        data = _json_mod.loads(clean)
        return data, ""
    except Exception as ex:
        return None, f"Could not parse poster JSON ({ex}):\n{raw[:400]}"

# ── Main analyst caller ─────────────────────────────────────────────────────────

def call_analyst_api(user_question):
    ctx = build_campaign_context()
    system_text = ANALYST_SYSTEM_PROMPT + "\n\n=== CAMPAIGN DATA ===\n" + ctx
    gen_kw = ["generate","write","create","draft","compose","produce",
              "email","linkedin","newsletter","blog","sms","press release",
              "social post","campaign copy","subject line"]
    is_gen = any(k in user_question.lower() for k in gen_kw)
    history = [m for m in st.session_state.chat_messages
               if m["role"] in ("user","assistant") and m.get("content")]
    return _gemini_call(system_text, user_question,
                        history=history[:-1],
                        max_tokens=2048 if is_gen else 1024)

def _is_poster_request(text):
    kws = ["poster","banner","flyer","design a","create a design",
           "make a poster","campaign poster","ad banner","generate poster",
           "visual poster","design poster","create poster","make poster"]
    t = text.lower()
    return any(k in t for k in kws)

# ── Chat panel ──────────────────────────────────────────────────────────────────

def render_chat_panel():
    if not st.session_state.brief_ready:
        return

    st.markdown("<div class='div-label'>Campaign Studio</div>", unsafe_allow_html=True)
    st.markdown("""
    <div style='background:rgba(0,229,255,.04);border:1px solid rgba(0,229,255,.18);
    border-radius:12px;padding:16px 20px;margin-bottom:20px;'>
      <div style='font-size:13px;color:#e2eaf5;font-weight:700;margin-bottom:8px;'>
        💬 Generate content or design a campaign poster
      </div>
      <div style='font-size:12px;color:#718096;font-family:JetBrains Mono,monospace;line-height:2;'>
        <span style='color:#00e5ff;font-weight:600;'>🎨 Poster</span>&nbsp;&nbsp;→&nbsp;&nbsp;"Generate a campaign poster" &middot; "Design a banner"<br>
        <span style='color:#a78bfa;font-weight:600;'>✍️ Content</span>&nbsp;&nbsp;→&nbsp;&nbsp;"Write a LinkedIn post" &middot; "Draft an email" &middot; "Create an SMS blast"<br>
        <span style='color:#34d399;font-weight:600;'>🔍 Analysis</span>&nbsp;&nbsp;→&nbsp;&nbsp;"Summarise value props" &middot; "Who is the target audience?"
      </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Message history ───────────────────────────────────────────────────────
    for i, msg in enumerate(st.session_state.chat_messages):
        if msg["role"] == "user":
            st.markdown(
                f"<div style='background:#16202c;border:1px solid rgba(255,255,255,0.07);"
                f"border-radius:10px;padding:12px 16px;margin-bottom:12px;'>"
                f"<div style='font-size:9.5px;color:#4a5568;font-family:JetBrains Mono,monospace;"
                f"letter-spacing:.14em;text-transform:uppercase;margin-bottom:5px;'>You</div>"
                f"<div style='font-size:14px;color:#e2eaf5;'>{msg['content']}</div>"
                f"</div>",
                unsafe_allow_html=True,
            )
        elif msg.get("type") == "poster":
            # Poster card
            st.markdown(
                "<div style='background:rgba(0,229,255,.025);border:1px solid rgba(0,229,255,.20);"
                "border-radius:14px;padding:18px 20px;margin-bottom:12px;'>",
                unsafe_allow_html=True,
            )
            st.markdown(
                "<div style='font-size:9.5px;color:#00e5ff;font-family:JetBrains Mono,monospace;"
                "letter-spacing:.14em;text-transform:uppercase;margin-bottom:12px;'>"
                "🎨 Campaign Poster</div>",
                unsafe_allow_html=True,
            )
            if msg.get("poster_html"):
                _components.html(msg["poster_html"], height=465, scrolling=False)
            if msg.get("meta"):
                st.markdown(
                    f"<div style='margin-top:10px;font-size:12px;color:#4a5568;"
                    f"font-family:JetBrains Mono,monospace;'>{msg['meta']}</div>",
                    unsafe_allow_html=True,
                )
            if msg.get("poster_html"):
                slug = st.session_state.topic[:20].replace(" ", "_")
                st.download_button(
                    "⬇ Download Poster (HTML)",
                    data=msg["poster_html"],
                    file_name=f"poster_{slug}.html",
                    mime="text/html",
                    key=f"dl_poster_{i}",
                )
            st.markdown("</div>", unsafe_allow_html=True)

        else:
            # Regular text / content message
            st.markdown(
                "<div style='background:rgba(167,139,250,.03);border:1px solid rgba(167,139,250,.14);"
                "border-radius:10px;padding:14px 18px;margin-bottom:12px;'>",
                unsafe_allow_html=True,
            )
            st.markdown(
                "<div style='font-size:9.5px;color:#a78bfa;font-family:JetBrains Mono,monospace;"
                "letter-spacing:.14em;text-transform:uppercase;margin-bottom:8px;'>"
                "Assistant</div>",
                unsafe_allow_html=True,
            )
            st.markdown(msg.get("content", ""))
            st.markdown("</div>", unsafe_allow_html=True)

    # ── Input form ────────────────────────────────────────────────────────────
    with st.form(key="chat_form", clear_on_submit=True):
        c1, c2 = st.columns([6, 1], gap="small")
        with c1:
            question = st.text_input(
                "q",
                placeholder='"Generate a campaign poster"  or  "Write a LinkedIn post"  or  "Who is the target audience?"',
                label_visibility="collapsed",
                key=f"chat_q_{len(st.session_state.chat_messages)}",
            )
        with c2:
            ask_btn = st.form_submit_button("Send ↗", use_container_width=True)

        if ask_btn and (question or "").strip():
            q = question.strip()
            st.session_state.chat_messages.append({"role": "user", "content": q})

            if _is_poster_request(q):
                with st.spinner("🎨 Designing your poster…"):
                    poster_data, err = generate_poster(q)
                if err or not poster_data:
                    st.session_state.chat_messages.append({
                        "role": "assistant", "type": "text",
                        "content": f"⚠️ Poster generation failed. {err}",
                    })
                else:
                    html_out = _render_poster_html(poster_data)
                    st.session_state.chat_messages.append({
                        "role": "assistant",
                        "type": "poster",
                        "poster_html": html_out,
                        "meta": (
                            f"Style: {poster_data.get('style','').upper()} &nbsp;·&nbsp; "
                            f"Accent: {poster_data.get('accent_color','')} &nbsp;·&nbsp; "
                            f"Download HTML to use across your campaigns."
                        ),
                    })
            else:
                with st.spinner("Thinking…"):
                    answer = call_analyst_api(q)
                st.session_state.chat_messages.append({
                    "role": "assistant", "type": "text", "content": answer,
                })
            st.rerun()

    if st.session_state.chat_messages:
        if st.button("🗑 Clear chat", key="clear_chat"):
            st.session_state.chat_messages = []
            st.rerun()

# ══════════════════════════════════════════════════════════════════════════════
# Main
# ══════════════════════════════════════════════════════════════════════════════
render_sidebar()

st.markdown("""
<div class="hero">
  <div class="hero-eyebrow">
    <div class="hero-dot"></div>
    AI Marketing Intelligence Platform
  </div>
  <p class="hero-title">Campaign Analytics<br>
    <span class="hero-accent">Intelligence Studio</span>
  </p>
  <p class="hero-sub">
    Generate a complete data-driven campaign — real-time market research, dynamic analytics
    charts extracted live from AI agent output, messaging strategy, ad copy, and a final brief.
  </p>
</div>""", unsafe_allow_html=True)

_, _, _, adk_err = load_adk()
if adk_err:
    st.error(f"⚠️ ADK not available: {adk_err}\n\nRun: `pip install google-adk`")

st.markdown("<div class='stag'>01 — Campaign Input</div>", unsafe_allow_html=True)
st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)

# ── Optional context: document upload + reference URL (outside form) ───────────
st.markdown(
    "<div style='font-size:12px;font-family:JetBrains Mono,monospace;"
    "text-transform:uppercase;letter-spacing:.12em;color:#4a5568;"
    "margin-bottom:6px'>Optional Context</div>",
    unsafe_allow_html=True,
)
_col_up, _col_url = st.columns([1, 1], gap="medium")
with _col_up:
    _uploaded_files = st.file_uploader(
        "📄 Upload product docs / briefs (PDF, TXT, MD — multiple allowed)",
        type=["pdf", "txt", "md"],
        accept_multiple_files=True,
        key=f"doc_upload_{st.session_state.input_key}",
    )
with _col_url:
    _ref_url = st.text_input(
        "🔗 Company / product reference URL",
        placeholder="https://yourcompany.com",
        key=f"ref_url_{st.session_state.input_key}",
    )

st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

# Use a form so pressing Enter also submits
with st.form(key="campaign_form", clear_on_submit=True):
    c1, c2 = st.columns([5, 1], gap="small")
    with c1:
        topic_val = st.text_input(
            "topic",
            placeholder="e.g. 'AI-powered test automation SaaS for enterprise DevOps teams'",
            label_visibility="collapsed",
            key=f"topic_input_{st.session_state.input_key}",
        )
    with c2:
        go_btn = st.form_submit_button(
            "⚡ Generate",
            disabled=(st.session_state.pipeline_step > 0 and not st.session_state.brief_ready),
            use_container_width=True,
        )
    if go_btn:
        topic_val = (topic_val or "").strip()
        if not topic_val:
            st.warning("Please enter a product or campaign topic first.")
        elif adk_err:
            st.error("Cannot run — ADK not installed.")
        else:
            # Extract text from all uploaded files
            import pypdf as _pypdf_mod
            import json as _json
            _docs = []
            for _f in (_uploaded_files or []):
                try:
                    if _f.type == "application/pdf":
                        try:
                            _reader = _pypdf_mod.PdfReader(_f)
                            _text = "\n".join(p.extract_text() or "" for p in _reader.pages)
                        except Exception:
                            _text = _f.read().decode("utf-8", errors="ignore")
                    else:
                        _text = _f.read().decode("utf-8", errors="ignore")
                    if _text.strip():
                        _docs.append({"filename": _f.name, "content": _text.strip()})
                except Exception as _ex:
                    st.warning(f"Could not read {_f.name}: {_ex}")

            # Build enriched payload if optional context provided
            _ref = (_ref_url or "").strip()
            if _docs or _ref:
                _payload = {"topic": topic_val}
                if _docs:
                    # Single doc: flat string for backward compat; multiple: labelled sections
                    if len(_docs) == 1:
                        _payload["uploaded_document"] = _docs[0]["content"]
                    else:
                        _payload["uploaded_document"] = "\n\n".join(
                            f"--- FILE: {d['filename']} ---\n{d['content']}" for d in _docs
                        )
                        _payload["uploaded_document_count"] = len(_docs)
                if _ref:
                    _payload["reference_url"] = _ref
                _enriched = _json.dumps(_payload)
            else:
                _enriched = topic_val

            st.session_state.pending_topic = _enriched
            st.session_state.display_topic = topic_val
            st.session_state.input_key += 1   # clear input on next render

# Run pipeline from pending_topic (set by form submission above)
if st.session_state.pending_topic:
    topic_val = st.session_state.pending_topic
    _display = st.session_state.get("display_topic", topic_val)
    st.session_state.pending_topic = ""   # consume it
    st.session_state.update(
        topic=_display, pipeline_step=1, brief_ready=False,
        final_brief="", step_outputs={}, analytics={}, chat_messages=[])
    st.markdown(
        f"<p style='font-family:JetBrains Mono,monospace;font-size:.85rem;"
        f"color:#718096;margin-top:.7rem'>Launching pipeline for: "
        f"<strong style='color:#e2eaf5'>{_display}</strong></p>",
        unsafe_allow_html=True)
    with st.spinner("AI agents working…"):
        results = run_pipeline(topic_val)
    if "error" in results:
        st.error(f"Pipeline error:\n\n```\n{results['error']}\n```")
        st.session_state.pipeline_step = 0
    else:
        for key in OUTPUT_KEYS[:-1]:
            if key in results:
                st.session_state.step_outputs[key] = results[key]
        final = results.get("final_campaign_brief") or results.get("final_response", "")
        st.session_state.final_brief   = final
        st.session_state.brief_ready   = bool(final)
        st.session_state.pipeline_step = len(PIPELINE_STEPS) + 1
        st.session_state.analytics = build_analytics(st.session_state.step_outputs)
        if final:
            st.success("✅ Campaign brief ready — scroll down to view.")
        else:
            st.warning("Pipeline finished but no final brief returned.")
    st.rerun()

render_outputs()
render_chat_panel()