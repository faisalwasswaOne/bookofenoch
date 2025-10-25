import streamlit as st
import os
from pathlib import Path

# Set page configuration
st.set_page_config(
    page_title="Book of Enoch Reader",
    page_icon="📖",
    layout="wide"
)

# Define the chapters
chapters = {
    "Chapter 1: The Fall of the Watchers": "Chapter_1_The_Fall_of_the_Watchers.md",
    "Chapter 2: Enoch's Journey to Heaven": "Chapter_2_Enochs_Journey_to_Heaven.md",
    "Chapter 3: Journey Through Creation": "Chapter_3_Journey_Through_Creation.md",
    "Chapter 4: The Astronomical Book": "Chapter_4_The_Astronomical_Book.md",
    "Chapter 5: The Dream Visions": "Chapter_5_The_Dream_Visions.md",
    "Chapter 6: The Parables (Similitudes)": "Chapter_6_The_Parables_Similitudes.md",
    "Chapter 7: Enoch's Instructions to His Children": "Chapter_7_Enochs_Instructions_to_His_Children.md",
    "Chapter 8: The Birth of Noah": "Chapter_8_The_Birth_of_Noah.md"
}

# Title and introduction
st.title("📖 The Book of Enoch")
st.markdown("### A Modern Retelling in Accessible Language")
st.markdown("---")

# Sidebar for chapter selection
with st.sidebar:
    st.header("Chapter Selection")
    st.markdown("Select a chapter to read:")

    # Initialize session state if not exists
    if 'selected_chapter' not in st.session_state:
        st.session_state.selected_chapter = list(chapters.keys())[0]

    selected_chapter = st.radio(
        "Chapters",
        list(chapters.keys()),
        index=list(chapters.keys()).index(st.session_state.selected_chapter),
        label_visibility="collapsed"
    )

    # Update session state when radio button changes
    if selected_chapter != st.session_state.selected_chapter:
        st.session_state.selected_chapter = selected_chapter
        st.session_state.scroll_to_top = True
        st.rerun()

    st.markdown("---")
    st.markdown("### About This Book")
    st.markdown("""
    This is a comprehensive retelling of the Book of Enoch in simple,
    accessible language. Each chapter is thorough, engaging, and easy
    to understand for modern readers whilst remaining faithful to the
    ancient text.
    """)

# Main content area
def load_chapter(filename):
    """Load and return the content of a chapter file."""
    try:
        file_path = Path(__file__).parent / filename
        with open(file_path, 'r', encoding='utf-8') as f:
            return f.read()
    except FileNotFoundError:
        return f"**Error:** Chapter file '{filename}' not found."
    except Exception as e:
        return f"**Error:** Could not load chapter. {str(e)}"

# Display the selected chapter
if selected_chapter:
    chapter_content = load_chapter(chapters[selected_chapter])

    # Scroll to top if flag is set
    if st.session_state.get('scroll_to_top', False):
        st.components.v1.html(
            """
            <script>
                function scrollToTop() {
                    const main = window.parent.document.querySelector('section.main');
                    if (main) {
                        main.scrollTo({top: 0, behavior: 'instant'});
                    }
                }
                // Execute immediately and retry a few times to ensure it works
                scrollToTop();
                setTimeout(scrollToTop, 50);
                setTimeout(scrollToTop, 100);
                setTimeout(scrollToTop, 200);
            </script>
            """,
            height=0,
        )
        st.session_state.scroll_to_top = False

    # Add a download button
    st.download_button(
        label="📥 Download This Chapter",
        data=chapter_content,
        file_name=chapters[selected_chapter],
        mime="text/markdown"
    )

    # Display the chapter content
    st.markdown(chapter_content)

    # Navigation buttons at the bottom
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 2, 1])

    chapter_list = list(chapters.keys())
    current_index = chapter_list.index(selected_chapter)

    with col1:
        if current_index > 0:
            if st.button("⬅️ Previous Chapter"):
                st.session_state.selected_chapter = chapter_list[current_index - 1]
                st.session_state.scroll_to_top = True
                st.rerun()

    with col3:
        if current_index < len(chapter_list) - 1:
            if st.button("Next Chapter ➡️"):
                st.session_state.selected_chapter = chapter_list[current_index + 1]
                st.session_state.scroll_to_top = True
                st.rerun()

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 0.9em;'>
    <p>Book of Enoch - Detailed Chapter-by-Chapter Retelling</p>
    <p>Created with clarity and accessibility in mind</p>
</div>
""", unsafe_allow_html=True)
