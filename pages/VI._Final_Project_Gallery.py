
import streamlit as st


# ==================================================
# Mini Projects: Fall 2026 (Groups 1–6)
# ==================================================
MINI_PROJECT_APPS = {
    "Group 1": "https://g1wordgame.streamlit.app/",
    "Group 2": "https://g2miniproject.streamlit.app/",
    "Group 3": "https://baewovocayoyo.streamlit.app/",
    "Group 4": "https://g4-vocaquiz-mini.streamlit.app/",
    "Group 5": "https://g5-vocaquiz-sushivoca3000.streamlit.app/",
    "Group 6": "https://vocab-life.streamlit.app/",
}


# ==================================================
# Final Projects: Fall 2026 (Groups 1–6)
# ==================================================
# App URL is an optional manual fallback. The Streamlit website row in
# README.md is checked first, so updated deployment links are picked up.
FALL_2026_FINAL_PROJECTS = {
    "Group 1": {
        "app": "https://g1-final.streamlit.app/",
        "github": "https://github.com/mcw4793/F26G1_finalproject/blob/main/README.md",
    },
    "Group 2": {
        "app": "https://jxu2nmghwbua53prsfaemz.streamlit.app/",
        "github": "https://github.com/u-109/F26G2_finalproject/blob/main/README.md",
    },
    "Group 3": {
        "app": "https://hell0world.streamlit.app/",
        "github": "https://github.com/hej8419/F26G3_finalproject/blob/main/README.md",
    },
    "Group 4": {
        "app": "https://happyb-day.streamlit.app/",
        "github": "https://github.com/deunnim/G4_Final_Project/blob/main/README.md",
    },
    "Group 5": {
        "app": "https://hello-to-new-world.streamlit.app/",
        "github": "https://github.com/soomin927/F26G5_finalproject/blob/main/README.md",
    },
    "Group 6": {
        "app": "https://birthday-english-trip.streamlit.app/",
        "github": "https://github.com/dlwldk0624/F26G6_finalproject/blob/main/README.md",
    },
}


# ==================================================
# Final Projects: Spring 2025 (Groups 1–3)
# ==================================================
FINAL_PROJECTS = {
    "Group 1": {
        "app": "https://s25g01.streamlit.app/",
        "qr": (
            "https://github.com/MK316/"
            "Digital-Literacy-Class/raw/main/images/DLG1.png"
        ),
        "github": (
            "https://github.com/KY7437/"
            "G01Final/blob/main/README.md"
        )
    },
    "Group 2": {
        "app": "https://g02final.streamlit.app/",
        "qr": (
            "https://github.com/MK316/"
            "Digital-Literacy-Class/raw/main/images/DLG2.png"
        ),
        "github": (
            "https://github.com/yunju05/"
            "G02Final/blob/main/README.md"
        )
    },
    "Group 3": {
        "app": "https://g03final.streamlit.app/",
        "qr": (
            "https://github.com/MK316/"
            "Digital-Literacy-Class/raw/main/images/DLG3.png"
        ),
        "github": (
            "https://github.com/JW-1211/"
            "G03Final/blob/main/README.md"
        )
    }
}


# ==================================================
# Resources
# ==================================================
FONT_URL = (
    "https://raw.githubusercontent.com/MK316/"
    "Digital-Literacy-Class/main/data/"
    "NanumGothic-Regular.ttf"
)

FONT_PATH = "/tmp/NanumGothic.ttf"

FEEDBACK_URL = (
    "https://raw.githubusercontent.com/MK316/"
    "Digital-Literacy-Class/refs/heads/main/"
    "data/DL-feedback.csv"
)

SWOT_IMAGE_URLS = {
    "Group 1": "https://github.com/MK316/Digital-Literacy-Class/raw/main/images/Group1.png",
    "Group 2": "https://github.com/MK316/Digital-Literacy-Class/raw/main/images/Group2.png",
    "Group 3": "https://github.com/MK316/Digital-Literacy-Class/raw/main/images/Group3.png",
}

QUESTION_LABELS = {
    "Q01": "1. Easy to navigate",
    "Q02": "2. Useful for English learning",
    "Q03": "3. Explained classroom use",
    "Q04": "4. Creativity/originality",
    "Q05": "5. Helpful for my teaching",
    "Q06": "6. Adaptable for student levels",
    "Q07": "7. Overall effectiveness"
}


# ==================================================
# Helper Functions
# ==================================================

@st.cache_data(ttl=3600)
def load_feedback_data():
    """Load peer evaluation data from GitHub."""
    import pandas as pd
    return pd.read_csv(FEEDBACK_URL)


@st.cache_resource
def get_korean_font():
    """Download a Korean font when needed."""

    import os
    import requests

    if os.path.exists(FONT_PATH):
        return FONT_PATH

    try:
        response = requests.get(
            FONT_URL,
            timeout=15
        )
        response.raise_for_status()

        with open(FONT_PATH, "wb") as f:
            f.write(response.content)

        return FONT_PATH

    except (requests.RequestException, OSError):
        return None


def get_raw_readme_url(url):
    """Convert a GitHub README file link into a raw content URL."""
    from urllib.parse import urlsplit, urlunsplit

    parsed = urlsplit(url.strip())
    if parsed.hostname == "raw.githubusercontent.com":
        return urlunsplit(("https", parsed.netloc, parsed.path, "", ""))
    if parsed.hostname == "github.com":
        parts = parsed.path.strip("/").split("/")
        if len(parts) >= 5 and parts[2] == "blob":
            raw_path = "/".join(parts[:2] + parts[3:])
            return f"https://raw.githubusercontent.com/{raw_path}"
    raise ValueError("Please enter a GitHub README file URL or a raw URL.")


@st.cache_data(ttl=60, show_spinner=False)
def load_final_project_readme(url):
    """Load the README as Markdown; refresh cached content after 60 seconds."""
    import requests

    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return response.content.decode("utf-8-sig")


def find_streamlit_app_url(readme):
    """Find the deployment URL in the README's Streamlit website row."""
    import re

    for line in readme.splitlines():
        # Match the project-information field, not sample or reference apps.
        if re.search(r"\bstreamlit\s+(?:website|app|url|link)\b", line, re.I):
            match = re.search(
                r"https://[a-z0-9-]+\.streamlit\.app(?=/|[\s)>\]\"']|$)",
                line,
                re.I,
            )
            if match:
                return match.group(0) + "/"
    return ""


def display_fall_2026_final_project():
    """Presentation gallery for the six Fall 2026 final projects."""
    from html import escape
    from urllib.parse import urlsplit
    import requests

    st.markdown("## 🏆 Fall 2026 Final Projects")
    st.write(
        "Explore the multipage English learning applications "
        "developed by six groups."
    )

    group = st.selectbox(
        "Select a group to view its final project:",
        list(FALL_2026_FINAL_PROJECTS),
        key="fall_2026_final_project_group",
    )
    project = FALL_2026_FINAL_PROJECTS[group]
    st.markdown(f"### 🌱 {group} — Final Project")

    # Fetch once so the app button can use the current README deployment URL.
    github_url = project["github"].strip()
    readme = ""
    readme_error = False
    if github_url:
        try:
            raw_url = get_raw_readme_url(github_url)
            with st.spinner("Loading project overview..."):
                readme = load_final_project_readme(raw_url)
        except (requests.RequestException, ValueError):
            readme_error = True

    # Orange launch button (opens in a separate browser tab).
    app_url = find_streamlit_app_url(readme) or project["app"].strip()
    if app_url and urlsplit(app_url).scheme in ("https", "http") and urlsplit(app_url).netloc:
        safe_url = escape(app_url, quote=True)
        safe_group = escape(group)
        st.markdown(
            f"""
            <style>
                a.final-project-launch {{
                    display: block;
                    background-color: #E87519;
                    color: #FFFFFF !important;
                    text-align: center;
                    padding: 12px 20px;
                    border-radius: 8px;
                    font-weight: 600;
                    text-decoration: none !important;
                    transition: background-color 0.15s ease;
                }}
                a.final-project-launch:hover {{
                    background-color: #C85D0B;
                    color: #FFFFFF !important;
                }}
                a.final-project-launch:focus-visible {{
                    outline: 3px solid #E87519;
                    outline-offset: 3px;
                }}
            </style>
            <a class="final-project-launch" href="{safe_url}"
               target="_blank" rel="noopener noreferrer">
                🚀 Launch {safe_group}'s Application ↗
            </a>
            """,
            unsafe_allow_html=True,
        )
        st.caption("Opens in a new browser tab.")
    else:
        st.info("The application link has not been added yet.")

    st.divider()
    st.markdown("### 📄 Project Overview")

    # Display the selected group's README directly on this page.
    if not github_url:
        st.info("The README.md link has not been added yet.")
        return

    if readme_error:
        st.warning("Unable to load the README. Please check the GitHub link and repository access.")
    elif readme.strip():
        st.markdown(readme, unsafe_allow_html=False)
    else:
        st.info("The README.md file is empty.")

    st.divider()
    if urlsplit(github_url).scheme in ("http", "https") and urlsplit(github_url).hostname in ("github.com", "raw.githubusercontent.com"):
        st.link_button("📁 View README.md on GitHub", github_url)


def display_final_project(group_name):
    """Display an existing Spring 2025 final project."""

    project = FINAL_PROJECTS[group_name]

    st.markdown(
        "### English Classroom with Code-based Applications"
    )

    st.markdown(
        f"### 🌳 {group_name} APP Project"
    )

    col1, col2 = st.columns([1, 2])

    with col1:
        st.markdown("#### Visit the Application")

        st.link_button(
            "🚀 Visit the Application",
            project["app"],
            type="primary",
            use_container_width=True
        )

        st.caption(
            "Opens in a new browser tab."
        )

    with col2:
        if st.checkbox("Show QR code", key="show_project_qr"):
            st.image(project["qr"], caption="Enter via QR", width=100)

    st.divider()

    st.markdown(
        f"📁 GitHub files to view: "
        f"[README.md]({project['github']})"
    )


def display_peer_evaluation():
    try:
        import pandas as pd
        import matplotlib.pyplot as plt
        from wordcloud import WordCloud
        import numpy as np
    except ImportError as exc:
        st.error(f"Peer evaluation dependency unavailable: {exc}")
        return

    st.markdown("### ⛄ Peer Evaluation")

    st.write("""
    Peer review summaries of each group's
    application and its classroom use are
    presented below.
    """)

    # ----------------------------------------------
    # Load Feedback
    # ----------------------------------------------
    try:
        df = load_feedback_data()

    except Exception as e:
        st.error(
            f"Unable to load peer evaluation data: {e}"
        )
        return

    if "Group" not in df.columns:
        st.error(
            "The feedback dataset does not contain "
            "a 'Group' column."
        )
        return

    group_list = df["Group"].dropna().unique()

    if len(group_list) == 0:
        st.warning(
            "No group feedback is available."
        )
        return

    selected_group = st.selectbox(
        "🔍 Select a group to view feedback:",
        group_list
    )

    group_df = df[
        df["Group"] == selected_group
    ]

    st.markdown(
        f"## 🧾 Feedback Summary for {selected_group}"
    )

    # ----------------------------------------------
    # SWOT Image
    # ----------------------------------------------
    if selected_group in SWOT_IMAGE_URLS:

        st.image(
            SWOT_IMAGE_URLS[selected_group],
            caption=f"SWOT Analysis: {selected_group}",
            use_container_width=True
        )

    # ----------------------------------------------
    # Quantitative Ratings
    # ----------------------------------------------
    st.markdown(
        "### 📊 Quantitative Ratings (1–10 Scale)"
    )

    rating_columns = [
        f"Q{i:02d}"
        for i in range(1, 8)
    ]

    missing_columns = [
        col for col in rating_columns
        if col not in df.columns
    ]

    if missing_columns:

        st.warning(
            "Missing rating columns: "
            + ", ".join(missing_columns)
        )

    else:

        # Convert ratings to numeric
        for col in rating_columns:

            df[col] = pd.to_numeric(
                df[col],
                errors="coerce"
            )

        group_df = df[
            df["Group"] == selected_group
        ]

        group_means = group_df[
            rating_columns
        ].mean()

        overall_means = df[
            rating_columns
        ].mean()

        labels = [
            QUESTION_LABELS[q]
            for q in rating_columns
        ]

        x = np.arange(len(labels))
        width = 0.35

        fig, ax = plt.subplots(
            figsize=(9, 4.5)
        )

        bars1 = ax.bar(
            x - width / 2,
            group_means.values,
            width,
            label=selected_group,
            color="skyblue"
        )

        bars2 = ax.bar(
            x + width / 2,
            overall_means.values,
            width,
            label="All Groups (Average)",
            color="yellow"
        )

        # Group value labels
        for bar in bars1:

            height = bar.get_height()

            if np.isfinite(height):

                ax.text(
                    bar.get_x()
                    + bar.get_width() / 2,
                    height + 0.1,
                    f"{height:.1f}",
                    ha="center",
                    va="bottom",
                    fontsize=8
                )

        # Overall value labels
        for bar in bars2:

            height = bar.get_height()

            if np.isfinite(height):

                ax.text(
                    bar.get_x()
                    + bar.get_width() / 2,
                    height + 0.1,
                    f"{height:.1f}",
                    ha="center",
                    va="bottom",
                    fontsize=8,
                    color="gray"
                )

        ax.set_ylabel("Average Rating")

        ax.set_title(
            "Average Ratings: Group vs Overall"
        )

        ax.set_xticks(x)

        ax.set_xticklabels(
            labels,
            rotation=45,
            ha="right"
        )

        ax.set_ylim(0, 10.5)

        ax.legend()

        fig.tight_layout()

        st.pyplot(fig)
        plt.close(fig)

    # ----------------------------------------------
    # Word Clouds and Open-ended Comments
    # ----------------------------------------------
    questions = {
        "Q08": "Most impressive aspect",
        "Q09": "Suggestions for improvement"
    }

    for col, title in questions.items():

        st.markdown(
            f"### ☁️ {col}: {title}"
        )

        if col not in group_df.columns:

            st.info(
                "No data available for this question."
            )
            continue

        comments = group_df[col].dropna()

        comments = [
            str(comment)
            for comment in comments
            if str(comment).strip()
        ]

        text_data = " ".join(comments)

        if text_data.strip():

            korean_font = get_korean_font()

            try:

                wc = WordCloud(
                    width=600,
                    height=300,
                    background_color="white",
                    font_path=korean_font
                ).generate(text_data)

                st.image(
                    wc.to_array(),
                    use_container_width=True
                )

            except Exception as e:

                st.warning(
                    f"Could not generate word cloud: {e}"
                )

            # Display all comments
            with st.expander(
                f"📋 Show all comments ({len(comments)})"
            ):

                for comment in comments:

                    st.markdown(
                        f"- {comment}"
                    )

        else:

            st.info(
                "No comments available for this question."
            )

# ==================================================
# Digital Textbook Links (GitHub Pages)
# ==================================================
LESSON_URLS = {
    "Lesson 3": "https://mk316.github.io/Lessons/lessons/lesson3/Lesson3.html",
    "Lesson 5": "https://mk316.github.io/Lessons/lessons/lesson5/Lesson5.html",
}

# ==================================================
# AI Movie Sample (YouTube)
# ==================================================
AI_MOVIE_URL = "https://youtu.be/f9mZyQEBnXc"  # Paste your YouTube video URL here.

# ==================================================
# Lesson Video Tours: Fall 2026 (Groups 1–6)
# ==================================================
LESSON_VIDEO_TOURS = {
    "Group 1": "https://youtu.be/F0SyoU7I_JE?si=KHAPJNDDJpip4IhI",
    "Group 2": "https://youtu.be/wdQhu9xp4aI",
    "Group 3": "",
    "Group 4": "https://www.youtube.com/watch?v=nCsoXDwXNos",
    "Group 5": "https://www.youtube.com/watch?v=kH8ZaL9qd4U",
    "Group 6": "https://youtu.be/Or1lfZWXsmU",
}


# ==================================================
# Main Page
# ==================================================
# st.title("📘 Digital Literacy and English Education")
st.caption("Fall 2026 | Final Group Project")

intro, guideline, samples, ai_movie, final_projects, lesson_video_tour, peer_feedback = st.tabs([
    "📘 Introduction",
    "📋 Guideline",
    "💡 Samples",
    "🎬 AI Movie",
    "🏆 Final Projects",
    "📹 Lesson Video Tour",
    "💬 Peer-Feedback",
])

with intro:
    st.markdown("## 🎯 Fall 2026 Final Project")
    st.markdown("""
Your final group project is to design a **multipage Streamlit app** based
on a lesson plan, integrating digital learning applications and materials
for use in an English classroom.

Choose either **Lesson 3 or Lesson 5** as the basis for your project.
Rather than covering all the textbook content, select **two complementary
areas of English language learning** and build your lesson around them.
Possible combinations include:

- Listening and Speaking
- Vocabulary and Grammar
- Listening and Writing
- Speaking and Writing
- Reading and Writing

Other combinations are welcome. Make sure both selected areas are clearly
reflected in your learning objectives, classroom activities, and app design.
Your app should support a coherent lesson rather than simply present a
collection of unrelated digital activities.

Explore the HTML-based digital textbook resources for Lessons 3 and 5
in the **Guideline** tab.
    """)
    st.info("Focus on meaningful learning and classroom use, not the amount of textbook content covered.")

with guideline:
    import requests

    st.markdown("## 📚 Digital Textbook Resources")
    st.write("Choose either Lesson 3 or Lesson 5.")

    cols = st.columns(2)
    for col, (lesson, url) in zip(cols, LESSON_URLS.items()):
        with col:
            if url:
                st.link_button(
                    f"📖 {lesson} – Digital Textbook",
                    url,
                    use_container_width=True
                )
            else:
                st.caption(f"📖 {lesson} (Coming soon)")

    st.divider()

    GUIDELINE_URL = (
        "https://raw.githubusercontent.com/MK316/"
        "Digital-Literacy-Class/main/data/"
        "final_project_guidelines.md"
    )

    @st.cache_data(ttl=60)
    def load_guidelines(url):
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.content.decode("utf-8")

    try:
        st.markdown(load_guidelines(GUIDELINE_URL))
    except (requests.RequestException, UnicodeError):
        st.warning("Unable to load the project guidelines.")
        st.link_button(
            "📋 View Guidelines on GitHub",
            "https://github.com/MK316/Digital-Literacy-Class/"
            "blob/main/data/final_project_guidelines.md"
        )


with samples:
    st.markdown("## 💡 Project Samples")
    st.write("Explore previous student projects for ideas about app design and classroom use.")
    category = st.selectbox(
        "Select a project category:",
        ["Choose a project category", "Spring 2025 – Final Projects", "Fall 2026 – Mini Projects"],
        key="sample_category",
    )

    if category == "Choose a project category":
        st.caption("Select a category to explore student projects.")
    elif category == "Fall 2026 – Mini Projects":
        st.write("Vocabulary learning apps developed by six groups of future English teachers.")
        group = st.selectbox("Select a group:", list(MINI_PROJECT_APPS), key="mini_group")
        st.link_button("🚀 Visit the Application", MINI_PROJECT_APPS[group], type="primary")
        st.caption("Opens in a new browser tab.")
    else:
        st.write("Lesson planning and classroom teaching apps developed by three groups of future English teachers.")
        group = st.selectbox("Select a group:", list(FINAL_PROJECTS), key="final_group")
        display_final_project(group)
        st.divider()
        with st.expander("⛄ Peer Evaluation – Spring 2025"):
            if st.checkbox("Load peer evaluation results", key="load_peer_results"):
                display_peer_evaluation()


# ==================================================
# AI Movie
# ==================================================
with ai_movie:
    st.markdown("## 🎬 AI Movie Sample")
    st.write("This sample short film demonstrates how generative AI can be used to create video content for English language learning and teaching.")
    st.markdown("#### 매뉴얼이 세 가지입니다. 첫 번째는 온라인 바로 열기, 두 번째는 다운받아서 볼 수 있는 html, 세 번째는 PPT로 만든 가이드라인입니다.")
    st.markdown("1. [Manual online](https://mk316.github.io/Lessons/lessons/ai_movie/AI_Movie_Guide.html?v=8&utm_source=chatgpt.com)")
    st.markdown("2. If the link fails to open: [manual html download](https://drive.google.com/file/d/1vsA1OHzNys4l_AysYywN_4KuT2f5mVAS/view?usp=sharing)")
    st.caption("The file to download is more user-friendly.")
    st.markdown("3. [PPT 버전](https://docs.google.com/presentation/d/1961MJITpuuQWB1e46Zxfi4IrfJNUfg8b/edit?usp=sharing&ouid=105815276171464608659&rtpof=true&sd=true): 수업시간에 실패했던 부분을 보완한 PPT 설명서입니다. 참고해서 개인적으로 다시 시도해 보세요. 제가 해 본 경험으로는 ")
    st.caption("PPT 버전에 가장 상세하고 따라가기 좋은 것 같습니다.")
    if AI_MOVIE_URL.strip():
        st.video(AI_MOVIE_URL)
    else:
        st.info("The sample video will be available soon.")


# ==================================================
# Final Projects: Fall 2026
# ==================================================
with final_projects:
    display_fall_2026_final_project()

# ==================================================
# Lesson Video Tour: Fall 2026
# ==================================================
with lesson_video_tour:
    st.markdown("## 📹 Lesson Video Tour")
    st.write(
        "Watch the English-language video tours created by each group. "
        "Each tour introduces the lesson, the learning activities, "
        "and how to use the app in an English classroom."
    )

    tour_group = st.selectbox(
        "Select a group to watch its lesson video tour:",
        list(LESSON_VIDEO_TOURS),
        key="fall_2026_lesson_video_tour_group",
    )
    st.markdown(f"### 🎥 {tour_group} — Lesson Video Tour")

    video_url = LESSON_VIDEO_TOURS[tour_group].strip()
    if video_url:
        st.video(video_url)
        st.link_button("▶ Watch on YouTube", video_url)
        st.caption("The YouTube link opens in a new browser tab.")
    else:
        st.info("This group's video tour will be available soon.")

# ==================================================
# Peer Feedback: Fall 2026
# ==================================================
with peer_feedback:
    import streamlit.components.v1 as components

    PEER_FEEDBACK_URL = (
        "https://mk316.github.io/"
        "Digital-Literacy-Class/peer-feedback/"
    )

    st.markdown("## 💬 Peer Feedback")

    st.markdown("""
    Explore your group's feedback and reflect on your
    learning design from the perspectives of your peers.

    **The purpose of peer feedback is reflection and growth,
    not ranking or comparison.**
    """)

    st.link_button(
        "↗ Open Report in a New Tab",
        PEER_FEEDBACK_URL
    )

    st.divider()

    components.iframe(
        PEER_FEEDBACK_URL,
        height=1600,
        scrolling=True
    )
