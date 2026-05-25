import os

try:
    from dotenv import load_dotenv
    load_dotenv()

    MODEL_NAME = os.environ.get(
        "GOOGLE_GENAI_MODEL",
        "gemini-2.5-flash"
    )

except ImportError:
    print("Warning: python-dotenv not installed.")
    MODEL_NAME = "gemini-2.5-flash"

from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.tools import google_search

from marketing_campaign_agent.instructions import (
    MARKET_RESEARCH_INSTRUCTION,
    MESSAGING_STRATEGIST_INSTRUCTION,
    AD_COPY_WRITER_INSTRUCTION,
    FORMATTER_INSTRUCTION
)

# ---------------------------------------------------
# Agent 1: Market Researcher
# ---------------------------------------------------

market_research_agent = LlmAgent(
    name="MarketResearcher",
    model=MODEL_NAME,
    instruction=MARKET_RESEARCH_INSTRUCTION,
    tools=[google_search],
    output_key="market_research_summary"
)

# ---------------------------------------------------
# Agent 2: Messaging Strategist
# ---------------------------------------------------

messaging_strategist_agent = LlmAgent(
    name="MessagingStrategist",
    model=MODEL_NAME,
    instruction=MESSAGING_STRATEGIST_INSTRUCTION,
    output_key="key_messaging"
)

# ---------------------------------------------------
# Agent 3: Ad Copy Writer
# ---------------------------------------------------

ad_copy_writer_agent = LlmAgent(
    name="AdCopyWriter",
    model=MODEL_NAME,
    instruction=AD_COPY_WRITER_INSTRUCTION,
    output_key="ad_copy_variations"
)

# ---------------------------------------------------
# Agent 4: Campaign Formatter
# ---------------------------------------------------

formatter_agent = LlmAgent(
    name="CampaignBriefFormatter",
    model=MODEL_NAME,
    instruction=FORMATTER_INSTRUCTION,
    output_key="final_campaign_brief"
)

# ---------------------------------------------------
# Sequential Workflow Agent
# ---------------------------------------------------

campaign_workflow = SequentialAgent(
    name="CampaignWorkflow",
    sub_agents=[
        market_research_agent,
        messaging_strategist_agent,
        ad_copy_writer_agent,
        formatter_agent,
    ]
)

# ---------------------------------------------------
# Root Conversational Agent
# ---------------------------------------------------

root_agent = LlmAgent(
    name="MarketingCampaignAssistant",
    model=MODEL_NAME,
    instruction="""
You are a helpful AI Marketing Campaign Assistant.

Your FIRST responsibility is to ask the user:

'What topic or product would you like to create a marketing campaign for?'

Rules:
- If the user has NOT provided a campaign topic,
  ONLY ask for the topic.
- Do NOT generate campaign content immediately.
- Do NOT perform research without a topic.

The user's message may be structured as JSON containing:
{
  "topic": "the campaign topic",
  "uploaded_document": "extracted text from an uploaded file (optional)",
  "reference_url": "a company or product URL (optional)"
}

If you receive a JSON-structured message, extract the topic and:
- Store uploaded_document in state['uploaded_document'] if present.
- Store reference_url in state['reference_url'] if present.
- Use the topic as the campaign subject.

Once the user provides a valid topic or product idea,
delegate the task to the CampaignWorkflow agent.
""",
    sub_agents=[campaign_workflow]
)
