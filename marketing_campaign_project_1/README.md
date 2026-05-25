# Campaign Studio — Streamlit Frontend for Marketing Campaign ADK Agent

A sleek, production-grade Streamlit UI for the **Marketing Campaign Agent** built with Google ADK.

## Project Structure

```
marketing_campaign_project/
├── app.py                          # Streamlit frontend
├── requirements.txt
├── .env.example                    # Copy to .env and fill in keys
└── marketing_campaign_agent/
    ├── __init__.py
    ├── agent.py                    # ADK agents (SequentialAgent pipeline)
    └── instructions.py             # Prompt instructions for each agent
```

## Setup

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure environment

```bash
cp .env.example .env
# Edit .env and add your API keys
```

Your `.env` needs at minimum:

```
GOOGLE_GENAI_API_KEY=your_key_here
```

### 3. Run the app

```bash
streamlit run app.py
```

The app opens at **http://localhost:8501**

## How It Works

1. Enter your product/topic in the input box and click **⚡ Generate**
2. The sidebar tracks the 5-agent pipeline in real time:
   - 🔍 Market Researcher — web search + market analysis
   - 💡 Messaging Strategist — value props & positioning
   - ✍️ Ad Copy Writer — multi-channel copy variations
   - 🎨 Visual Suggester — creative visual concepts
   - 📄 Campaign Brief Formatter — final assembled Markdown brief
3. Each agent's output is viewable in expandable sections
4. Download the final brief as `.md` or `.txt`

## Notes

- The app uses `asyncio.new_event_loop()` to run the async ADK runner inside Streamlit's sync context.
- Session state persists the pipeline step and outputs so refreshes don't lose work.
- Click **🔄 New Campaign** in the sidebar to reset everything.
