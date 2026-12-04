
import os
import streamlit as st

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI LinkedIn Post Generator",
    page_icon="💼",
    layout="centered"
)


# ==========================================
# 2. LOAD ENVIRONMENT VARIABLES
# ==========================================

load_dotenv()

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("Gemini API Key not found! Check your .env file.")
    st.stop()


# ==========================================
# 3. INITIALIZE GEMINI LLM
# ==========================================

@st.cache_resource
def initialize_llm():

    return ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        temperature=0.7,
        google_api_key=api_key
    )



def extract_text(response):
    content = response.content

    if isinstance(content, str):
        return content

    if isinstance(content, list):
        text_parts = []

        for block in content:
            if isinstance(block, dict):
                if block.get("type") == "text":
                    text_parts.append(block["text"])

            elif isinstance(block, str):
                text_parts.append(block)

        return "\n".join(text_parts)

    return str(content)



llm = initialize_llm()


# ==========================================
# 4. TECH WRITER TOOL
# ==========================================

@tool
def tech_writer_tool(topic: str, language: str) -> str:
    """Generate professional LinkedIn posts about technology topics."""

    prompt = f"""
    You are a professional technology LinkedIn writer.

    Topic: {topic}
    Language: {language}

    Requirements:
    - Write 2 to 4 short paragraphs.
    - Use a professional and engaging tone.
    - Explain the topic clearly.
    - Make the post informative.
    - End with a thoughtful question or call-to-action.
    - Use only the selected language.
    """

    response = llm.invoke(prompt)

    return extract_text(response)


# ==========================================
# 5. GENERAL WRITER TOOL
# ==========================================

@tool
def general_writer_tool(topic: str, language: str) -> str:
    """Generate professional LinkedIn posts about general topics."""

    prompt = f"""
    You are a professional LinkedIn content writer.

    Topic: {topic}
    Language: {language}

    Requirements:
    - Write 2 to 4 short paragraphs.
    - Use a professional and engaging tone.
    - Make the content meaningful and informative.
    - End with a thoughtful question or call-to-action.
    - Use only the selected language.
    """

    response = llm.invoke(prompt)

    return extract_text(response)


# ==========================================
# 6. CREATE ROUTER AGENT
# ==========================================

tools = [
    tech_writer_tool,
    general_writer_tool
]

router_llm = llm.bind_tools(tools)


# ==========================================
# 7. LINKEDIN AI AGENT
# ==========================================

def linkedin_agent(topic, language):

    messages = [
        (
            "system",
            """
            You are an intelligent LinkedIn post routing agent.

            Analyze the user's topic and select exactly ONE tool.

            Routing rules:

            - Technology topics:
              AI, Machine Learning, Deep Learning,
              Python, Programming, Data Science,
              Software, Cybersecurity, etc.

              Use tech_writer_tool.

            - Non-technology topics:
              Education, Career, Leadership,
              Productivity, Business, Motivation,
              Lifestyle, Communication, etc.

              Use general_writer_tool.

            Always call the appropriate tool.
            Do not write the LinkedIn post yourself.
            """
        ),
        (
            "human",
            f"""
            Topic: {topic}
            Language: {language}

            Select the correct writer tool.
            """
        )
    ]

    # Router selects a tool
    response = router_llm.invoke(messages)

    if not response.tool_calls:
        raise ValueError("No writer tool was selected by the router.")

    # Get selected tool
    tool_call = response.tool_calls[0]

    tool_map = {
        "tech_writer_tool": tech_writer_tool,
        "general_writer_tool": general_writer_tool
    }

    tool_name = tool_call["name"]

    if tool_name not in tool_map:
        raise ValueError("Unknown writer tool selected.")

    # Execute selected writer tool
    result = tool_map[tool_name].invoke(
        tool_call["args"]
    )

    return {
        "category": (
            "Tech" if tool_name == "tech_writer_tool"
            else "General"
        ),
        "writer": tool_name,
        "post": result
    }


# ==========================================
# 8. STREAMLIT USER INTERFACE
# ==========================================

st.title("💼 AI-Powered LinkedIn Post Generator")

st.markdown(
    """
    Generate professional LinkedIn posts using AI.

    Enter your topic, select your preferred language,
    and let AI create an engaging LinkedIn post for you.
    """
)

st.divider()


# User Topic
topic = st.text_input(
    "Enter Your Topic",
    placeholder="e.g. AI in Healthcare"
)


# Language Selection
language = st.selectbox(
    "Select Your Language",
    ["English", "Bengali", "Spanish", "French", "Hindi"]
)


# Generate Button
if st.button("✨ Generate LinkedIn Post", use_container_width=True):

    if not topic.strip():

        st.warning("Please enter a topic first.")

    else:

        try:

            with st.spinner("AI is generating your post..."):

                result = linkedin_agent(topic, language)

            st.success("LinkedIn Post Generated Successfully!")

            st.divider()

            # Routing Information
            st.subheader("🤖 Agent Routing Information")

            col1, col2 = st.columns(2)

            with col1:
                st.metric(
                    "Topic Category",
                    result["category"]
                )

            with col2:
                st.metric(
                    "Selected Writer",
                    result["writer"]
                )

            st.divider()

            # Final Post
            st.subheader("📝 Your LinkedIn Post")

            st.markdown(result["post"])

            # Copy-friendly text area
            st.text_area(
                "Copy Your Post",
                value=result["post"],
                height=200
            )

            st.download_button(
                label="📥 Download Post",
                data=result["post"],
                file_name="linkedin_post.txt",
                mime="text/plain"
            )

        except Exception as e:

            st.error(f"Something went wrong: {str(e)}")


# ==========================================
# 9. FOOTER
# ==========================================

st.divider()

st.caption(
    "Md Safi Ullah"
)
st.caption("AI & ML Engineering Bootcamp (Batch - 8)")