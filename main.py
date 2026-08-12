import streamlit as st
import time
from task import generate_postmortem

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="Incident Postmortem Drafter",
    page_icon="🚨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------

st.markdown("""
<style>

#MainMenu{
visibility:hidden;
}

footer{
visibility:hidden;
}

header{
visibility:hidden;
}

.stApp{
background:linear-gradient(135deg,#EEF4FF,#F9FBFF,#FFFFFF);
}

/* HERO */

.hero{

background:linear-gradient(135deg,#2563EB,#1D4ED8,#4338CA);

padding:35px;

border-radius:20px;

color:white;

box-shadow:0px 10px 35px rgba(0,0,0,.18);

margin-bottom:25px;

}

.hero h1{

font-size:42px;

font-weight:bold;

margin-bottom:8px;

}

.hero p{

font-size:18px;

opacity:.95;

}

/* Cards */

.card{

background:white;

padding:25px;

border-radius:18px;

box-shadow:0px 8px 24px rgba(0,0,0,.08);

transition:.3s;

margin-bottom:20px;

}

.card:hover{

transform:translateY(-4px);

box-shadow:0px 12px 30px rgba(37,99,235,.18);

}

/* Agent Card */

.agent{

background:white;

padding:20px;

border-radius:18px;

text-align:center;

box-shadow:0px 5px 18px rgba(0,0,0,.08);

transition:.3s;

}

.agent:hover{

background:#EEF5FF;

transform:scale(1.03);

}

/* Metric */

div[data-testid="stMetric"]{

background:white;

padding:20px;

border-radius:18px;

box-shadow:0px 6px 18px rgba(0,0,0,.08);

}

/* Upload */

[data-testid="stFileUploader"]{

border:2px dashed #2563EB;

padding:18px;

border-radius:18px;

background:#F8FAFF;

}

/* Text Area */

textarea{

font-size:15px !important;

border-radius:15px !important;

}

/* Button */

.stButton>button{

width:100%;

height:55px;

border-radius:15px;

font-size:18px;

font-weight:bold;

background:linear-gradient(90deg,#2563EB,#4F46E5);

color:white;

border:none;

transition:.3s;

}

.stButton>button:hover{

transform:scale(1.02);

background:linear-gradient(90deg,#1D4ED8,#4338CA);

}

/* Sidebar */

section[data-testid="stSidebar"]{

background:linear-gradient(180deg,#0F172A,#1E293B);

color:white;

}

section[data-testid="stSidebar"] *{

color:white;

}

/* Footer */

.footer{

text-align:center;

padding:25px;

color:gray;

font-size:14px;

}

</style>

""", unsafe_allow_html=True)

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

with st.sidebar:

    st.markdown("## 🚨 Incident Dashboard")

    st.write("")

    st.success("✔ AI Multi-Agent Workflow")

    st.write("")

    st.info("""
### Workflow

📅 Timeline Parser

⬇

🔍 Root Cause Investigator

⬇

📝 Postmortem Writer
""")

    st.write("---")

    st.markdown("### 📊 Project")

    st.write("Generate professional incident postmortems automatically using AI Agents.")

    st.write("---")

    st.markdown("### ⚡ Features")

    st.write("✅ Timeline Analysis")

    st.write("✅ Root Cause Detection")

    st.write("✅ AI Report Generation")

    st.write("✅ Download Report")

# ---------------------------------------------------
# HERO
# ---------------------------------------------------

st.markdown("""

<div class="hero">

<h1>🚨 Incident Postmortem Drafter</h1>

<p>
AI-powered Multi-Agent System that converts raw incident logs into
professional postmortem reports within seconds.
</p>

</div>

""", unsafe_allow_html=True)

# ---------------------------------------------------
# DASHBOARD METRICS
# ---------------------------------------------------

m1,m2,m3,m4=st.columns(4)

with m1:

    st.metric(
        "Agents",
        "3"
    )

with m2:

    st.metric(
        "Workflow",
        "Sequential"
    )

with m3:

    st.metric(
        "Input",
        "TXT"
    )

with m4:

    st.metric(
        "Output",
        "Postmortem"
    )

st.write("")

# ---------------------------------------------------
# AI WORKFLOW
# ---------------------------------------------------

st.subheader("🤖 AI Agent Workflow")

c1,c2,c3=st.columns(3)

with c1:

    st.markdown("""

<div class="agent">

<h2>📅</h2>

<h4>Timeline Parser</h4>

<p>

Extracts and organizes

incident events

chronologically.

</p>

</div>

""",unsafe_allow_html=True)

with c2:

    st.markdown("""

<div class="agent">

<h2>🔍</h2>

<h4>Root Cause Investigator</h4>

<p>

Finds the likely

root cause using

timeline analysis.

</p>

</div>

""",unsafe_allow_html=True)

with c3:

    st.markdown("""

<div class="agent">

<h2>📝</h2>

<h4>Postmortem Writer</h4>

<p>

Generates a professional

incident report with

preventive actions.

</p>

</div>

""",unsafe_allow_html=True)

st.write("")
st.divider()

# -----------------------------
# Part 2 starts below this line
# -----------------------------
# ---------------------------------------------------
# SESSION STATE
# ---------------------------------------------------

if "incident_text" not in st.session_state:
    st.session_state.incident_text = ""

if "result" not in st.session_state:
    st.session_state.result = None

# ---------------------------------------------------
# INPUT SECTION
# ---------------------------------------------------

st.subheader("📂 Incident Timeline Input")

left, right = st.columns([2,1])

# ===================================================
# LEFT PANEL
# ===================================================

with left:

    uploaded_file = st.file_uploader(
        "Upload Incident Timeline (.txt)",
        type=["txt"]
    )

    if uploaded_file is not None:

        st.session_state.incident_text = uploaded_file.read().decode("utf-8")

        st.success("✅ File uploaded successfully.")

    elif st.session_state.incident_text == "":

        try:

            with open(
                "inputs/incident_timeline.txt",
                "r",
                encoding="utf-8"
            ) as f:

                st.session_state.incident_text = f.read()

        except FileNotFoundError:

            st.warning("Default timeline file not found.")

    incident = st.text_area(
        "📝 Edit Incident Timeline",
        value=st.session_state.incident_text,
        height=350
    )

    st.session_state.incident_text = incident

# ===================================================
# RIGHT PANEL
# ===================================================

with right:

    st.markdown("### 📊 Incident Statistics")

    line_count = len(
        [x for x in incident.split("\n") if x.strip()]
    )

    word_count = len(
        incident.split()
    )

    char_count = len(
        incident
    )

    st.metric(
        "Timeline Events",
        line_count
    )

    st.metric(
        "Words",
        word_count
    )

    st.metric(
        "Characters",
        char_count
    )

    st.info(
        """
**Supported Format**

09:00 AM - API latency increased

09:10 AM - Database overload

09:20 AM - Users reported login failures
"""
    )

st.divider()

# ---------------------------------------------------
# GENERATE BUTTON
# ---------------------------------------------------

generate = st.button(
    "🚀 Generate AI Postmortem",
    use_container_width=True
)

# ---------------------------------------------------
# REPORT GENERATION
# ---------------------------------------------------

if generate:

    if incident.strip() == "":

        st.error(
            "Please upload or enter an incident timeline."
        )

        st.stop()

    st.subheader("🤖 AI Agents Working")

    progress = st.progress(0)

    status = st.empty()

    workflow = st.empty()

    # -----------------------------
    # Agent 1
    # -----------------------------

    workflow.info("📅 Timeline Parser Started...")

    status.write("Reading timeline...")

    progress.progress(15)

    time.sleep(1)

    # -----------------------------
    # Agent 2
    # -----------------------------

    workflow.info("🔍 Root Cause Investigator Running...")

    status.write("Analyzing incident...")

    progress.progress(45)

    time.sleep(1)

    # -----------------------------
    # Agent 3
    # -----------------------------

    workflow.info("📝 Postmortem Writer Preparing Report...")

    status.write("Generating report...")

    progress.progress(80)

    time.sleep(1)

    # -----------------------------
    # Final Generation
    # -----------------------------

    result = generate_postmortem(
        incident
    )

    st.session_state.result = result

    progress.progress(100)

    workflow.success(
        "✅ All AI Agents Completed Successfully!"
    )

    status.success(
        "🎉 Professional Incident Report Generated."
    )

    

st.divider()

# ---------------------------------------------------
# PART 3 STARTS BELOW
# ---------------------------------------------------
# ---------------------------------------------------
# RESULTS SECTION
# ---------------------------------------------------

if st.session_state.result is not None:

    result = st.session_state.result

    st.write("")
    st.subheader("📄 Generated Incident Postmortem")

    # ---------------------------------------------
    # Summary Cards
    # ---------------------------------------------

    s1, s2, s3 = st.columns(3)

    with s1:
        st.success("✅ Timeline Parsed")

    with s2:
        st.info("🔍 Root Cause Identified")

    with s3:
        st.warning("📝 Report Generated")

    st.write("")

    # ---------------------------------------------
    # TABS
    # ---------------------------------------------

    tab1, tab2, tab3 = st.tabs([
        "📅 Timeline",
        "🔍 Root Cause",
        "📄 Final Report"
    ])

    # ---------------------------------------------
    # Timeline
    # ---------------------------------------------

    with tab1:

        st.markdown("## 📅 Incident Timeline")

        st.info(
            "Chronological sequence of events extracted by the Timeline Parser."
        )

        st.code(
            result["timeline"],
            language="text"
        )

    # ---------------------------------------------
    # Root Cause
    # ---------------------------------------------

    with tab2:

        st.markdown("## 🔍 Root Cause Investigation")

        st.warning(
            "Likely root cause identified by the AI Investigator."
        )

        st.markdown(result["cause"])

    # ---------------------------------------------
    # Final Report
    # ---------------------------------------------

    with tab3:

        st.markdown("## 📄 Professional Postmortem Report")

        st.success(
            "Generated by the AI Postmortem Writer."
        )

        st.markdown(result["report"])

    st.write("")

    # ---------------------------------------------
    # Download
    # ---------------------------------------------

    st.download_button(
        label="⬇ Download Incident Postmortem",
        data=result["report"],
        file_name="incident_postmortem.txt",
        mime="text/plain",
        use_container_width=True
    )

    st.write("")

    # ---------------------------------------------
    # Report Statistics
    # ---------------------------------------------

    st.subheader("📊 Report Statistics")

    c1, c2, c3 = st.columns(3)

    with c1:

        st.metric(
            "Timeline Events",
            len([
                x for x in result["timeline"].split("\n")
                if x.strip()
            ])
        )

    with c2:

        st.metric(
            "Report Words",
            len(result["report"].split())
        )

    with c3:

        st.metric(
            "Characters",
            len(result["report"])
        )

    st.write("")

    # ---------------------------------------------
    # Expanders
    # ---------------------------------------------

    with st.expander("📌 Preventive Recommendations"):

        st.markdown("""
- Improve monitoring and alerting.
- Optimize database queries.
- Configure automatic failover.
- Perform regular disaster recovery drills.
- Enable auto-scaling for high traffic.
- Conduct deployment testing before production releases.
        """)

    with st.expander("📚 Lessons Learned"):

        st.markdown("""
- Early detection significantly reduces downtime.
- Proper monitoring helps identify failures quickly.
- Rollback plans should always be prepared.
- Postmortem documentation improves future incident response.
        """)

# ---------------------------------------------------
# FOOTER
# ---------------------------------------------------

st.divider()

st.markdown(
    """
<div class="footer">

<b>🚨 Incident Postmortem Drafter</b><br>

AI Multi-Agent System for Timeline Analysis,
Root Cause Investigation, and Professional
Incident Report Generation.<br><br>

Made with ❤️ using <b>Python</b> | <b>Streamlit</b> | <b>AI Agents</b>

</div>
""",
    unsafe_allow_html=True
)