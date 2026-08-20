import os
import asyncio
import streamlit as st

from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.teams import RoundRobinGroupChat
from autogen_agentchat.conditions import MaxMessageTermination
from autogen_ext.models.openai import OpenAIChatCompletionClient

# Page configuration MUST be the first Streamlit command
st.set_page_config(
    page_title="SEO Multi-Agent System",
    page_icon="⚡",
    layout="wide"
)

# Paste your OpenAI API key directly here or use environment variable OPENAI_API_KEY
API_KEY = "Enter your OPENAI_API_KEY"

# Custom CSS styling for background, contrast, typography, and card containers
st.markdown("""
<style>
    /* Main Background with smooth gradient */
    .stApp {
        background: linear-gradient(135deg, #0f172a 0%, #1e293b 50%, #0f172a 100%);
        color: #f8fafc;
        font-family: 'Inter', sans-serif;
    }

    /* Main Title Styling */
    .main-header {
        font-size: 2.25rem;
        font-weight: 800;
        background: linear-gradient(90deg, #38bdf8, #818cf8);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }

    .sub-header {
        color: #94a3b8;
        font-size: 1rem;
        margin-bottom: 2rem;
    }

    /* Input Labels */
    .stTextInput > label, .stSelectbox > label {
        color: #e2e8f0 !important;
        font-weight: 600 !important;
        font-size: 0.95rem !important;
    }

    /* Input Fields Styling */
    .stTextInput input, .stSelectbox select {
        background-color: #334155 !important;
        color: #ffffff !important;
        border: 1px solid #475569 !important;
        border-radius: 8px !important;
    }

    .stTextInput input:focus, .stSelectbox select:focus {
        border-color: #38bdf8 !important;
        box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.2) !important;
    }

    /* Generate Button Styling */
    div.stButton > button {
        width: 100%;
        background: linear-gradient(90deg, #0284c7 0%, #2563eb 100%);
        color: #ffffff !important;
        font-weight: 700;
        font-size: 1rem;
        border: none;
        border-radius: 8px;
        padding: 0.6rem 1rem;
        transition: all 0.3s ease;
        box-shadow: 0 4px 12px rgba(2, 132, 199, 0.3);
    }

    div.stButton > button:hover {
        background: linear-gradient(90deg, #0369a1 0%, #1d4ed8 100%);
        box-shadow: 0 6px 16px rgba(2, 132, 199, 0.5);
        transform: translateY(-1px);
    }

    /* Expanders / Cards Styling */
    .stExpander {
        background-color: #1e293b !important;
        border: 1px solid #334155 !important;
        border-radius: 10px !important;
        margin-bottom: 1rem !important;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.3);
    }

    .stExpander summary {
        color: #38bdf8 !important;
        font-weight: 600 !important;
        font-size: 1.05rem !important;
    }

    .stExpander [data-testid="stMarkdownContainer"] {
        color: #f1f5f9 !important;
        line-height: 1.6;
    }
</style>
""", unsafe_allow_html=True)

# Application Header
st.markdown('<div class="main-header">SEO Multi-Agent System</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">Powered by AutoGen Framework & OpenAI</div>', unsafe_allow_html=True)

# Form Inputs Layout
col1, col2 = st.columns(2)
with col1:
    topic = st.text_input("Enter Topic / Keyword", placeholder="e.g., AI agents for business automation")
with col2:
    target_audience = st.text_input("Target Audience", placeholder="e.g., Business owners, developers, students")

content_type = st.selectbox(
    "Content Format",
    ["Blog post", "LinkedIn post", "YouTube script", "Instagram carousel content"]
)


async def run_seo_agents(topic: str, target_audience: str, content_type: str, api_key: str):
    model_client = OpenAIChatCompletionClient(
        model="gpt-4o-mini",
        api_key=api_key
    )

    research_agent = AssistantAgent(
        name="Research_Agent",
        model_client=model_client,
        system_message=f"""
You are a SEO research agent.
User topic: {topic}

Your job:
1. Research the topic.
2. Find trending angles inside this topic.
3. Identify audience pain points.
4. Suggest primary keyword, secondary keywords, and long-tail keywords.
5. Give 3 strong content angles.

Output should be clear and structured.
"""
    )

    writer_agent = AssistantAgent(
        name="Content_Writer_Agent",
        model_client=model_client,
        system_message=f"""
You are a professional content writer.

Based on the Research Agent's output, write a complete {content_type}.
Target audience: {target_audience}

Make the content:
- Simple
- Engaging
- Practical
- Easy to understand
- Conversion-focused

Include headline, intro, body, and conclusion.
"""
    )

    seo_agent = AssistantAgent(
        name="SEO_Optimizer_Agent",
        model_client=model_client,
        system_message="""
You are an SEO optimization expert.

Your job:
1. Improve title for SEO.
2. Add meta title.
3. Add meta description.
4. Improve keyword placement naturally.
5. Add proper headings.
6. Suggest slug.
7. Add FAQ section.
8. Avoid keyword stuffing.

Return the improved SEO version.
"""
    )

    termination = MaxMessageTermination(max_messages=4)

    team = RoundRobinGroupChat(
        [research_agent, writer_agent, seo_agent],
        termination_condition=termination
    )

    prompt = f"Topic: {topic}, Target Audience: {target_audience}, Content Type: {content_type}"
    
    outputs = {}
    async for message in team.run_stream(task=prompt):
        if hasattr(message, "source") and hasattr(message, "content"):
            outputs[message.source] = message.content

    return outputs


st.markdown("<br>", unsafe_allow_html=True)

if st.button("Generate SEO Content"):
    # Resolves API key directly from code variable or system env
    resolved_api_key = API_KEY if API_KEY and API_KEY != "sk-proj-YOUR_ACTUAL_OPENAI_API_KEY_HERE" else os.getenv("OPENAI_API_KEY")

    if not resolved_api_key:
        st.error("Please insert your OpenAI API key into the `API_KEY` variable in the script or set the `OPENAI_API_KEY` environment variable.")
        st.stop()
        
    if not topic.strip():
        st.warning("Please enter a valid topic.")
        st.stop()

    with st.spinner("Agents are analyzing, writing, and optimizing your content..."):
        try:
            try:
                loop = asyncio.get_running_loop()
            except RuntimeError:
                loop = None

            if loop and loop.is_running():
                import nest_asyncio
                nest_asyncio.apply()
                results = asyncio.run(run_seo_agents(topic, target_audience, content_type, resolved_api_key))
            else:
                results = asyncio.run(run_seo_agents(topic, target_audience, content_type, resolved_api_key))

            st.success("Content pipeline executed successfully!")

            with st.expander("🔍 Research Agent Output", expanded=False):
                st.markdown(results.get("Research_Agent", "No output generated."))

            with st.expander("✍️ Content Writer Agent Output", expanded=False):
                st.markdown(results.get("Content_Writer_Agent", "No output generated."))

            with st.expander("⚡ SEO Optimizer Agent Output", expanded=True):
                st.markdown(results.get("SEO_Optimizer_Agent", "No output generated."))

        except Exception as e:
            st.error(f"Error executing pipeline: {str(e)}")