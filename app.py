import streamlit as st
import streamlit.components.v1 as components

# 1. Page Setup
st.set_page_config(
    page_title="LaxmiPrasanna Savalla // AI & ML Portfolio", 
    page_icon="🧠", 
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Styling (Colors, layout, and card hover effects)
st.markdown("""
    <style>
    /* Main Background */
    /* Main App Background */
    .stApp {
       background: linear-gradient(to bottom right, #f8fafc, #eef2ff);
       color: #171717;
       font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
       }    
    /* Hide Sidebar Completely */
       section[data-testid="stSidebar"] {
       display: none !important;
       }

    /* Remove Sidebar Toggle Button */
       button[kind="header"] {
      display: none !important;
   }

    /* Expand Main Content */
       div.block-container {
       padding-left: 3rem;
      padding-right: 3rem;
    }
    /* Headline Section */
    .hero-container {
        padding: 2rem 0 1rem 0;
    }
    .hero-name {
        font-size: 4rem;
        font-weight: 900;
        letter-spacing: -0.05em;
        background: linear-gradient(135deg, #2563eb, #7c3aed);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0px;
    }
    .hero-title {
        font-size: 1.8rem;
        font-weight: 700;
        color: #171717;
        margin-top: 0px;
        margin-bottom: 1rem;
    }
    .hero-desc {
        font-size: 1.2rem;
        line-height: 1.6;
        color: #444444;
        max-width: 850px;
    }
    
    /* Project Display Cards */
    .project-card {
        background: rgba(255, 255, 255, 0.75);
        backdrop-filter: blur(10px);
        border: 1px solid #e5e5e5;
        border-radius: 12px;
        padding: 1.8rem;
        margin-bottom: 1rem;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        box-shadow: 0 2px 4px rgba(0,0,0,0.02);
    }
    .project-card:hover {
        transform: translateY(-5px);
        border-color: #2563eb;
        box-shadow: 0 12px 24px rgba(37, 99, 235, 0.08);
    }
    
    /* Technology Badges */
    .tech-badge {
        background-color: #f3f4f6;
        color: #1f2937;
        padding: 0.3rem 0.6rem;
        border-radius: 6px;
        font-size: 0.8rem;
        font-weight: 600;
        display: inline-block;
        margin: 0.2rem;
        border: 1px solid #e5e5e5;
    }
    .core-concept {
        background-color: #e0f2fe;
        color: #0369a1;
        padding: 0.3rem 0.6rem;
        border-radius: 6px;
        font-size: 0.8rem;
        font-weight: 600;
        display: inline-block;
        margin: 0.2rem;
        border: 1px solid #bae6fd;
    }
    /* Streamlit Containers */
    [data-testid="stVerticalBlock"] > div:has(.element-container) {
       border-radius: 18px;
    }

    /* Buttons */
    .stButton > button {
       border-radius: 12px;
       font-weight: 600;
       border: 1px solid #dbeafe;
       transition: all 0.3s ease;
    }

    .stButton > button:hover {
       border-color: #2563eb;
       color: #2563eb;
       transform: translateY(-2px);
    }

    /* Divider */
    hr {
       border-color: #dbeafe;
    }
    </style>
""", unsafe_allow_html=True)

# --- EMBEDDED ABSTRACT LOTTIE ANIMATION ---
components.html(
    """
    <script src="https://unpkg.com/@dotlottie/player-component@2.7.12/dist/dotlottie-player.mjs" type="module"></script>

    <div style="
        position: fixed;
        right: 20px;
        top: 20px;
        width: 120px;
        height: 120px;
        z-index: 1;
        pointer-events:none;
    ">
        <dotlottie-player
            src="https://lottie.host/9e4dcd93-27c1-4b15-9988-fa0f4e3eb1cb/gO2kYFw96n.json"
            background="transparent"
            speed="1"
            loop
            autoplay>
        </dotlottie-player>
    </div>
    """,
    height=0
)
# --- HERO LANDING SECTION ---
# =====================================
# 🚀 HERO SECTION WITH PROFILE PHOTO
# =====================================

hero_col1, hero_col2 = st.columns([1,3], gap="large")

# LEFT SIDE → PROFILE PHOTO
with hero_col1:

    st.image(
        "profile.jpg",
        width=220
    )

# RIGHT SIDE → INTRO TEXT
with hero_col2:

    st.markdown(
        "<div class='hero-name'>LaxmiPrasanna Savalla</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<div class='hero-title'>AI & Machine Learning Engineer // Software Developer</div>",
        unsafe_allow_html=True
    )

    st.markdown(
        """
        <div class='hero-desc'>
            I build intelligent AI systems, automation workflows, and scalable machine learning applications focused on performance, privacy, and real-world impact.My expertise includes computer vision, predictive analytics, AI automation, offline AI systems, and full stack AI development.
        </div>
        """,
        unsafe_allow_html=True
    )

m1, m2, m3, m4 = st.columns(4)

with m1:
    st.markdown(
        """
        <div style="
            background: linear-gradient(135deg, #2563eb, #3b82f6);
            padding:20px;
            border-radius:18px;
            text-align:center;
            color:white;
            box-shadow:0 8px 20px rgba(37,99,235,0.2);
        ">
            <h1 style="margin-bottom:0;">6+</h1>
            <p style="margin-top:5px;">Projects Built</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with m2:
    st.markdown(
        """
        <div style="
            background: linear-gradient(135deg, #059669, #10b981);
            padding:20px;
            border-radius:18px;
            text-align:center;
            color:white;
            box-shadow:0 8px 20px rgba(5,150,105,0.2);
        ">
            <h1 style="margin-bottom:0;">5+</h1>
            <p style="margin-top:5px;">Tech Stack</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with m3:
    st.markdown(
        """
        <div style="
            background: linear-gradient(135deg, #7c3aed, #8b5cf6);
            padding:20px;
            border-radius:18px;
            text-align:center;
            color:white;
            box-shadow:0 8px 20px rgba(124,58,237,0.2);
        ">
            <h1 style="margin-bottom:0;">3+</h1>
            <p style="margin-top:5px;">AI Systems</p>
        </div>
        """,
        unsafe_allow_html=True
    )

with m4:
    st.markdown(
        """
        <div style="
            background: linear-gradient(135deg, #ea580c, #f97316);
            padding:20px;
            border-radius:18px;
            text-align:center;
            color:white;
            box-shadow:0 8px 20px rgba(234,88,12,0.2);
        ">
            <h1 style="margin-bottom:0;">AI/ML</h1>
            <p style="margin-top:5px;">Primary Focus</p>
        </div>
        """,
        unsafe_allow_html=True
    )


# --- CORE PHILOSOPHY PILLARS ---
col_p1, col_p2, col_p3 = st.columns(3)
with col_p1:
    with st.container(border=True):
        st.markdown("**👁️ Vision & Tracking**")
        st.caption("Combining camera footage and radar data to track moving objects accurately in real time.")
with col_p2:
    with st.container(border=True):
        st.markdown("**📊 Fast Smart Analytics**")
        st.caption("Building lightweight AI models that find patterns and catch errors quickly on standard computers.")
with col_p3:
    with st.container(border=True):
        st.markdown("**🛡️ Data Privacy First**")
        st.caption("Setting up private AI tools that don't need the internet, ensuring your company secrets stay secure.")

st.write("")

# --- TECHNOLOGY LOGOS MATRIX SECTION ---
st.markdown("<h3 style='color:#171717; font-weight:700; margin-bottom:1.5rem;'>🛠️ My Tools & Technology Stack</h3>", unsafe_allow_html=True)

# Row 1
st.markdown("<p style='font-size:0.95rem; font-weight:700; color:#2563eb; margin-bottom:0.8rem;'>🧠 Phase 1: AI, Vision & Language Automation</p>", unsafe_allow_html=True)
row1_col1, row1_col2, row1_col3, row1_col4, row1_col5, row1_col6 = st.columns(6)
with row1_col1:
    st.markdown("<div style='text-align: center;'><img src='https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/pytorch/pytorch-original.svg' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>PyTorch</p></div>", unsafe_allow_html=True)
with row1_col2:
    st.markdown("<div style='text-align: center;'><img src='https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/tensorflow/tensorflow-original.svg' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>TensorFlow</p></div>", unsafe_allow_html=True)
with row1_col3:
    st.markdown("<div style='text-align: center;'><img src='https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/opencv/opencv-original.svg' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>OpenCV</p></div>", unsafe_allow_html=True)
with row1_col4:
    st.markdown("<div style='text-align: center;'><img src='https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/python/python-original.svg' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>Python</p></div>", unsafe_allow_html=True)
with row1_col5:
    st.markdown("<div style='text-align: center;'><img src='https://images.opencollective.com/crewai/8fe9fb7/logo/256.png' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>CrewAI Teams</p></div>", unsafe_allow_html=True)
with row1_col6:
    st.markdown("<div style='text-align: center;'><img src='https://raw.githubusercontent.com/langchain-ai/langchain/main/docs/static/img/langchain_logo.png' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>LangChain</p></div>", unsafe_allow_html=True)

st.write("")

# Row 2
st.markdown("<p style='font-size:0.95rem; font-weight:700; color:#059669; margin-bottom:0.8rem;'>📊 Phase 2: Math, Databases & Charts</p>", unsafe_allow_html=True)
row2_col1, row2_col2, row2_col3, row2_col4, row2_col5, row2_col6 = st.columns(6)
with row2_col1:
    st.markdown("<div style='text-align: center;'><img src='https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/scikitlearn/scikitlearn-original.svg' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>Scikit-Learn</p></div>", unsafe_allow_html=True)
with row2_col2:
    st.markdown("<div style='text-align: center;'><img src='https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/pandas/pandas-original.svg' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>Pandas</p></div>", unsafe_allow_html=True)
with row2_col3:
    st.markdown("<div style='text-align: center;'><img src='https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/numpy/numpy-original.svg' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>NumPy</p></div>", unsafe_allow_html=True)
with row2_col4:
    st.markdown("<div style='text-align: center;'><img src='https://raw.githubusercontent.com/chroma-core/chroma/main/docs/images/chroma.png' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>ChromaDB</p></div>", unsafe_allow_html=True)
with row2_col5:
    st.markdown("<div style='text-align: center;'><img src='https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/plotly/plotly-original.svg' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>Plotly Charts</p></div>", unsafe_allow_html=True)
with row2_col6:
    st.markdown("<div style='text-align: center;'><img src='https://avatars.githubusercontent.com/u/104192661?s=200&v=4' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>Ollama AI</p></div>", unsafe_allow_html=True)

st.write("")

# Row 3
st.markdown("<p style='font-size:0.95rem; font-weight:700; color:#7c3aed; margin-bottom:0.8rem;'>⚙️ Phase 3: Web Development, APIs & System Setup</p>", unsafe_allow_html=True)
row3_col1, row3_col2, row3_col3, row3_col4, row3_col5, row3_col6 = st.columns(6)
with row3_col1:
    st.markdown("<div style='text-align: center;'><img src='https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/fastapi/fastapi-original.svg' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>FastAPI</p></div>", unsafe_allow_html=True)
with row3_col2:
    st.markdown("<div style='text-align: center;'><img src='https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/git/git-original.svg' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>Git Control</p></div>", unsafe_allow_html=True)
with row3_col3:
    st.markdown("<div style='text-align: center;'><img src='https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/linux/linux-original.svg' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>Linux OS</p></div>", unsafe_allow_html=True)
with row3_col4:
    st.markdown("<div style='text-align: center;'><img src='https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/streamlit/streamlit-original.svg' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>Streamlit UI</p></div>", unsafe_allow_html=True)
with row3_col5:
    st.markdown("<div style='text-align: center;'><img src='https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/anaconda/anaconda-original.svg' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>Conda</p></div>", unsafe_allow_html=True)
with row3_col6:
    st.markdown("<div style='text-align: center;'><img src='https://cdn.jsdelivr.net/gh/devicons/devicon@latest/icons/sqlite/sqlite-original.svg' width='45' height='45'/><p style='font-size:0.8rem; font-weight:600; margin-top:0.3rem; color:#444;'>SQLite</p></div>", unsafe_allow_html=True)

st.divider()

# --- MAIN NAVIGATION CONTROL ---
if "current_view" not in st.session_state:
    st.session_state.current_view = "showcase"

st.markdown("<h4 style='color:#171717; font-weight:700; margin-bottom:1rem;'>🗺️ Main Menu Dashboard</h4>", unsafe_allow_html=True)
btn_col1, btn_col2, btn_col3 = st.columns(3)

with btn_col1:
    if st.button("🔬 View Code & Project Showcase", use_container_width=True, type="primary" if st.session_state.current_view == "showcase" else "secondary"):
        st.session_state.current_view = "showcase"
        st.rerun()

with btn_col2:
    if st.button(
        "🏆 Experience & Achievements",
        use_container_width=True,
        type="primary" if st.session_state.current_view == "experience" else "secondary"
    ):
        st.session_state.current_view = "experience"
        st.rerun()

with btn_col3:
    if st.button("🛠️ View Full Tech Summary", use_container_width=True, type="primary" if st.session_state.current_view == "infra" else "secondary"):
        st.session_state.current_view = "infra"
        st.rerun()

st.write("")
st.divider()

# --- ROUTING CONTROLLER ---

# VIEW 1: PROJECTS
if st.session_state.current_view == "showcase":
    st.markdown("### 🛠️ Live Projects & Code Links")
    st.write("Click any project button to open and view the raw source code on GitHub.")
    st.write("")
    
    col_l, col_r = st.columns(2, gap="large")
    
    with col_l:
        st.markdown("""
        <div class='project-card'>
            <h4 style='color:#2563eb; margin-top:0;'>1. FusionTrack AI — Multi-Sensor Pedestrian Detection System</h4>
            <p style='color:#555555; font-size:0.95rem;'>Combines infrared camera video and wave radar signals together. Uses smart filters to accurately track walking pedestrians on simple, low-power computers.</p>
            <div><span class='tech-badge'>PyTorch</span><span class='tech-badge'>YOLOv5</span><span class='tech-badge'>Object Tracking</span></div>
        </div>
        """, unsafe_allow_html=True)
        st.link_button("Open Project Code 📁", "https://github.com/prasannasavalla/", use_container_width=True)
        st.write("")
        
        st.markdown("""
        <div class='project-card'>
            <h4 style='color:#059669; margin-top:0;'>2. AgentFlow AI — Autonomous Multi-Agent Decision System</h4>
            <p style='color:#555555; font-size:0.95rem;'>Connects three independent AI agents (a Researcher, a Risk Auditor, and an Investor) together. They chat, review tech trends, and hand off reports to each other automatically.</p>
            <div><span class='tech-badge'>CrewAI</span><span class='tech-badge'>AI Agents</span><span class='tech-badge'>Auto-Workflow</span></div>
        </div>
        """, unsafe_allow_html=True)
        st.link_button("Open Project Code 📁", "https://github.com/prasannasavalla/distributed-ai-agents", use_container_width=True)
        st.write("")

        st.markdown("""
        <div class='project-card'>
            <h4 style='color:#2563eb; margin-top:0;'>3. CodeSecure AI — Intelligent Code Review & Security Analyzer</h4>
            <p style='color:#555555; font-size:0.95rem;'>A smart web server that reviews custom programming files. It checks the code syntax for bugs and security flaws instantly, presenting metrics on a dashboard.</p>
            <div><span class='tech-badge'>FastAPI Server</span><span class='tech-badge'>Web Development</span><span class='tech-badge'>Security Check</span></div>
        </div>
        """, unsafe_allow_html=True)
        st.link_button("Open Project Code 📁", "https://github.com/prasannasavalla/ai-fullstack-reviewer", use_container_width=True)

    with col_r:
        st.markdown("""
        <div class='project-card'>
            <h4 style='color:#7c3aed; margin-top:0;'>4. PrivateGPT Vault — Secure Offline Document Intelligence System </h4>
            <p style='color:#555555; font-size:0.95rem;'>Reads heavy company text sheets, rules, and files. Converts words into mathematical numbers and saves them locally, allowing users to ask questions safely without internet leaks.</p>
            <div><span class='tech-badge'>LangChain</span><span class='tech-badge'>ChromaDB</span><span class='tech-badge'>Offline AI</span></div>
        </div>
        """, unsafe_allow_html=True)
        st.link_button("Open Project Code 📁", "https://github.com/prasannasavalla/", use_container_width=True)
        st.write("")

        st.markdown("""
        <div class='project-card'>
            <h4 style='color:#ea580c; margin-top:0;'>5. InsightPredict AI — Predictive Analytics & Forecasting Platform</h4>
            <p style='color:#555555; font-size:0.95rem;'>Reads messy business spreadsheets, makes interactive line charts, and runs math models to predict future sales or scores, prompting an AI to write summary notes.</p>
            <div><span class='tech-badge'>Scikit-Learn</span><span class='tech-badge'>Pandas Ingestion</span><span class='tech-badge'>Interactive Charts</span></div>
        </div>
        """, unsafe_allow_html=True)
        st.link_button("Open Project Code 📁", "https://github.com/prasannasavalla/ai-insightdb", use_container_width=True)
        st.write("")

        st.markdown("""
        <div class='project-card'>
            <h4 style='color:#dc2626; margin-top:0;'>6. PredictivePulse AI — Industrial Anomaly Detection System</h4>
            <p style='color:#555555; font-size:0.95rem;'>Monitors running factory machine telemetry (like temperature and vibrations). Uses outlier math to catch unusual spikes and sound early warnings before machinery breaks down.</p>
            <div><span class='tech-badge'>Outlier Detection</span><span class='tech-badge'>Live Monitoring</span><span class='tech-badge'>Sensor Logs</span></div>
        </div>
        """, unsafe_allow_html=True)
        st.link_button("Open Project Code 📁", "https://github.com/prasannasavalla/", use_container_width=True)

# VIEW 2: LOGIC
# SECTION 2: EXPERIENCE & ACHIEVEMENTS
elif st.session_state.current_view == "experience":

    st.markdown("### 🏆 Experience, Achievements & Certifications")

    st.write("")

    ex1, ex2 = st.columns(2, gap="large")

    with ex1:

        with st.container(border=True):

            st.markdown("#### 💼 Technical Experience")

            st.write("""
            • Built AI-powered analytics and automation systems using Python and FastAPI.

            • Developed machine learning workflows for prediction, tracking, and anomaly detection.

            • Worked on computer vision systems using YOLOv5 and PyTorch.

            • Designed private offline AI systems using LangChain and ChromaDB.

            • Created real-time dashboards and monitoring systems using Streamlit.
            """)

        st.write("")

        with st.container(border=True):

            st.markdown("#### 🧠 Core Expertise")

            st.write("""
            • Artificial Intelligence

            • Computer Vision

            • Predictive Analytics

            • AI Workflow Automation

            • Offline AI Systems

            • Full Stack AI Development
            """)

    with ex2:

        with st.container(border=True):

            st.markdown("#### 📜 Certifications")

            st.write("""
            • Machine Learning Specialization

            • Deep Learning Fundamentals

            • Python for Data Science

            • Data Analytics & Visualization

            • Oracle Cloud Data Science Professional
            """)

        st.write("")

        with st.container(border=True):

            st.markdown("#### 🚀 Career Goal")

            st.write("""
            My goal is to build scalable AI systems that solve real-world business problems using machine learning, automation, and privacy-focused engineering.

            I focus on creating reliable intelligent software that combines performance, security, and automation.
            """)
    

# VIEW 3: SKILLS INFRASTRUCTURE
# SECTION 3: PROFESSIONAL TECH SUMMARY
elif st.session_state.current_view == "infra":

    st.markdown("### ⚙️ Professional Technical Summary")

    st.write(
        "A comprehensive overview of my technical stack, engineering capabilities, and AI development expertise."
    )

    st.write("")

    sk_col1, sk_col2, sk_col3 = st.columns(3, gap="large")

    # COLUMN 1
    with sk_col1:

        with st.container(border=True):

            st.markdown("#### 🧠 Artificial Intelligence & Machine Learning")

            st.markdown("""
            - Deep Learning with PyTorch & TensorFlow  
            - Computer Vision & Object Detection  
            - YOLOv5-Based Tracking Systems  
            - Predictive Modeling & Forecasting  
            - Anomaly & Outlier Detection  
            - Neural Network Training Pipelines  
            - Feature Engineering & Model Optimization  
            """)

        st.write("")

        with st.container(border=True):

            st.markdown("#### 📊 Data Science & Analytics")

            st.markdown("""
            - Data Cleaning & Transformation  
            - Exploratory Data Analysis (EDA)  
            - Predictive Analytics Workflows  
            - Pandas & NumPy Data Processing  
            - Interactive Visualization with Plotly  
            - Statistical Analysis & Reporting  
            """)

    # COLUMN 2
    with sk_col2:

        with st.container(border=True):

            st.markdown("#### ⚙️ Backend Development & APIs")

            st.markdown("""
            - FastAPI Backend Development  
            - REST API Design & Integration  
            - AI Workflow Automation  
            - Multi-Agent AI Systems  
            - Real-Time Monitoring Dashboards  
            - Secure Local AI Deployment  
            """)

        st.write("")

        with st.container(border=True):

            st.markdown("#### 🛡️ AI Infrastructure & Privacy")

            st.markdown("""
            - Offline AI Architecture  
            - LangChain & ChromaDB Pipelines  
            - Local LLM Deployment with Ollama  
            - Secure Data Processing Systems  
            - Vector Database Integration  
            - Privacy-Focused AI Engineering  
            """)

    # COLUMN 3
    with sk_col3:

        with st.container(border=True):

            st.markdown("#### 🖥️ Software Engineering & Tools")

            st.markdown("""
            - Python Application Development  
            - Git & Version Control  
            - Linux Environment Management  
            - Streamlit Application Development  
            - SQLite Database Management  
            - Conda Environment Configuration  
            """)

        st.write("")

        with st.container(border=True):

            st.markdown("#### 🚀 Professional Strengths")

            st.markdown("""
            - Problem Solving & Debugging  
            - Scalable System Design  
            - AI Automation Engineering  
            - Performance Optimization  
            - Technical Documentation  
            - Cross-Functional Collaboration  
            """)

# ==============================
# 📬 CONTACT SECTION
# ==============================

st.write("")
st.divider()

st.markdown(
    """
    <h2 style='text-align:center; color:#171717;'>
        📬 Contact Me
    </h2>

    <p style='text-align:center; color:#666666;'>
        Interested in AI engineering, machine learning, automation, or collaboration opportunities?
    </p>
    """,
    unsafe_allow_html=True
)

contact_col1, contact_col2 = st.columns([1,1], gap="large")

with contact_col1:

    st.markdown("### 🤝 Let's Connect")

    st.markdown("""
    📧 **Email:** prasannasavalla56@gmail.com  
    
    🐙 **GitHub:** [github.com/prasannasavalla](https://github.com/prasannasavalla)  
    
    📍 **Location:** Hyderabad, India  
    
    
    """)

with contact_col2:

    with st.form("contact_form"):

        name = st.text_input("Full Name")

        email = st.text_input("Email Address")

        message = st.text_area(
            "Message",
            height=150
        )

        submitted = st.form_submit_button(
            "Send Message",
            use_container_width=True
        )

        if submitted:

            st.success(
                "✅ Message submitted successfully!"
            )


# ==============================
# 🚀 PROFESSIONAL FOOTER
# ==============================
import streamlit.components.v1 as components
# ==============================
# 🚀 PROFESSIONAL FOOTER
# ==============================
st.write("")
st.divider()

st.markdown(
    """
    <center style='color:#666666; font-size:1rem; padding:12px; font-style:italic;'>
        “Innovation begins where curiosity meets code.”
    </center>
    """,
    unsafe_allow_html=True
)