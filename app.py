import time
import streamlit as st

from agents.orchestrator import Orchestrator

st.set_page_config(
    page_title="AI Powered Profile Builder",
    page_icon="🤖",
    layout="wide"
)

st.sidebar.title("🏗️ AI Workflow")

st.sidebar.markdown("""
### Agent Workflow

1. 🔍 Search Agent  
   Searches public sources

2. 📄 Retriever Agent  
   Extracts webpage content

3. 🧠 Profile Agent  
   Generates structured profile using AI

4. ✅ Validator Agent  
   Validates the generated profile

5. 📊 Streamlit UI  
   Displays the final profile
""")

st.title("🤖 AI Powered Profile Builder")

st.write(
    "Generate a structured profile of an individual using publicly available information and AI."
)

st.divider()

name = st.text_input(
    "Person Name",
    placeholder="e.g. Satya Nadella"
)

context = st.text_input(
    "Context",
    placeholder="e.g. CEO of Microsoft"
)

generate = st.button(
    "Generate Profile",
    use_container_width=True
)

if generate:

    if not name or not context:
        st.warning("Please enter both Name and Context.")

    else:

        status = st.empty()

        status.info("🔍 Searching public sources...")
        time.sleep(1)

        status.info("📄 Retrieving information...")
        time.sleep(1)

        status.info("🧠 Generating AI profile...")

        orchestrator = Orchestrator()

        profile = orchestrator.generate_profile(
            name,
            context
        )

        status.success("✅ Profile Generated Successfully")

        st.divider()

        st.header("Executive Summary")
        st.write(profile["executive_summary"])

        st.header("Basic Details")

        basic = profile["basic_details"]

        col1, col2 = st.columns(2)

        with col1:
            st.write(f"**Full Name:** {basic['full_name']}")
            st.write(f"**Nationality:** {basic['nationality']}")
            st.write(f"**Current Role:** {basic['current_role']}")

        with col2:
            st.write(f"**Industry:** {basic['industry']}")
            st.write(f"**Current City & Country:** {basic['current_city_country']}")

        st.divider()

        st.header("Biography")
        st.write(profile["biography"])

        st.divider()

        st.header("Career Timeline")

        for item in profile["career_timeline"]:

            if isinstance(item, dict):
                st.markdown(f"**{item['year']}** — {item['event']}")
            else:
                st.write(item)

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            st.header("Education")

            for item in profile["education"]:
                st.write("•", item)

        with col2:

            st.header("Interests")

            for item in profile["interests"]:
                st.write("•", item)

        st.divider()

        st.header("Estimated Net Worth")
        st.info(profile["estimated_net_worth"])

        st.divider()

        st.header("Recent News")

        for item in profile["recent_news"]:
            st.write("•", item)

        st.divider()

        st.header("References")

        for item in profile["references"]:
            st.markdown(f"- {item}")

        st.divider()

        if profile["missing_information"]:

            st.header("Missing Information")

            for item in profile["missing_information"]:
                st.warning(item)