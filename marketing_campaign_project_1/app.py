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
@import url('https://fonts.googleapis.com/css2?family=Cabinet+Grotesk:wght@400;500;700;800;900&family=JetBrains+Mono:wght@400;500&display=swap');

/* ── Design tokens ─────────────────────────────────────────────────────── */
:root {
  --bg:      #070b12;
  --surface: #0c1220;
  --card:    #111c2e;
  --card2:   #162236;
  --border:  rgba(255,255,255,0.09);
  --border2: rgba(0,229,255,0.22);
  --accent:  #00e5ff;
  --accent2: #a78bfa;
  --accent3: #f59e0b;
  --green:   #34d399;
  --red:     #f87171;
  --ag:      rgba(0,229,255,0.12);
  --text:    #f0f4ff;        /* bright white — primary text */
  --text2:   #c8d4e8;        /* secondary text — still clearly readable */
  --muted:   #8899aa;        /* tertiary / hints — visible on dark */
  --r:12px; --rs:8px;
}

/* ── Global ────────────────────────────────────────────────────────────── */
html,body,[data-testid="stAppViewContainer"]{
  background:var(--bg)!important;
  color:var(--text)!important;
  font-family:'Cabinet Grotesk',sans-serif!important;
}
[data-testid="stAppViewContainer"]{
  background-image:
    linear-gradient(rgba(0,229,255,.03) 1px,transparent 1px),
    linear-gradient(90deg,rgba(0,229,255,.03) 1px,transparent 1px)!important;
  background-size:52px 52px!important;
}
* { color: inherit; }

/* ── Sidebar ───────────────────────────────────────────────────────────── */
[data-testid="stSidebar"]{
  background:var(--surface)!important;
  border-right:1px solid rgba(0,229,255,.15)!important;
}
[data-testid="stSidebar"] *{ color:var(--text)!important; }

/* ── Main container ────────────────────────────────────────────────────── */
.main .block-container{max-width:1360px!important;padding:1.5rem 2.4rem 5rem!important;}
h1,h2,h3{ color:var(--text)!important; }

/* ── Labels & captions ─────────────────────────────────────────────────── */
label, .stTextInput label, .stFileUploader label,
[data-testid="stFileUploaderDropzone"] *,
p, span, div {
  color: var(--text) !important;
}
.stTextInput label p,
.stFileUploader label p,
[data-testid="InputInstructions"],
[data-testid="stFileUploaderDropzoneInstructions"] p,
[data-testid="stFileUploaderDropzoneInstructions"] span {
  color: var(--text2) !important;
  font-size: 13px !important;
}
small, .stCaption, [data-testid="stCaptionContainer"] p {
  color: var(--muted) !important;
}

/* ── Text inputs ───────────────────────────────────────────────────────── */
.stTextInput input, .stTextArea textarea {
  background: var(--card) !important;
  border: 1.5px solid rgba(0,229,255,.30) !important;
  border-radius: var(--r) !important;
  color: var(--text) !important;
  font-family: 'Cabinet Grotesk',sans-serif !important;
  font-size: 15px !important;
  padding: 12px 16px !important;
}
.stTextInput input::placeholder, .stTextArea textarea::placeholder {
  color: var(--muted) !important;
  opacity: 1 !important;
}
.stTextInput input:focus, .stTextArea textarea:focus {
  border-color: var(--accent) !important;
  box-shadow: 0 0 0 3px var(--ag) !important;
}

/* ── File uploader ─────────────────────────────────────────────────────── */
[data-testid="stFileUploaderDropzone"] {
  background: var(--card) !important;
  border: 1.5px dashed rgba(0,229,255,.40) !important;
  border-radius: var(--r) !important;
}
[data-testid="stFileUploaderDropzone"]:hover {
  border-color: var(--accent) !important;
  background: rgba(0,229,255,.05) !important;
}
[data-testid="stFileUploaderDropzone"] button {
  background: rgba(0,229,255,.12) !important;
  color: var(--accent) !important;
  border: 1px solid rgba(0,229,255,.35) !important;
  border-radius: 8px !important;
  font-weight: 700 !important;
}
[data-testid="stFileUploaderDropzoneInstructions"] {
  color: var(--text2) !important;
}

/* ── Buttons ───────────────────────────────────────────────────────────── */
.stButton > button, .stFormSubmitButton > button {
  background: linear-gradient(135deg,#00e5ff 0%,#0077cc 100%) !important;
  color: #ffffff !important;           /* WHITE text — always readable */
  border: none !important;
  border-radius: var(--r) !important;
  font-family: 'Cabinet Grotesk',sans-serif !important;
  font-weight: 900 !important;
  font-size: 14px !important;
  padding: 12px 28px !important;
  letter-spacing: .06em !important;
  box-shadow: 0 0 24px rgba(0,229,255,.40) !important;
  transition: all .2s !important;
  text-shadow: 0 1px 2px rgba(0,0,0,.4) !important;
}
.stButton > button:hover, .stFormSubmitButton > button:hover {
  transform: translateY(-2px) !important;
  box-shadow: 0 0 40px rgba(0,229,255,.60) !important;
}
.stButton > button:disabled, .stFormSubmitButton > button:disabled {
  background: rgba(255,255,255,.08) !important;
  color: var(--muted) !important;
  box-shadow: none !important;
  transform: none !important;
}
/* Download buttons */
.stDownloadButton > button {
  background: rgba(0,229,255,.08) !important;
  color: var(--accent) !important;
  border: 1px solid rgba(0,229,255,.30) !important;
  border-radius: var(--r) !important;
  font-weight: 700 !important;
  font-size: 13px !important;
  padding: 9px 20px !important;
}
.stDownloadButton > button:hover {
  background: rgba(0,229,255,.18) !important;
  border-color: var(--accent) !important;
}

/* ── Progress / spinner ────────────────────────────────────────────────── */
.stProgress > div > div { background:linear-gradient(90deg,var(--accent),var(--accent2))!important; }
.stSpinner > div { border-top-color:var(--accent)!important; }

/* ── Alerts / messages ─────────────────────────────────────────────────── */
.stAlert {
  background: var(--card) !important;
  border-radius: var(--r) !important;
  border: 1px solid var(--border2) !important;
}
.stAlert p, .stAlert span { color: var(--text) !important; }

/* ── Expanders ─────────────────────────────────────────────────────────── */
.streamlit-expanderHeader {
  background: var(--card) !important;
  border: 1px solid rgba(0,229,255,.20) !important;
  border-radius: var(--r) !important;
  color: var(--text) !important;
  font-weight: 700 !important;
  font-size: 14px !important;
}
.streamlit-expanderContent {
  background: var(--card2) !important;
  border: 1px solid rgba(0,229,255,.14) !important;
  border-top: none !important;
  border-radius: 0 0 var(--r) var(--r) !important;
}
.streamlit-expanderContent * { color: var(--text) !important; }

/* ── Code ──────────────────────────────────────────────────────────────── */
code,pre {
  background: #060a14 !important;
  border: 1px solid rgba(0,229,255,.15) !important;
  border-radius: 6px !important;
  color: #6ee7b7 !important;
  font-family: 'JetBrains Mono',monospace !important;
}

/* ── Sidebar brand ─────────────────────────────────────────────────────── */
.brand{display:flex;align-items:center;gap:10px;padding:14px 0 28px;}
.brand-icon{width:36px;height:36px;border-radius:10px;background:linear-gradient(135deg,#00e5ff,#0066cc);
  display:flex;align-items:center;justify-content:center;font-size:17px;flex-shrink:0;}
.brand-name{font-size:1.1rem;font-weight:900;color:var(--text)!important;}
.brand-name span{color:var(--accent)!important;}

/* ── Hero section ──────────────────────────────────────────────────────── */
.hero{padding:2.2rem 0 2.8rem;}
.hero-eyebrow{
  display:inline-flex;align-items:center;gap:8px;
  background:rgba(0,229,255,.10);border:1px solid rgba(0,229,255,.28);
  border-radius:100px;padding:6px 16px;margin-bottom:1.4rem;
  font-family:'JetBrains Mono',monospace;font-size:11px;
  letter-spacing:.16em;text-transform:uppercase;color:var(--accent)!important;
}
.hero-dot{width:7px;height:7px;border-radius:50%;background:var(--accent);
  box-shadow:0 0 8px var(--accent);animation:blink 2s infinite;}
@keyframes blink{0%,100%{opacity:1}50%{opacity:.25}}
.hero-title{
  font-size:clamp(2.4rem,5vw,4rem);font-weight:900;line-height:1.05;
  color:var(--text)!important;margin:0;letter-spacing:-.02em;
}
.hero-accent{
  background:linear-gradient(135deg,#00e5ff 0%,#a78bfa 55%,#f59e0b 100%);
  -webkit-background-clip:text;-webkit-text-fill-color:transparent;background-clip:text;
}
.hero-sub{
  font-size:1rem;color:var(--text2)!important;
  margin-top:1rem;max-width:620px;line-height:1.7;
}

/* ── Input section tag ─────────────────────────────────────────────────── */
.stag{
  display:inline-flex;align-items:center;gap:6px;
  background:rgba(0,229,255,.10);color:var(--accent)!important;
  font-family:'JetBrains Mono',monospace;font-size:11px;
  letter-spacing:.16em;text-transform:uppercase;
  padding:5px 14px;border-radius:20px;
  border:1px solid rgba(0,229,255,.25);margin-bottom:12px;
}
.stag::before{content:'//';opacity:.5;font-size:9px;margin-right:2px;}

/* ── Optional context box ──────────────────────────────────────────────── */
.ctx-box {
  background: var(--card);
  border: 1px solid rgba(0,229,255,.20);
  border-radius: var(--r);
  padding: 18px 20px;
  margin-bottom: 14px;
}
.ctx-label {
  font-family: 'JetBrains Mono',monospace;
  font-size: 10px;
  font-weight: 700;
  letter-spacing: .18em;
  text-transform: uppercase;
  color: var(--accent) !important;
  margin-bottom: 12px;
  display: flex;
  align-items: center;
  gap: 8px;
}
.ctx-label::before {
  content: '';
  width: 3px; height: 12px;
  background: var(--accent);
  border-radius: 2px;
  display: inline-block;
}

/* ── Topic input row ───────────────────────────────────────────────────── */
.topic-box {
  background: var(--card);
  border: 1.5px solid rgba(0,229,255,.25);
  border-radius: var(--r);
  padding: 6px 8px 6px 16px;
  display: flex; align-items: center; gap: 10px;
  margin-top: 4px;
}

/* ── Pipeline step cards ───────────────────────────────────────────────── */
.step-card{
  background:var(--card);border:1px solid rgba(255,255,255,.08);
  border-radius:var(--rs);padding:12px 15px;margin-bottom:8px;
  display:flex;align-items:center;gap:11px;
  transition:border-color .2s;
}
.step-card.active{border-color:var(--accent);background:rgba(0,229,255,.06);}
.step-card.done{border-color:var(--green);background:rgba(52,211,153,.05);}
.step-dot{
  width:30px;height:30px;border-radius:50%;
  display:flex;align-items:center;justify-content:center;
  font-size:11px;font-weight:700;flex-shrink:0;
  font-family:'JetBrains Mono',monospace;
}
.step-dot.pending{background:rgba(255,255,255,.10);color:var(--muted)!important;}
.step-dot.active{background:var(--accent);color:#000!important;box-shadow:0 0 14px rgba(0,229,255,.5);}
.step-dot.done{background:var(--green);color:#000!important;}
.step-label{font-size:13px;font-weight:700;color:var(--text)!important;}
.step-meta{font-size:11px;color:var(--muted)!important;margin-top:2px;}

/* ── Metric cards ──────────────────────────────────────────────────────── */
.mcard{
  background:var(--card);border:1px solid rgba(0,229,255,.18);
  border-radius:var(--r);padding:20px 22px;
  position:relative;overflow:hidden;
  transition:border-color .2s,transform .2s;
}
.mcard:hover{border-color:var(--accent);transform:translateY(-2px);}
.mcard::before{
  content:'';position:absolute;top:0;left:0;right:0;height:2px;
  background:linear-gradient(90deg,transparent,var(--mc,#00e5ff),transparent);
}
.mcard-label{font-size:11px;color:var(--muted)!important;text-transform:uppercase;letter-spacing:.1em;margin-bottom:8px;}
.mcard-value{font-size:1.9rem;font-weight:900;color:var(--text)!important;line-height:1;}
.mcard-sub{font-size:12px;color:var(--text2)!important;margin-top:6px;}
.mcard-badge{
  display:inline-flex;align-items:center;gap:4px;
  background:rgba(52,211,153,.15);color:var(--green)!important;
  font-size:11px;font-weight:700;padding:3px 9px;
  border-radius:5px;margin-top:6px;
  font-family:'JetBrains Mono',monospace;
}
.mcard-badge.amber{background:rgba(245,158,11,.15);color:var(--accent3)!important;}

/* ── Campaign brief box ────────────────────────────────────────────────── */
.brief-box{
  background:var(--card);border:1px solid rgba(0,229,255,.18);
  border-radius:var(--r);padding:28px 34px;
  max-height:680px;overflow-y:auto;line-height:1.8;
  color:var(--text)!important;
}
.brief-box *{color:var(--text)!important;}
.brief-box::-webkit-scrollbar{width:5px;}
.brief-box::-webkit-scrollbar-thumb{background:rgba(0,229,255,.25);border-radius:3px;}

/* ── Section dividers ──────────────────────────────────────────────────── */
.div-label{
  display:flex;align-items:center;gap:12px;
  margin:32px 0 22px;
  color:var(--accent)!important;
  font-size:10px;font-family:'JetBrains Mono',monospace;
  letter-spacing:.16em;text-transform:uppercase;font-weight:700;
}
.div-label::before,.div-label::after{
  content:'';flex:1;height:1px;
  background:linear-gradient(90deg,transparent,rgba(0,229,255,.25),transparent);
}

/* ── Chart header ──────────────────────────────────────────────────────── */
.chart-hdr{
  font-size:11px;font-weight:700;text-transform:uppercase;
  letter-spacing:.12em;color:var(--text2)!important;
  margin-bottom:8px;font-family:'JetBrains Mono',monospace;
}

/* ── Horizontal rule ───────────────────────────────────────────────────── */
hr{border-color:rgba(0,229,255,.12)!important;}

/* ── Select / radio ────────────────────────────────────────────────────── */
.stSelectbox > div > div {
  background: var(--card) !important;
  border-color: rgba(0,229,255,.25) !important;
  color: var(--text) !important;
}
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
        "uploaded_document": "",   # raw text from user-uploaded docs
        "reference_url":     "",   # company reference URL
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
You are a professional brand designer extracting poster content from real company data.
You have been given actual company documents, marketing research, ad copy, and campaign briefs.

Your job: read ALL the provided data carefully and extract REAL, SPECIFIC information.
Do NOT invent generic content. Use the actual company name, real product names, real differentiators,
real statistics (like "70% regression automation", "200+ scenarios"), real URLs, real taglines.

Output ONLY a single valid JSON object — no markdown, no backticks, nothing before { or after }.

{
  "company_name": "exact company name from the documents",
  "product_name": "exact product/service name, 2-5 words",
  "website": "company website URL from documents or empty string",
  "tagline": "real tagline or slogan from documents, OR create one from actual content, 6-10 words",
  "headline": "bold 2-5 word headline derived from the core value prop, ALL CAPS",
  "subheadline": "one compelling sentence (max 14 words) from actual messaging",
  "body_copy": "2-3 lines of real benefit copy from the documents, separated by \\n",
  "cta": "call-to-action text, 2-5 words (e.g. the actual URL or action)",
  "badge": "real badge like 'WORKSOFT PARTNER' or '#1 RATED' extracted from docs, or empty string",
  "accent_color": "#hexcode matching the company brand color (e.g. orange for Qualesce = #E8501A)",
  "bg_color": "#hexcode deep/rich background contrasting with accent",
  "style": "one of: tech | luxury | bold | minimal | vibrant",
  "bullet_points": [
    "real differentiator 1 with colon — e.g. 'Rapid Discovery: flows to assets in minutes'",
    "real differentiator 2 with colon — from actual key differentiators in docs",
    "real differentiator 3 with colon — from actual key differentiators in docs",
    "real differentiator 4 with colon — optional fourth point"
  ],
  "stats": [
    ["value", "label"],
    ["value", "label"],
    ["value", "label"],
    ["value", "label"]
  ],
  "applications": [
    "real application 1 from documents",
    "real application 2 from documents",
    "real application 3 from documents",
    "real application 4 from documents"
  ],
  "footer_text": "company website · tagline or contact info from documents"
}

CRITICAL RULES:
- company_name and product_name MUST come from the actual documents
- bullet_points MUST be real differentiators, not generic ones
- stats MUST be real numbers from the documents (look for percentages, counts, ratios)
- If documents mention specific numbers (70%, 200+, 65%), USE THEM in stats
- accent_color should reflect the company's actual brand (look for color clues in brand names, industry)
- Output raw JSON only — first char must be {, last must be }
"""

# ── Professional PDF Poster Generator ──────────────────────────────────────────

import textwrap as _tw

def _hc(h, fallback="#888888"):
    from reportlab.lib.colors import HexColor
    try:
        return HexColor(h if h.startswith("#") else "#" + h)
    except Exception:
        return HexColor(fallback)

def _make_poster_pdf(data: dict, output_path: str):
    """Render professional A4-landscape PDF — high-contrast, print-safe colours."""
    from reportlab.lib.pagesizes import landscape, A4
    from reportlab.pdfgen import canvas as _canvas
    from reportlab.lib.colors import white, black, HexColor

    W, H = landscape(A4)

    company  = data.get("company_name", data.get("product_name", "COMPANY"))
    website  = data.get("website", "")
    headline = data.get("headline", "AUTOMATE EVERYTHING").upper()
    tagline  = data.get("tagline", "")
    sub      = data.get("subheadline", "")
    body_raw = data.get("body_copy", "").replace("\\n", "\n")
    cta_text = data.get("cta", "LEARN MORE").upper()
    badge    = data.get("badge", "")
    bullets  = data.get("bullet_points", [])
    stats    = data.get("stats", [])
    apps     = data.get("applications", [])
    footer   = data.get("footer_text", website or f"www.{company.lower().replace(' ','')}.com")

    # ── Colour palette — ALL high contrast, WCAG AA or better ────────────────
    accent_col  = _hc(data.get("accent_color", "#E8501A"))
    bg_col      = _hc(data.get("bg_color", "#0F172A"))     # deep navy-black left panel
    # Right panel: white background so all dark text pops
    right_bg    = white
    # Cards: crisp white with strong border
    card_bg     = HexColor("#FFFFFF")
    card_border = HexColor("#CBD5E1")
    # Text on dark (left panel)
    txt_white   = white                                     # headlines
    txt_pale    = HexColor("#E2E8F0")                       # tagline, subheadline
    txt_muted_l = HexColor("#CBD5E1")                       # body copy on dark
    # Text on light (right panel)
    txt_dark    = HexColor("#0F172A")                       # card titles — very dark
    txt_body    = HexColor("#1E293B")                       # body text on white cards
    txt_sub     = HexColor("#334155")                       # secondary body on white
    # Section headers on white
    section_hdr = HexColor("#0F172A")
    # Stats bar: darkest navy for max contrast with white/accent text
    stats_bg    = HexColor("#0A1628")
    stats_val   = accent_col                                # big number — accent on dark
    stats_lbl   = HexColor("#E2E8F0")                       # label — near-white on dark
    # Apps section
    apps_hdr    = HexColor("#1E40AF")                       # strong blue header
    apps_txt    = HexColor("#1E293B")                       # dark text on white
    # Accent colours for bullet card left bars (all vibrant, visible on white)
    b_colors    = [accent_col, HexColor("#0369A1"), HexColor("#16A34A"),
                   HexColor("#7C3AED"), HexColor("#D97706")]
    # Footer
    footer_col  = HexColor("#64748B")
    copyright_c = HexColor("#94A3B8")

    c = _canvas.Canvas(output_path, pagesize=landscape(A4))
    c.setTitle(f"{company} — Campaign Poster")
    c.setAuthor("Campaign Studio")

    LEFT_W  = W * 0.395
    STATS_H = 82

    # ── BACKGROUND ──────────────────────────────────────────────────────────
    # Right panel: clean white
    c.setFillColor(right_bg); c.rect(0, 0, W, H, fill=1, stroke=0)
    # Left panel: deep bg_col
    c.setFillColor(bg_col);   c.rect(0, 0, LEFT_W, H, fill=1, stroke=0)

    # Subtle geometric on left — slightly lighter shade, not invisible
    c.saveState()
    c.setFillColor(white); c.setFillAlpha(0.06)
    p = c.beginPath(); p.moveTo(0, H*0.52); p.lineTo(LEFT_W*0.92, H); p.lineTo(0, H); p.close()
    c.drawPath(p, fill=1, stroke=0); c.restoreState()

    c.saveState()
    c.setFillColor(accent_col); c.setFillAlpha(0.15)
    p = c.beginPath(); p.moveTo(0,0); p.lineTo(LEFT_W*0.6,0); p.lineTo(0,H*0.26); p.close()
    c.drawPath(p, fill=1, stroke=0); c.restoreState()

    # Concentric circles — decorative, visible
    c.saveState()
    c.setStrokeColor(accent_col); c.setStrokeAlpha(0.12); c.setLineWidth(1)
    for i in range(6): c.circle(W-60, H-60, 22+i*24, fill=0, stroke=1)
    c.restoreState()

    # Top accent stripe (solid, bold)
    c.setFillColor(accent_col); c.rect(0, H-6, W, 6, fill=1, stroke=0)

    # Outer border — accent colour, visible
    c.setStrokeColor(accent_col); c.setLineWidth(1.5)
    c.rect(3, 3, W-6, H-9, fill=0, stroke=1)

    # ── LEFT PANEL ───────────────────────────────────────────────────────────
    lx  = 32
    lrx = LEFT_W - 24
    ly  = H - 6

    # Brand name — accent, bold, large enough to read
    c.setFillColor(accent_col); c.setFont("Helvetica-Bold", 12)
    c.drawString(lx, ly - 26, company.upper())
    c.setStrokeColor(accent_col); c.setLineWidth(2)
    c.line(lx, ly - 32, lrx, ly - 32)

    # Headline — pure white, max size
    hl_sz = 36 if len(headline) > 18 else 42
    c.setFillColor(txt_white); c.setFont("Helvetica-Bold", hl_sz)
    hl_chars = max(8, int((LEFT_W - lx - 24) / (hl_sz * 0.58)))
    hl_lines = _tw.wrap(headline, hl_chars) or [headline]
    hl_y = ly - 78
    for hl in hl_lines[:3]:
        c.drawString(lx, hl_y, hl); hl_y -= hl_sz + 5

    # Tagline — #E2E8F0 (near-white), clearly readable on dark
    c.setFillColor(txt_pale); c.setFont("Helvetica", 11.5)
    tg_chars = max(10, int((LEFT_W - lx - 24) / 5.8))
    for tl in _tw.wrap(tagline, tg_chars)[:2]:
        c.drawString(lx, hl_y - 4, tl); hl_y -= 16

    # Divider — slightly visible on dark bg
    hl_y -= 10
    c.setStrokeColor(HexColor("#334155")); c.setLineWidth(1)
    c.line(lx, hl_y, lrx, hl_y); hl_y -= 16

    # Subheadline — white italic, clearly visible
    if sub:
        c.setFillColor(txt_white); c.setFont("Helvetica-BoldOblique", 10)
        for sl in _tw.wrap(sub, max(10, int((LEFT_W-lx-24)/5.1)))[:2]:
            c.drawString(lx, hl_y, sl); hl_y -= 15
        hl_y -= 5

    # Body copy — #CBD5E1 (light grey-white), clearly legible on dark bg
    if body_raw.strip():
        c.setFillColor(txt_muted_l); c.setFont("Helvetica", 9)
        bc_chars = max(10, int((LEFT_W - lx - 24) / 4.65))
        for para in body_raw.split("\n")[:3]:
            for bl in _tw.wrap(para.strip(), bc_chars)[:2]:
                if hl_y < 118: break
                c.drawString(lx, hl_y, bl); hl_y -= 13

    # CTA button — accent fill, WHITE text (max contrast)
    btn_y = 70; btn_w = lrx - lx; btn_h = 30
    c.setFillColor(accent_col); c.roundRect(lx, btn_y, btn_w, btn_h, 5, fill=1, stroke=0)
    # White text on accent button — always readable
    c.setFillColor(white); c.setFont("Helvetica-Bold", 10)
    cw = c.stringWidth(cta_text, "Helvetica-Bold", 10)
    c.drawString(lx + (btn_w - cw)/2, btn_y + 10, cta_text)

    # Badge — yellow bg, black text — high contrast
    if badge:
        bw = c.stringWidth(badge.upper(), "Helvetica-Bold", 8) + 18
        c.setFillColor(HexColor("#FCD34D"))
        c.roundRect(lx, btn_y + btn_h + 9, bw, 18, 4, fill=1, stroke=0)
        c.setFillColor(HexColor("#1A1A1A")); c.setFont("Helvetica-Bold", 8)
        c.drawString(lx + 9, btn_y + btn_h + 14, badge.upper())

    # Footer — lighter grey, readable on dark
    c.setFillColor(footer_col); c.setFont("Helvetica", 7.5)
    c.drawString(lx, 28, footer[:52])
    c.setFillColor(copyright_c); c.setFont("Helvetica", 7)
    c.drawString(lx, 17, "© Campaign Studio — All Rights Reserved")

    # ── RIGHT PANEL ──────────────────────────────────────────────────────────
    rx  = LEFT_W + 28
    rx2 = W - 24
    rw  = rx2 - rx

    # Section header — very dark on white bg
    kd_y = H - 6 - 22
    c.setFillColor(section_hdr); c.setFont("Helvetica-Bold", 8.5)
    c.drawString(rx, kd_y, "KEY DIFFERENTIATORS")
    c.setStrokeColor(accent_col); c.setLineWidth(2.5)
    c.line(rx, kd_y - 5, rx + 175, kd_y - 5)

    # Bullet cards — white bg, strong dark text, vivid left bar
    b_y    = kd_y - 22
    icons  = ["▶", "◆", "●", "★", "■"]
    for i, bullet in enumerate(bullets[:5]):
        bc        = b_colors[i % len(b_colors)]
        bchars    = max(10, int(rw / 5.0) - 3)
        has_colon = ":" in bullet
        if has_colon:
            title, rest = bullet.split(":", 1)
            rest_lines  = _tw.wrap(rest.strip(), bchars)[:2]
            card_h = 16 + len(rest_lines) * 12 + 10
        else:
            blines = _tw.wrap(bullet, bchars)
            card_h = 16 + (len(blines) - 1) * 12 + 10
        if b_y - card_h < STATS_H + 58: break

        # Card: white fill, light grey border — stands out on white page
        c.setFillColor(card_bg)
        c.roundRect(rx, b_y - card_h, rw, card_h, 5, fill=1, stroke=0)
        c.setStrokeColor(card_border); c.setLineWidth(0.8)
        c.roundRect(rx, b_y - card_h, rw, card_h, 5, fill=0, stroke=1)
        # Vivid left accent bar
        c.setFillColor(bc); c.rect(rx, b_y - card_h, 4, card_h, fill=1, stroke=0)
        # Icon in accent colour
        c.setFillColor(bc); c.setFont("Helvetica-Bold", 9)
        c.drawString(rx + 10, b_y - 14, icons[i % len(icons)])

        text_x = rx + 24
        if has_colon:
            # Bold dark title
            c.setFillColor(txt_dark); c.setFont("Helvetica-Bold", 8.5)
            c.drawString(text_x, b_y - 12, title.strip() + ":")
            # Darker body text — #1E293B not grey
            c.setFillColor(txt_body); c.setFont("Helvetica", 8.5)
            ry2 = b_y - 25
            for rl in _tw.wrap(rest.strip(), bchars)[:2]:
                c.drawString(text_x, ry2, rl); ry2 -= 12
        else:
            c.setFillColor(txt_body); c.setFont("Helvetica", 8.5)
            ty = b_y - 12
            for bl in _tw.wrap(bullet, bchars)[:2]:
                c.drawString(text_x, ty, bl); ty -= 12
        b_y -= card_h + 6

    # Applications section — strong blue header, dark body text
    apps_top = b_y - 10
    if apps_top > STATS_H + 58 and apps:
        c.setFillColor(apps_hdr); c.setFont("Helvetica-Bold", 8.5)
        c.drawString(rx, apps_top, "COMMON BUSINESS APPLICATIONS")
        c.setStrokeColor(apps_hdr); c.setLineWidth(2)
        c.line(rx, apps_top - 5, rx + 215, apps_top - 5)
        app_y = apps_top - 20
        for app in apps[:4]:
            if app_y < STATS_H + 12: break
            # Solid filled circle bullet
            c.setFillColor(HexColor("#0369A1"))
            c.circle(rx + 6, app_y + 3.5, 3.5, fill=1, stroke=0)
            c.setFillColor(apps_txt); c.setFont("Helvetica", 8.5)
            for al in _tw.wrap(app, max(10, int(rw / 4.8)))[:1]:
                c.drawString(rx + 16, app_y, al)
            app_y -= 16

    # ── STATS BAR ────────────────────────────────────────────────────────────
    # Deep navy bg so accent and white labels pop
    c.setFillColor(stats_bg); c.rect(LEFT_W, 0, W - LEFT_W, STATS_H, fill=1, stroke=0)
    # Bold accent rule above stats
    c.setFillColor(accent_col); c.rect(LEFT_W, STATS_H - 2, W - LEFT_W, 3, fill=1, stroke=0)

    if not stats or len(stats) < 2:
        stats = [["70%","Regression Automation"],["200+","Automated Scenarios"],
                 ["65%","Scenario Reuse"],["4×","Faster Releases"]]
    display_stats = stats[:4]
    sw = (W - LEFT_W) / max(len(display_stats), 1)
    for i, stat in enumerate(display_stats):
        val = str(stat[0]) if len(stat) > 0 else ""
        lbl = str(stat[1]) if len(stat) > 1 else ""
        sx  = LEFT_W + i * sw + sw / 2
        # Big accent-coloured number
        c.setFillColor(stats_val); c.setFont("Helvetica-Bold", 22)
        vw = c.stringWidth(val, "Helvetica-Bold", 22)
        c.drawString(sx - vw/2, STATS_H - 36, val)
        # White label — not pale blue
        c.setFillColor(stats_lbl); c.setFont("Helvetica", 8)
        lw = c.stringWidth(lbl, "Helvetica", 8)
        c.drawString(sx - lw/2, STATS_H - 50, lbl)
        if i < len(display_stats) - 1:
            c.setStrokeColor(HexColor("#1E3A5F")); c.setLineWidth(0.8)
            c.line(LEFT_W + (i+1)*sw, 10, LEFT_W + (i+1)*sw, STATS_H - 10)

    # Panel divider — visible rule between left and right
    c.setStrokeColor(accent_col); c.setLineWidth(2)
    c.line(LEFT_W, 0, LEFT_W, H)

    c.save()


def generate_poster_pdf(user_prompt: str, output_path: str) -> tuple:
    """
    1. Send full company context (docs + URL + research + brief) to Gemini
    2. Extract real company-specific JSON
    3. Render professional PDF
    Returns (poster_data_dict, error_string)
    """
    ctx       = build_campaign_context()
    topic     = st.session_state.get("topic", "")
    ref_url   = st.session_state.get("reference_url", "")

    user_text = (
        f"Campaign topic: {topic}\n"
        + (f"Company website: {ref_url}\n" if ref_url else "")
        + f"\nUser poster request: {user_prompt}\n\n"
        f"=== FULL COMPANY DATA (use this as your PRIMARY source) ===\n"
        f"{ctx[:5000]}\n\n"
        "Read all of the above carefully. Extract REAL company name, REAL differentiators, "
        "REAL stats, REAL URLs. Output ONLY the JSON object — nothing else."
    )
    raw   = _gemini_call(POSTER_SYSTEM_PROMPT, user_text, max_tokens=2048, temperature=0.4)
    clean = re.sub(r"```[a-z]*\n?", "", raw.strip())
    clean = re.sub(r"```", "", clean).strip()
    m     = re.search(r"\{[\s\S]+\}", clean)
    if m:
        clean = m.group(0)
    try:
        poster_data = _json_mod.loads(clean)
    except Exception as ex:
        return None, f"Could not parse poster JSON ({ex}):\n{raw[:500]}"

    # Ensure stats are in correct format [[val, label], ...]
    raw_stats = poster_data.get("stats", [])
    if raw_stats and isinstance(raw_stats[0], dict):
        poster_data["stats"] = [[s.get("value",""), s.get("label","")] for s in raw_stats]

    try:
        _make_poster_pdf(poster_data, output_path)
        return poster_data, ""
    except Exception as ex:
        import traceback
        return None, f"PDF render error: {ex}\n{traceback.format_exc()[-600:]}"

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
    <div style='background:rgba(0,229,255,.07);border:1px solid rgba(0,229,255,.28);
    border-radius:12px;padding:18px 22px;margin-bottom:20px;'>
      <div style='font-size:14px;color:#f0f4ff;font-weight:800;margin-bottom:10px;letter-spacing:.01em;'>
        💬 Generate content or design a campaign poster
      </div>
      <div style='font-size:12px;color:#c8d4e8;font-family:JetBrains Mono,monospace;line-height:2.2;'>
        <span style='color:#00e5ff;font-weight:700;'>🎨 Poster</span>&nbsp;&nbsp;→&nbsp;&nbsp;"Generate a campaign poster" &middot; "Design a banner for this product"<br>
        <span style='color:#a78bfa;font-weight:700;'>✍️ Content</span>&nbsp;&nbsp;→&nbsp;&nbsp;"Write a LinkedIn post" &middot; "Draft an email campaign" &middot; "Create SMS blast"<br>
        <span style='color:#34d399;font-weight:700;'>🔍 Analysis</span>&nbsp;&nbsp;→&nbsp;&nbsp;"Summarise value props" &middot; "Who is our target audience?"
      </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Message history ───────────────────────────────────────────────────────
    for i, msg in enumerate(st.session_state.chat_messages):
        if msg["role"] == "user":
            st.markdown(
                f"<div style='background:#1a2540;border:1px solid rgba(0,229,255,.20);"
                f"border-radius:10px;padding:13px 18px;margin-bottom:12px;'>"
                f"<div style='font-size:9px;color:#00e5ff;font-family:JetBrains Mono,monospace;"
                f"letter-spacing:.18em;text-transform:uppercase;margin-bottom:6px;font-weight:700;'>You</div>"
                f"<div style='font-size:14px;color:#f0f4ff;line-height:1.6;'>{msg['content']}</div>"
                f"</div>",
                unsafe_allow_html=True,
            )
        elif msg.get("type") == "poster":
            # ── Poster card ────────────────────────────────────────────────
            d = msg.get("poster_data", {})
            accent_disp = d.get("accent_color", "#E8501A")
            st.markdown(
                "<div style='background:rgba(0,229,255,.025);border:1px solid rgba(0,229,255,.20);"
                "border-radius:14px;padding:18px 22px;margin-bottom:12px;'>",
                unsafe_allow_html=True,
            )
            st.markdown(
                "<div style='font-size:9.5px;color:#00e5ff;font-family:JetBrains Mono,monospace;"
                "letter-spacing:.14em;text-transform:uppercase;margin-bottom:14px;'>"
                "🎨 Campaign Poster — Professional PDF</div>",
                unsafe_allow_html=True,
            )
            # Preview card showing real extracted content
            st.markdown(
                f"<div style='background:#0d1520;border-left:4px solid {accent_disp};"
                f"border-radius:8px;padding:16px 20px;margin-bottom:14px;'>"
                f"<div style='font-size:11px;color:#4a5568;font-family:JetBrains Mono,monospace;"
                f"text-transform:uppercase;letter-spacing:.1em;margin-bottom:6px;'>"
                f"{d.get('company_name','')} · {d.get('style','').upper()} style</div>"
                f"<div style='font-size:22px;font-weight:900;color:#e2eaf5;letter-spacing:1px;"
                f"margin-bottom:6px;'>{d.get('headline','')}</div>"
                f"<div style='font-size:13px;color:{accent_disp};font-weight:600;"
                f"margin-bottom:6px;'>{d.get('subheadline','')}</div>"
                f"<div style='font-size:11.5px;color:#718096;font-style:italic;"
                f"margin-bottom:12px;'>\"{d.get('tagline','')}\"</div>"
                + "".join(
                    f"<div style='font-size:11px;color:#a0aec0;margin-bottom:3px;'>"
                    f"<span style='color:{accent_disp};margin-right:6px;'>▶</span>{b}</div>"
                    for b in d.get("bullet_points", [])[:4]
                )
                + f"<div style='margin-top:12px;'>"
                f"<span style='background:{accent_disp};color:#000;font-size:10px;"
                f"font-weight:700;padding:5px 14px;border-radius:4px;"
                f"letter-spacing:1px;'>{d.get('cta','').upper()}</span>"
                + (f"&nbsp;&nbsp;<span style='background:#F6E05E;color:#000;font-size:9px;"
                   f"font-weight:700;padding:3px 10px;border-radius:10px;"
                   f"letter-spacing:1px;'>{d.get('badge','').upper()}</span>"
                   if d.get("badge") else "")
                + "</div></div>",
                unsafe_allow_html=True,
            )
            if msg.get("meta"):
                st.markdown(
                    f"<div style='font-size:11.5px;color:#4a5568;"
                    f"font-family:JetBrains Mono,monospace;margin-bottom:10px;'>{msg['meta']}</div>",
                    unsafe_allow_html=True,
                )
            if msg.get("poster_pdf_bytes"):
                slug = st.session_state.topic[:20].replace(" ", "_")
                st.download_button(
                    "⬇ Download Poster PDF (A4 Landscape — Print Ready)",
                    data=msg["poster_pdf_bytes"],
                    file_name=f"campaign_poster_{slug}.pdf",
                    mime="application/pdf",
                    key=f"dl_poster_pdf_{i}",
                )
            st.markdown("</div>", unsafe_allow_html=True)

        else:
            # Regular text / content message
            st.markdown(
                "<div style='background:rgba(167,139,250,.08);border:1px solid rgba(167,139,250,.28);"
                "border-radius:10px;padding:16px 20px;margin-bottom:12px;'>",
                unsafe_allow_html=True,
            )
            st.markdown(
                "<div style='font-size:9px;color:#a78bfa;font-family:JetBrains Mono,monospace;"
                "letter-spacing:.18em;text-transform:uppercase;margin-bottom:10px;font-weight:700;'>"
                "✦ Assistant</div>",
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
                with st.spinner("🎨 Generating company-specific PDF poster from your campaign data…"):
                    import tempfile, os as _os2
                    _tmp_pdf = tempfile.mktemp(suffix=".pdf")
                    poster_data, err = generate_poster_pdf(q, _tmp_pdf)
                if err or not poster_data:
                    st.session_state.chat_messages.append({
                        "role": "assistant", "type": "text",
                        "content": f"⚠️ Poster generation failed. {err}",
                    })
                else:
                    with open(_tmp_pdf, "rb") as _f:
                        _pdf_bytes = _f.read()
                    try:
                        _os2.remove(_tmp_pdf)
                    except Exception:
                        pass
                    _co = poster_data.get("company_name", poster_data.get("product_name",""))
                    st.session_state.chat_messages.append({
                        "role": "assistant",
                        "type": "poster",
                        "poster_data": poster_data,
                        "poster_pdf_bytes": _pdf_bytes,
                        "meta": (
                            f"<b>{_co}</b> &nbsp;·&nbsp; "
                            f"Style: {poster_data.get('style','').upper()} &nbsp;·&nbsp; "
                            f"Accent: {poster_data.get('accent_color','')} &nbsp;·&nbsp; "
                            f"A4 Landscape · Print-ready PDF"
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
    Generate a complete, data-driven campaign brief — powered by real-time market research,
    AI-driven messaging strategy, ad copy, and a professional downloadable poster.
  </p>
</div>""", unsafe_allow_html=True)

_, _, _, adk_err = load_adk()
if adk_err:
    st.error(f"⚠️ ADK not available: {adk_err}\n\nRun: `pip install google-adk`")

st.markdown("<div class='stag'>01 — Campaign Input</div>", unsafe_allow_html=True)
st.markdown("<div style='height:4px'></div>", unsafe_allow_html=True)

# ── Optional context: document upload + reference URL (outside form) ───────────
st.markdown(
    "<div class='ctx-label'>Optional Context</div>",
    unsafe_allow_html=True,
)
st.markdown("<div class='ctx-box'>", unsafe_allow_html=True)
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

st.markdown("</div>", unsafe_allow_html=True)
st.markdown("<div style='height:10px'></div>", unsafe_allow_html=True)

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
    # Parse uploaded_document and reference_url from enriched payload for poster use
    import json as _json_parse
    _uploaded_doc_for_poster = ""
    _ref_url_for_poster = ""
    try:
        _parsed = _json_parse.loads(topic_val)
        _uploaded_doc_for_poster = _parsed.get("uploaded_document", "")
        _ref_url_for_poster      = _parsed.get("reference_url", "")
    except Exception:
        pass
    st.session_state.update(
        topic=_display, pipeline_step=1, brief_ready=False,
        final_brief="", step_outputs={}, analytics={}, chat_messages=[],
        uploaded_document=_uploaded_doc_for_poster,
        reference_url=_ref_url_for_poster)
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
