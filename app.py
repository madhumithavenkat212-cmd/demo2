import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from textwrap import dedent

from detector import AnomalyDetector


# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="ANOMALY-X | AI Security Center",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# HTML HELPER
# ============================================================

def ui(html):
    st.html(dedent(html))


# ============================================================
# GLOBAL CSS
# ============================================================

st.markdown(
    """
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600;700&display=swap');


/* =========================
   GLOBAL
========================= */

html, body, [class*="css"] {
    font-family: Inter, sans-serif;
}

.stApp {
    background:
        radial-gradient(
            circle at 80% 0%,
            rgba(0,255,136,0.07),
            transparent 30%
        ),
        radial-gradient(
            circle at 10% 100%,
            rgba(0,160,100,0.04),
            transparent 30%
        ),
        #030708;

    color: #e8f4ee;
}

header[data-testid="stHeader"] {
    background: rgba(3,7,8,0.95);
}

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

.block-container {
    max-width: 100%;
    padding: 1.2rem 1.5rem 2rem 1.5rem;
}


/* =========================
   SIDEBAR
========================= */

section[data-testid="stSidebar"] {
    background:
        linear-gradient(
            180deg,
            #040a09,
            #020605
        );

    border-right: 1px solid #123125;
}

section[data-testid="stSidebar"] > div {
    padding-top: 1rem;
}


/* =========================
   BRAND
========================= */

.brand-wrap {
    display: flex;
    align-items: center;
    gap: 13px;
    padding: 5px 0 18px 0;
}

.shield {
    width: 48px;
    height: 48px;

    border: 1px solid #00ff88;
    border-radius: 13px;

    display: flex;
    align-items: center;
    justify-content: center;

    color: #00ff88;
    font-size: 25px;

    background: #06100c;

    box-shadow:
        0 0 20px rgba(0,255,136,0.15);
}

.brand {
    color: white;
    font-size: 25px;
    line-height: 1;
    font-weight: 800;
    letter-spacing: 2px;
}

.brand-sub {
    color: #00ff88;

    font-family:
        "JetBrains Mono",
        monospace;

    font-size: 9px;

    letter-spacing: 1px;

    margin-top: 6px;
}


/* =========================
   NAVIGATION
========================= */

.nav-label {
    color: #486257;

    font-family:
        "JetBrains Mono",
        monospace;

    font-size: 10px;

    letter-spacing: 2px;

    margin: 18px 0 8px;
}


/* =========================
   TOP STATUS BAR
========================= */

.topbar {
    display: grid;

    grid-template-columns:
        1.4fr
        1fr
        1fr
        1fr
        1fr
        1.2fr;

    gap: 8px;

    margin-bottom: 16px;
}

.top-cell {
    min-height: 65px;

    border: 1px solid #163a2c;

    background:
        linear-gradient(
            145deg,
            #081310,
            #050a09
        );

    border-radius: 10px;

    padding: 12px 14px;
}

.top-title {
    color: #6f887b;

    font:
        10px
        "JetBrains Mono",
        monospace;

    letter-spacing: 1px;
}

.top-value {
    color: #00ff88;

    font:
        700 16px
        "JetBrains Mono",
        monospace;

    margin-top: 7px;
}

.top-danger {
    color: #ff3150;
}


/* =========================
   PAGE TITLE
========================= */

.page-title {
    color: white;

    font-size: 26px;

    font-weight: 800;

    letter-spacing: 1px;
}

.page-sub {
    color: #60796d;

    font:
        11px
        "JetBrains Mono",
        monospace;

    margin-top: 5px;

    margin-bottom: 16px;
}


/* =========================
   METRIC CARDS
========================= */

.metric {
    border: 1px solid #163a2c;

    background:
        linear-gradient(
            145deg,
            #091310,
            #050a09
        );

    border-radius: 11px;

    padding: 15px;

    min-height: 115px;

    position: relative;

    overflow: hidden;
}

.metric::after {
    content: "";

    position: absolute;

    left: 0;
    right: 0;
    bottom: 0;

    height: 2px;

    background: #00ff88;
}

.metric.yellow::after {
    background: #ffd21c;
}

.metric.orange::after {
    background: #ff8b00;
}

.metric.red::after {
    background: #ff3150;
}

.metric-title {
    color: #789087;

    font:
        10px
        "JetBrains Mono",
        monospace;

    letter-spacing: 1px;
}

.metric-value {
    color: white;

    font:
        700 30px
        "JetBrains Mono",
        monospace;

    margin-top: 7px;
}

.metric.green .metric-value {
    color: #00ff88;
}

.metric.yellow .metric-value {
    color: #ffd21c;
}

.metric.orange .metric-value {
    color: #ff8b00;
}

.metric.red .metric-value {
    color: #ff3150;
}

.metric-foot {
    color: #536a60;

    font:
        10px
        "JetBrains Mono",
        monospace;

    margin-top: 5px;
}


/* =========================
   PANELS
========================= */

.panel {
    border: 1px solid #163a2c;

    background:
        linear-gradient(
            145deg,
            rgba(8,17,14,0.96),
            rgba(4,9,8,0.96)
        );

    border-radius: 11px;

    padding: 17px;

    height: 100%;
}

.panel-head {
    display: flex;

    align-items: center;

    justify-content: space-between;

    margin-bottom: 13px;
}

.panel-title {
    color: #00ff88;

    font:
        700 13px
        "JetBrains Mono",
        monospace;

    letter-spacing: 1px;
}

.panel-title.red {
    color: #ff3150;
}

.panel-title.yellow {
    color: #ffd21c;
}

.panel-tag {
    color: #587267;

    font:
        9px
        "JetBrains Mono",
        monospace;
}


/* =========================
   SECURITY FEED
========================= */

.feed-head,
.feed-row {

    display: grid;

    grid-template-columns:
        75px
        125px
        1fr
        70px
        88px;

    gap: 8px;

    align-items: center;
}

.feed-head {

    color: #4d685c;

    font:
        9px
        "JetBrains Mono",
        monospace;

    padding:
        0 9px 8px;

    border-bottom:
        1px solid #10261d;
}

.feed-row {

    color: #b9c9c1;

    font:
        10px
        "JetBrains Mono",
        monospace;

    padding:
        10px 9px;

    border-bottom:
        1px solid #0d2119;
}

.feed-row:hover {
    background: #0b1713;
}

.feed-row.critical {

    background:
        rgba(255,49,80,0.055);

    border-left:
        2px solid #ff3150;
}


/* =========================
   RISK COLORS
========================= */

.risk-normal {
    color: #00ff00;
}

.risk-low {
    color: #ffff00;
}

.risk-high {
    color: #ff0000;
}

.risk-critical {
    color: #800080;

    font-weight: 700;
}


/* =========================
   THREAT PANEL
========================= */

.threat {

    border:
        1px solid
        rgba(255,49,80,0.38);

    background:

        radial-gradient(
            circle at 85% 10%,
            rgba(255,49,80,0.08),
            transparent 32%
        ),

        #090809;

    border-radius: 11px;

    padding: 18px;
}

.threat-grid {

    display: grid;

    grid-template-columns:
        115px
        1fr
        1fr;

    gap: 18px;
}

.avatar {

    width: 76px;
    height: 76px;

    border-radius: 50%;

    border:
        1px solid
        #8d2433;

    display: flex;

    align-items: center;
    justify-content: center;

    color: #ff3150;

    font-size: 34px;

    background: #16090c;

    margin-bottom: 12px;
}

.small-label {

    color: #667c72;

    font:
        9px
        "JetBrains Mono",
        monospace;

    letter-spacing: 1px;
}

.big-user {

    color: white;

    font:
        700 16px
        "JetBrains Mono",
        monospace;

    margin-top: 4px;
}

.risk-big {

    color: #ff3150;

    font:
        700 42px
        "JetBrains Mono",
        monospace;

    line-height: 1;

    margin-top: 8px;
}

.info {

    padding: 5px 0;

    color: #b7c6bf;

    font:
        10px
        "JetBrains Mono",
        monospace;
}

.info b {
    color: white;
    font-weight: 500;
}

.reason {

    color: #c1cec8;

    font:
        10px
        "JetBrains Mono",
        monospace;

    padding: 7px 0;
}

.reason span {

    color: #ff3150;

    margin-right: 6px;
}


/* =========================
   HUMAN FIREWALL
========================= */

.firewall {

    border:
        1px solid
        #5a430e;

    background:
        linear-gradient(
            145deg,
            #100e07,
            #080908
        );

    border-radius: 11px;

    padding: 18px;
}

.firewall-title {

    color: white;

    font-size: 16px;

    font-weight: 700;
}

.firewall-copy {

    color: #71867b;

    font:
        10px
        "JetBrains Mono",
        monospace;

    margin-top: 7px;
}


/* =========================
   SYSTEM LOG
========================= */

.log {

    border:
        1px solid
        #123025;

    background: #020504;

    border-radius: 10px;

    padding: 14px;

    color: #00ff88;

    font:
        10px/1.8
        "JetBrains Mono",
        monospace;
}


/* =========================
   BUTTONS
========================= */

.stButton > button {

    width: 100%;

    background: #07110d;

    color: #d9eee4;

    border:
        1px solid
        #24533f;

    border-radius: 8px;

    font:
        600 11px
        "JetBrains Mono",
        monospace;

    min-height: 38px;
}

.stButton > button:hover {

    border-color: #00ff88;

    color: white;

    box-shadow:
        0 0 16px
        rgba(0,255,136,0.13);
}


/* =========================
   DATAFRAME
========================= */

[data-testid="stDataFrame"] {

    border:
        1px solid
        #163a2c;
}


/* =========================
   RESPONSIVE
========================= */

@media(max-width:1100px) {

    .topbar {

        grid-template-columns:
            repeat(3,1fr);
    }

    .threat-grid {

        grid-template-columns:
            1fr 1fr;
    }
}

</style>
""",
unsafe_allow_html=True
)
# ============================================================
# ANOMALY-X LOGIN SYSTEM
# ============================================================



# ------------------------------------------------------------
# DEMO CREDENTIALS
# ------------------------------------------------------------

DEMO_USERNAME = "admin"
DEMO_PASSWORD = "anomalyx"

# ------------------------------------------------------------
# SESSION
# ------------------------------------------------------------

if "authenticated" not in st.session_state:
    st.session_state.authenticated = False


# ============================================================
# LOGIN PAGE
# ============================================================

if not st.session_state.authenticated:

    # ---------- LOGIN CSS ----------

    st.markdown("""
    <style>

    /* Remove Streamlit top spacing */
    .block-container {
        padding-top: 2rem !important;
        max-width: 1000px !important;
    }

    /* Background */
    .stApp {
        background:
            radial-gradient(
                circle at 50% 20%,
                rgba(0,255,136,0.08),
                transparent 35%
            ),
            linear-gradient(
                135deg,
                #020504 0%,
                #06100b 50%,
                #020403 100%
            );
    }

    /* Login wrapper */
    .login-wrapper {
        display: flex;
        justify-content: center;
        align-items: center;
        min-height: 72vh;
    }

    /* Main card */
    .login-card {
        width: 440px;
        padding: 42px 42px 35px 42px;

        background:
            linear-gradient(
                145deg,
                rgba(10,25,18,0.98),
                rgba(3,10,7,0.98)
            );

        border: 1px solid rgba(0,255,136,0.28);

        border-radius: 22px;

        box-shadow:
            0 0 60px rgba(0,255,136,0.08),
            inset 0 0 30px rgba(0,255,136,0.025);

        text-align: center;
    }

    /* Shield */
    .shield {
        width: 82px;
        height: 82px;

        margin: 0 auto 22px auto;

        border-radius: 50%;

        display: flex;
        align-items: center;
        justify-content: center;

        background:
            radial-gradient(
                circle,
                rgba(0,255,136,0.16),
                rgba(0,255,136,0.02)
            );

        border: 1px solid #00ff88;

        box-shadow:
            0 0 25px rgba(0,255,136,0.20);

        font-size: 38px;
    }

    /* Title */
    .login-title {
        color: #ffffff;

        font-family:
            "Segoe UI",
            sans-serif;

        font-size: 32px;

        font-weight: 800;

        letter-spacing: 5px;

        margin-bottom: 8px;
    }

    /* Subtitle */
    .login-subtitle {
        color: #00ff88;

        font-family:
            "Consolas",
            monospace;

        font-size: 11px;

        letter-spacing: 2.5px;

        margin-bottom: 28px;
    }

    /* Status */
    .security-status {
        margin-top: 24px;

        padding: 10px;

        border-top: 1px solid rgba(0,255,136,0.10);

        color: #668278;

        font-family:
            "Consolas",
            monospace;

        font-size: 10px;

        letter-spacing: 1px;
    }

    .status-dot {
        color: #00ff88;
    }

    /* Streamlit labels */
    label {
        color: #9bb5a8 !important;

        font-family:
            "Consolas",
            monospace !important;

        font-size: 11px !important;

        letter-spacing: 1px !important;
    }

    /* Input */
    div[data-baseweb="input"] {
        background: #050b08 !important;

        border: 1px solid #173d2b !important;

        border-radius: 10px !important;
    }

    div[data-baseweb="input"]:focus-within {
        border: 1px solid #00ff88 !important;

        box-shadow:
            0 0 12px rgba(0,255,136,0.12) !important;
    }

    input {
        color: #000000 !important;
        background: transparent !important;
    }

    /* Login button */
    div.stButton > button {

        width: 100%;

        margin-top: 15px;

        height: 48px;

        border-radius: 10px;

        border: 1px solid #00ff88;

        background:
            linear-gradient(
                90deg,
                #07351f,
                #09552f
            );

        color: #00ff88;

        font-family:
            "Consolas",
            monospace;

        font-weight: 700;

        letter-spacing: 1.5px;

        transition: 0.2s;
    }

    div.stButton > button:hover {

        background: #00ff88;

        color: #031009;

        box-shadow:
            0 0 25px rgba(0,255,136,0.25);
    }

    /* Error */
    div[data-testid="stAlert"] {
        border-radius: 10px;
    }

    </style>
    """, unsafe_allow_html=True)


    # ---------- LOGIN HEADER ----------

    st.html("""
    <div class="login-wrapper">

        <div class="login-card">

            <div class="shield">
                🛡️
            </div>

            <div class="login-title">
                ANOMALY-X
            </div>

            <div class="login-subtitle">
                AI BEHAVIORAL DEFENSE SYSTEM
            </div>

        </div>

    </div>
    """)


    # ---------- LOGIN FORM ----------

    username = st.text_input(
        "OPERATOR ID",
        placeholder="Enter operator ID",
        key="operator_id"
    )

    password = st.text_input(
        "ACCESS KEY",
        type="password",
        placeholder="Enter access key",
        key="access_key"
    )


    # ---------- AUTHENTICATE ----------

    if st.button(
        "🔐  AUTHENTICATE OPERATOR",
        use_container_width=True
    ):

        # Remove accidental spaces from username
        entered_username = username.strip()

        # Check credentials
        if (
            entered_username == DEMO_USERNAME
            and password == DEMO_PASSWORD
        ):

            st.session_state.authenticated = True

            st.success("ACCESS GRANTED")

            st.rerun()

        else:

            st.error(
                "ACCESS DENIED — Invalid operator credentials."
            )


    # ---------- SECURITY STATUS ----------

    st.html("""
    <div class="security-status">

        <span class="status-dot">●</span>
        SECURE CHANNEL ACTIVE

        &nbsp;&nbsp; | &nbsp;&nbsp;

        AI CORE READY

        &nbsp;&nbsp; | &nbsp;&nbsp;

        AUTHENTICATION REQUIRED

    </div>
    """)


    # IMPORTANT
    # Do not show dashboard until login succeeds
    st.stop()

# ============================================================
# LOAD DATA
# ============================================================

@st.cache_data
def load_data():

    return pd.read_csv(
        "security_events.csv"
    )


# ============================================================
# LOAD AI MODEL
# ============================================================

@st.cache_resource
def get_detector(data):

    detector = AnomalyDetector()

    detector.train(data)

    return detector


data = load_data()

detector = get_detector(data)

results = detector.analyze(data)


# ============================================================
# RISK CALIBRATION
# ============================================================

def calibrated_risk(row):

    score = float(
        row["risk_score"]
    )

    if row["prediction"] == -1:

        score = max(
            score,
            72
        )

        if (
            row["hour"] <= 5
            or
            row["hour"] >= 22
        ):

            if (
                row["device_known"] == 0
                and
                row["location_known"] == 0
            ):

                score = max(
                    score,
                    88
                )

        if (
            row["ip_risk"] >= 0.85
            and
            row["failed_attempts"] >= 3
        ):

            score = max(
                score,
                94
            )

    else:

        score = min(
            score,
            58
        )

    return round(
        min(
            max(
                score,
                0
            ),
            100
        ),
        1
    )


results["risk_score"] = results.apply(
    calibrated_risk,
    axis=1
)


# ============================================================
# RISK LEVEL
# ============================================================

def risk_level(score):

    if score < 30:

        return "NORMAL"

    elif score < 60:

        return "LOW"

    elif score < 80:

        return "HIGH"

    else:

        return "CRITICAL"


results["risk_level"] = (
    results["risk_score"]
    .apply(risk_level)
)


# ============================================================
# COUNTS
# ============================================================

total = len(results)

normal = int(
    (
        results["risk_level"]
        == "NORMAL"
    ).sum()
)

low = int(
    (
        results["risk_level"]
        == "LOW"
    ).sum()
)

high = int(
    (
        results["risk_level"]
        == "HIGH"
    ).sum()
)

critical = int(
    (
        results["risk_level"]
        == "CRITICAL"
    ).sum()
)

active_threats = (
    high +
    critical
)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    ui(
        """
        <div class="brand-wrap">

            <div class="shield">
                🛡️
            </div>

            <div>

                <div class="brand">
                    ANOMALY-X
                </div>

                <div class="brand-sub">
                    AI BEHAVIORAL DEFENSE
                </div>

            </div>

        </div>
        """
    )

    st.markdown(
        "---"
    )

    st.markdown(
        """
        <div class="nav-label">
            CONTROL CENTER
        </div>
        """,
        unsafe_allow_html=True
    )

    page = st.radio(
        "Navigation",

        [
            "Dashboard",
            "Live Security Feed",
            "Threat Analytics",
            "Human Firewall",
            "Attack Simulator"
        ],

        label_visibility="collapsed"
    )

    st.markdown(
        "---"
    )

    st.markdown(
        """
        <div class="nav-label">
            SYSTEM INFO
        </div>
        """,
        unsafe_allow_html=True
    )

    ui(
        f"""
        <div class="panel"
             style="padding:13px;">

            <div class="small-label">
                AI MODEL
            </div>

            <div style="
                color:#fff;
                font:11px 'JetBrains Mono';
                margin:4px 0 12px;
            ">
                ISOLATION FOREST
            </div>


            <div class="small-label">
                STATUS
            </div>

            <div style="
                color:#00ff88;
                font:11px 'JetBrains Mono';
                margin:4px 0 12px;
            ">
                ● TRAINED & ACTIVE
            </div>


            <div class="small-label">
                DATA SOURCE
            </div>

            <div style="
                color:#fff;
                font:10px 'JetBrains Mono';
                margin:4px 0 12px;
            ">
                SECURITY EVENTS
            </div>


            <div class="small-label">
                EVENTS
            </div>

            <div style="
                color:#fff;
                font:18px 'JetBrains Mono';
                margin-top:4px;
            ">
                {total}
            </div>

        </div>
        """
    )

    st.caption(
        "ANOMALY-X v1.0 • HACKATHON PROTOTYPE"
    )
    


# ============================================================
# TOP STATUS BAR
# ============================================================

ui(
    f"""
    <div class="topbar">

        <div class="top-cell">

            <div class="top-title">
                SYSTEM
            </div>

            <div class="top-value">
                ● ONLINE
            </div>

        </div>


        <div class="top-cell">

            <div class="top-title">
                AI ENGINE
            </div>

            <div class="top-value">
                ● ACTIVE
            </div>

        </div>


        <div class="top-cell">

            <div class="top-title">
                THREAT LEVEL
            </div>

            <div class="top-value top-danger">
                ● HIGH
            </div>

        </div>


        <div class="top-cell">

            <div class="top-title">
                ACTIVE THREATS
            </div>

            <div class="top-value top-danger">
                {active_threats}
            </div>

        </div>


        <div class="top-cell">

            <div class="top-title">
                MODEL
            </div>

            <div class="top-value">
                IF-200
            </div>

        </div>


        <div class="top-cell">

            <div class="top-title">
                MONITOR
            </div>

            <div class="top-value">
                LIVE
            </div>

        </div>

    </div>
    """
)


# ============================================================
# TITLE
# ============================================================

ui(
    """
    <div class="page-title">
        Security Operations Center
    </div>

    <div class="page-sub">
        BEHAVIORAL ANOMALY MONITORING //
        ZERO-TRUST DECISION LAYER
    </div>
    """
)


# ============================================================
# METRIC CARDS
# ============================================================

columns = st.columns(
    5
)

metrics = [

    (
        "TOTAL EVENTS",
        total,
        "AI monitored",
        ""
    ),

    (
        "NORMAL",
        normal,
        "baseline behavior",
        "green"
    ),

    (
        "LOW RISK",
        low,
        "monitor",
        "yellow"
    ),

    (
        "HIGH RISK",
        high,
        "investigate",
        "orange"
    ),

    (
        "CRITICAL",
        critical,
        "human review",
        "red"
    )
]


for col, metric in zip(
    columns,
    metrics
):

    title, value, foot, color_class = metric

    with col:

        ui(
            f"""
            <div class="metric {color_class}">

                <div class="metric-title">
                    {title}
                </div>

                <div class="metric-value">
                    {value}
                </div>

                <div class="metric-foot">
                    {foot}
                </div>

            </div>
            """
        )


st.write("")


# ============================================================
# DASHBOARD
# ============================================================

if page == "Dashboard":

    left, right = st.columns(
        [1.05, 1]
    )


    # ========================================================
    # LIVE SECURITY FEED
    # ========================================================

    with left:

        ui(
            """
            <div class="panel">

                <div class="panel-head">

                    <div class="panel-title">
                        ◉ LIVE SECURITY FEED
                    </div>

                    <div class="panel-tag">
                        AUTO-MONITORING
                    </div>

                </div>


                <div class="feed-head">

                    <span>TIME</span>
                    <span>USER</span>
                    <span>EVENT</span>
                    <span>SCORE</span>
                    <span>STATUS</span>

                </div>
            """
        )


        feed = (
            results
            .sort_values(
                "risk_score",
                ascending=False
            )
            .head(10)
        )


        for _, row in feed.iterrows():

            status_class = (
                row["risk_level"]
                .lower()
            )

            critical_class = (
                "critical"
                if row["risk_level"]
                == "CRITICAL"
                else ""
            )

            ui(
                f"""
                <div class="feed-row {critical_class}">

                    <span>
                        {datetime.now().strftime("%H:%M:%S")}
                    </span>

                    <span>
                        {row["user"]}
                    </span>

                    <span>
                        LOGIN ACTIVITY
                    </span>

                    <span>
                        {row["risk_score"]:.0f}
                    </span>

                    <span class="risk-{status_class}">
                        ● {row["risk_level"]}
                    </span>

                </div>
                """
            )


        ui(
            """
            </div>
            """
        )


    # ========================================================
    # ACTIVE THREAT
    # ========================================================

    with right:

        threat = (
            results
            .sort_values(
                "risk_score",
                ascending=False
            )
            .iloc[0]
        )


        ui(
            f"""
            <div class="threat">

                <div class="panel-head">

                    <div class="panel-title red">
                        ⚠ ACTIVE THREAT DETAILS
                    </div>

                    <div class="panel-tag">
                        AI SELECTED
                    </div>

                </div>


                <div class="threat-grid">


                    <div>

                        <div class="avatar">
                            ☠
                        </div>


                        <div class="small-label">
                            USER
                        </div>

                        <div class="big-user">
                            {threat["user"]}
                        </div>


                        <div
                            class="small-label"
                            style="margin-top:16px;"
                        >
                            RISK SCORE
                        </div>


                        <div class="risk-big">
                            {threat["risk_score"]:.0f}
                            <span
                                style="
                                font-size:14px;
                                color:#765f63;
                                "
                            >
                                /100
                            </span>
                        </div>


                        <div
                            style="
                            color:#ff3150;
                            font:
                            700 10px
                            'JetBrains Mono';
                            margin-top:5px;
                            "
                        >
                            ● {threat["risk_level"]}
                        </div>

                    </div>


                    <div>

                        <div class="small-label">
                            EVENT TELEMETRY
                        </div>


                        <div class="info">
                            ◷ TIME
                            <b>
                                {int(threat["hour"]):02d}:00
                            </b>
                        </div>


                        <div class="info">
                            ⌖ LOCATION
                            <b>
                                {
                                    "Known"
                                    if threat["location_known"]
                                    else
                                    "Unknown"
                                }
                            </b>
                        </div>


                        <div class="info">
                            ▣ DEVICE
                            <b>
                                {
                                    "Trusted"
                                    if threat["device_known"]
                                    else
                                    "NEW DEVICE"
                                }
                            </b>
                        </div>


                        <div class="info">
                            ◎ IP RISK
                            <b>
                                {threat["ip_risk"]:.2f}
                            </b>
                        </div>


                        <div class="info">
                            ⚠ FAILED
                            <b>
                                {int(threat["failed_attempts"])}
                            </b>
                        </div>


                        <div class="info">
                            ◷ SESSION
                            <b>
                                {int(threat["session_duration"])}
                                min
                            </b>
                        </div>

                    </div>


                    <div>

                        <div class="small-label">
                            ANOMALY REASONS
                        </div>


                        <div class="reason">
                            <span>⚠</span>
                            Login timing deviation
                        </div>


                        <div class="reason">
                            <span>⚠</span>
                            {
                                "New device detected"
                                if not threat["device_known"]
                                else
                                "Device matches baseline"
                            }
                        </div>


                        <div class="reason">
                            <span>⚠</span>
                            {
                                "Unusual location"
                                if not threat["location_known"]
                                else
                                "Location matches baseline"
                            }
                        </div>


                        <div class="reason">
                            <span>⚠</span>
                            IP risk:
                            {threat["ip_risk"]:.2f}
                        </div>


                        <div class="reason">
                            <span>⚠</span>
                            {
                                int(
                                    threat[
                                        "failed_attempts"
                                    ]
                                )
                            }
                            failed attempts
                        </div>

                    </div>

                </div>

            </div>
            """
        )


    st.write("")


    # ========================================================
    # CHARTS
    # ========================================================

    chart1, chart2, firewall_col = st.columns(
        [1.25, .9, 1.05]
    )


    # ========================================================
    # BAR CHART
    # ========================================================

    with chart1:

        ui(
            """
            <div class="panel">

                <div class="panel-head">

                    <div class="panel-title">
                        ◉ THREAT OVERVIEW
                    </div>

                    <div class="panel-tag">
                        AI SCORES
                    </div>

                </div>
            """
        )


        chart_data = pd.DataFrame(
            {
                "Risk": [
                    "Normal",
                    "Low",
                    "High",
                    "Critical"
                ],

                "Events": [
                    normal,
                    low,
                    high,
                    critical
                ]
            }
        )


        fig = px.bar(
            chart_data,
            x="Risk",
            y="Events",
            text="Events"
        )


        fig.update_layout(

            template="plotly_dark",

            paper_bgcolor="rgba(0,0,0,0)",

            plot_bgcolor="rgba(0,0,0,0)",

            height=260,

            margin=dict(
                l=5,
                r=5,
                t=5,
                b=5
            ),

            font=dict(
                family="JetBrains Mono",
                size=10
            ),

            showlegend=False
        )


        fig.update_traces(
            marker_line_width=0
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )


        ui(
            """
            </div>
            """
        )


    # ========================================================
    # DONUT
    # ========================================================

    with chart2:

        ui(
            """
            <div class="panel">

                <div class="panel-head">

                    <div class="panel-title">
                        ◉ RISK DISTRIBUTION
                    </div>

                </div>
            """
        )


        fig2 = go.Figure(
            go.Pie(

                labels=[
                    "Normal",
                    "Low",
                    "High",
                    "Critical"
                ],

                values=[
                    normal,
                    low,
                    high,
                    critical
                ],

                hole=.68,

                textinfo="percent"
            )
        )


        fig2.update_layout(

            template="plotly_dark",

            paper_bgcolor="rgba(0,0,0,0)",

            height=260,

            margin=dict(
                l=5,
                r=5,
                t=5,
                b=5
            ),

            showlegend=True
        )


        st.plotly_chart(
            fig2,
            use_container_width=True
        )


        ui(
            """
            </div>
            """
        )


    # ========================================================
    # HUMAN FIREWALL
    # ========================================================

    with firewall_col:

        ui(
            f"""
            <div class="firewall">

                <div class="panel-head">

                    <div class="panel-title yellow">
                        ◈ HUMAN FIREWALL
                    </div>

                </div>


                <div class="firewall-title">
                    Verification required
                </div>


                <div class="firewall-copy">

                    AI flagged
                    <b style="color:#ff3150;">
                        {threat["user"]}
                    </b>

                    with a

                    <b style="color:#ff3150;">
                        {threat["risk_score"]:.0f}/100
                    </b>

                    behavioral risk.

                </div>

            </div>
            """
        )


        b1, b2, b3 = st.columns(
            3
        )


        with b1:

            if st.button(
                "✓ ALLOW",
                key="dashboard_allow"
            ):

                st.success(
                    "Event allowed."
                )


        with b2:

            if st.button(
                "◉ REVIEW",
                key="dashboard_review"
            ):

                st.warning(
                    "Event sent for review."
                )


        with b3:

            if st.button(
                "✕ BLOCK",
                key="dashboard_block"
            ):

                st.error(
                    "Event blocked."
                )


    st.write("")


    # ========================================================
    # SYSTEM LOG
    # ========================================================

    ui(
        """
        <div class="log">

            [SYSTEM]
            ANOMALY-X security core online
            <br>

            [AI]
            Isolation Forest model trained and active
            <br>

            [MONITOR]
            Behavioral event stream active
            <br>

            [FIREWALL]
            Human decision layer ready
            <br>

            [STATUS]
            Monitoring for abnormal behavior...

        </div>
        """
    )


# ============================================================
# LIVE SECURITY FEED
# ============================================================

elif page == "Live Security Feed":

    ui(
        """
        <div class="panel-head">

            <div class="panel-title">
                ◉ COMPLETE SECURITY EVENT STREAM
            </div>

            <div class="panel-tag">
                LIVE DATA
            </div>

        </div>
        """
    )


    display = results[
        [
            "user",
            "hour",
            "day",
            "device_known",
            "location_known",
            "ip_risk",
            "failed_attempts",
            "session_duration",
            "risk_score",
            "risk_level"
        ]
    ].copy()


    display["device_known"] = (
        display["device_known"]
        .map(
            {
                1: "KNOWN",
                0: "NEW"
            }
        )
    )


    display["location_known"] = (
        display["location_known"]
        .map(
            {
                1: "KNOWN",
                0: "NEW"
            }
        )
    )


    st.dataframe(
        display.sort_values(
            "risk_score",
            ascending=False
        ),

        use_container_width=True,

        height=600
    )


# ============================================================
# THREAT ANALYTICS
# ============================================================

elif page == "Threat Analytics":

    ui(
        """
        <div class="page-title">
            Threat Analytics
        </div>

        <div class="page-sub">
            AI BEHAVIORAL PATTERN ANALYSIS
        </div>
        """
    )


    a, b = st.columns(
        2
    )


    with a:

        fig = px.histogram(
            results,
            x="risk_score",
            nbins=24,
            title="Risk Score Distribution"
        )


        fig.update_layout(
            template="plotly_dark",

            paper_bgcolor="rgba(0,0,0,0)",

            plot_bgcolor="rgba(0,0,0,0)"
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )


    with b:

        fig = px.scatter(

            results,

            x="ip_risk",

            y="risk_score",

            color="risk_level",

            hover_data=[
                "user",
                "failed_attempts"
            ],

            title="IP Risk vs AI Risk"
        )


        fig.update_layout(

            template="plotly_dark",

            paper_bgcolor="rgba(0,0,0,0)",

            plot_bgcolor="rgba(0,0,0,0)"
        )


        st.plotly_chart(
            fig,
            use_container_width=True
        )


# ============================================================
# HUMAN FIREWALL
# ============================================================

elif page == "Human Firewall":

    ui(
        """
        <div class="page-title">
            Human Decision Firewall
        </div>

        <div class="page-sub">
            AI DETECTS // HUMAN DECIDES
        </div>
        """
    )


    event = (
        results
        .sort_values(
            "risk_score",
            ascending=False
        )
        .iloc[0]
    )


    ui(
        f"""
        <div class="threat">

            <div class="panel-title red">
                ⚠ HUMAN VERIFICATION REQUIRED
            </div>


            <div style="
                color:white;
                font-size:22px;
                font-weight:700;
                margin-top:10px;
            ">

                {event["user"]}

            </div>


            <div class="firewall-copy">

                AI detected abnormal
                behavioral activity.

                Risk score:

                <b style="color:#ff3150;">
                    {event["risk_score"]:.0f}/100
                </b>

            </div>

        </div>
        """
    )


    st.write("")


    a, b, c = st.columns(
        3
    )


    with a:

        if st.button(
            "✓ ALLOW EVENT",
            key="firewall_allow",
            use_container_width=True
        ):

            st.success(
                "✓ Human decision: ALLOW"
            )


    with b:

        if st.button(
            "◉ SEND FOR REVIEW",
            key="firewall_review",
            use_container_width=True
        ):

            st.warning(
                "◉ Human decision: REVIEW"
            )


    with c:

        if st.button(
            "✕ BLOCK EVENT",
            key="firewall_block",
            use_container_width=True
        ):

            st.error(
                "✕ Human decision: BLOCK"
            )


# ============================================================
# ATTACK SIMULATOR
# ============================================================

elif page == "Attack Simulator":

    ui(
        """
        <div class="page-title">
            Behavioral Attack Simulator
        </div>

        <div class="page-sub">
            SIMULATE LOGIN ACTIVITY //
            SEND IT THROUGH THE AI ENGINE
        </div>
        """
    )


    st.info(
        "Choose a scenario and send it through the same AI detection pipeline."
    )


    scenario = st.selectbox(

        "Choose attack scenario",

        [
            "Normal Login",
            "Suspicious Login",
            "Stolen Credential",
            "Insider Anomaly"
        ]
    )


    if st.button(
        "⚡ RUN AI ANALYSIS",
        use_container_width=True
    ):


        scenarios = {

            "Normal Login":
                [
                    10,
                    2,
                    1,
                    1,
                    0.08,
                    0,
                    45
                ],

            "Suspicious Login":
                [
                    2,
                    6,
                    0,
                    0,
                    0.88,
                    3,
                    4
                ],

            "Stolen Credential":
                [
                    3,
                    6,
                    0,
                    0,
                    0.97,
                    5,
                    2
                ],

            "Insider Anomaly":
                [
                    1,
                    5,
                    1,
                    1,
                    0.62,
                    2,
                    8
                ]
        }


        h, d, device, location, ip, failed, duration = (
            scenarios[scenario]
        )


        simulation = pd.DataFrame(
            [
                {
                    "user":
                        "employee_demo",

                    "hour":
                        h,

                    "day":
                        d,

                    "device_known":
                        device,

                    "location_known":
                        location,

                    "ip_risk":
                        ip,

                    "failed_attempts":
                        failed,

                    "session_duration":
                        duration
                }
            ]
        )


        raw = (
            detector
            .analyze(simulation)
            .iloc[0]
            .copy()
        )


        score = calibrated_risk(
            raw
        )


        level = risk_level(
            score
        )


        result_left, result_right = st.columns(
            2
        )


        with result_left:

            ui(
                f"""
                <div class="threat">

                    <div class="panel-title red">
                        AI ANALYSIS RESULT
                    </div>


                    <div class="small-label"
                         style="margin-top:18px;">

                        SCENARIO

                    </div>


                    <div style="
                        color:white;
                        font:
                        700 20px
                        'JetBrains Mono';
                        margin-top:5px;
                    ">

                        {scenario}

                    </div>


                    <div class="small-label"
                         style="margin-top:20px;">

                        RISK SCORE

                    </div>


                    <div class="risk-big">

                        {score:.0f}

                        <span style="
                            font-size:14px;
                            color:#765f63;
                        ">

                            /100

                        </span>

                    </div>


                    <div style="
                        color:#ff3150;
                        font:
                        700 11px
                        'JetBrains Mono';
                    ">

                        ● {level}

                    </div>

                </div>
                """
            )


        with result_right:

            ui(
                """
                <div class="panel">

                    <div class="panel-title">
                        WHY THE AI RESPONDED
                    </div>


                    <div class="reason">
                        <span>⚠</span>
                        Login timing compared
                        with learned behavior
                    </div>


                    <div class="reason">
                        <span>⚠</span>
                        Device trust evaluated
                    </div>


                    <div class="reason">
                        <span>⚠</span>
                        Location behavior evaluated
                    </div>


                    <div class="reason">
                        <span>⚠</span>
                        IP reputation evaluated
                    </div>


                    <div class="reason">
                        <span>⚠</span>
                        Authentication behavior evaluated
                    </div>

                </div>
                """
            )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    "---"
)

ui(
    """
    <div style="
        text-align:center;
        color:#3f5b4e;
        font:
        9px
        'JetBrains Mono',
        monospace;
        letter-spacing:1px;
    ">

        ANOMALY-X //
        AI BEHAVIORAL DEFENSE //
        HACKATHON PROTOTYPE

    </div>
    """
)


