import sys
sys.stdout.reconfigure(encoding='utf-8')

import streamlit as st

# Custom CSS for background and nicer fonts
st.markdown(
    """
    <style>
    .stApp {
        background-color: #f0f2f6;
        font-family: 'Arial', sans-serif;
    }
    .big-font {
        font-size:20px !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Story file mapping
story_files = {
    "Automobile sales story": "stories/automobile_story.txt",
    "Fremont Sales Story": "stories/Fermont_story.txt",
    "Student Story": "stories/student_story.txt",
    "Supermarket Sales Story": "stories/supermarket_story.txt",
}

# Sidebar with dropdown
st.sidebar.title("📚 Story Selector")
selected_story = st.sidebar.selectbox("Choose a Story", list(story_files.keys()))

# Main Title
st.markdown("# ✨ Welcome to the Data Stories Viewer")
st.markdown("Choose a story from the sidebar and explore insights! 📊📈")

# Load and display story
with open(story_files[selected_story], "r", encoding="utf-8") as f:
    story_content = f.read()

# Story display inside an expandable section
with st.expander(f"📖 Read: {selected_story}"):
    st.markdown(story_content)