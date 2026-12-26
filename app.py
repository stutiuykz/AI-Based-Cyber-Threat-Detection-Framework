import json
from pathlib import Path

import matplotlib.pyplot as plt
import streamlit as st
import pandas as pd
import numpy as np
import joblib

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="CyberGuard AI | Threat Detection",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

ROOT = Path(__file__).resolve().parent
MODEL_PATH = ROOT / "models" / "cyber_threat_model.pkl"

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background: #08111f;
    color: #e5edf7;
}

[data-testid="stSidebar"] {
    background: #101c2d;
    border-right: 1px solid #23364f;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1250px;
}

.hero {
    background: linear-gradient(120deg, #10243c, #123b55);
    border: 1px solid #24506a;
    padding: 30px;
    border-radius: 18px;
    margin-bottom: 25px;
}

.hero h1 {
    color: #f0f8ff;
    font-size: 34px;
    margin-bottom: 8px;
}

.hero p {
    color: #a9c5d8;
    font-size: 15px;
}

.metric-card {
    background: #111f32;
    border: 1px solid #263b54;
    border-radius: 15px;
    padding: 20px;
    min-height: 125px;
}

.metric-label {
    color: #9db2c9;
    font-size: 13px;
}

.metric-value {
    color: #f4f8ff;
    font-size: 30px;
    font-weight: 700;
    margin-top: 8px;
}

.section-title {
    color: #e9f4ff;
    font-size: 21px;
    font-weight: 650;
    margin-top: 25px;
    margin-bottom: 15px;
}

.info-card {
    background: #101f31;
    border: 1px solid #29435b;
    padding: 18px;
    border-radius: 14px;
}

.success-box {
    background: #102e2b;
    border: 1px solid #187a65;
    color: #8cf0cb;
    border-radius: 12px;
    padding: 15px;
}

.danger-box {
    background: #351c28;
    border: 1px solid #a43d57;
    color: #ff9aaf;
    border-radius: 12px;
    padding: 15px;
}

.stButton > button {
    background: #00a9c7;
    color: white;
    border: none;
    border-radius: 10px;
    font-weight: 650;
    padding: 10px 20px;
    width: 100%;
}

.stButton > button:hover {
    background: #008ba8;
    color: white;
}

[data-testid="stFileUploader"] {
    background: #101f31;
    border: 1px dashed #34708e;
    border-radius: 14px;
    padding: 15px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #263b54;
    border-radius: 12px;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# ---------------- MODEL LOADING ----------------

@st.cache_resource
def load_model():
    saved = joblib.load(MODEL_PATH)
    return saved["model"], saved["features"]

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.markdown("## 🛡️ CyberGuard AI")
    st.caption("NETWORK THREAT INTELLIGENCE")

    st.divider()

    st.markdown("### Navigation")
    st.markdown("🏠  Dashboard")
    st.markdown("🔍  Threat Detection")
    st.markdown("📊  Analytics")
    st.markdown("📁  Reports")

    st.divider()

    st.markdown("### System Information")
    st.markdown("**Model:** Random Forest")
    st.markdown("**Dataset:** CIC-IDS2017")
    st.markdown("**Mode:** CSV Analysis")

    st.divider()

    st.caption("Academic project demonstration")


# ---------------- HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>🛡️ Cyber Threat Detection Center</h1>
    <p>
        AI-powered network traffic analysis and
        intelligent cyber threat classification.
    </p>
    <p>SECURITY INTELLIGENCE • MACHINE LEARNING • NETWORK ANALYTICS</p>
</div>
""", unsafe_allow_html=True)


# ---------------- MODEL STATUS ----------------

if not MODEL_PATH.exists():
    st.error("Trained model not found. Please train the model first.")
    st.stop()

try:
    model, feature_names = load_model()
    st.markdown("""
    <div class="success-box">
        🟢 &nbsp; AI MODEL ONLINE — Random Forest model loaded successfully.
    </div>
    """, unsafe_allow_html=True)

except Exception as error:
    st.error(f"Model loading failed: {error}")
    st.stop()


# ---------------- TOP METRICS ----------------

st.markdown('<div class="section-title">System Overview</div>',
            unsafe_allow_html=True)

c1, c2, c3 = st.columns(3)

for col, label, value in [
    (c1, "AI MODEL", "Random Forest"),
    (c2, "FEATURES", str(len(feature_names))),
    (c3, "ANALYSIS MODE", "CSV Upload")
]:
    with col:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value" style="font-size:22px">
                {value}
            </div>
        </div>
        """, unsafe_allow_html=True)


# ---------------- MODEL PERFORMANCE ----------------

METRICS_PATH = ROOT / "models" / "model_metrics.json"

if METRICS_PATH.exists():

    with open(METRICS_PATH, "r", encoding="utf-8") as file:
        eval_metrics = json.load(file)

    st.divider()
    st.header("📊 MODEL PERFORMANCE")
    st.caption(
        "Evaluation results from the trained Random Forest model"
    )

    # Model Performance Metrics

    st.markdown("""
    <style>
    div[data-testid="stMetricValue"] {
        font-size: 26px !important;
        font-weight: 800 !important;
        white-space: nowrap !important;
    }
    </style>
    """, unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "ACCURACY",
        f"{eval_metrics['accuracy'] * 100:.2f}%"
    )

    col2.metric(
        "PRECISION",
        f"{eval_metrics['precision'] * 100:.2f}%"
    )

    col3.metric(
        "RECALL",
        f"{eval_metrics['recall'] * 100:.2f}%"
    )

    col4.metric(
        "F1 SCORE",
        f"{eval_metrics['f1_score'] * 100:.2f}%"
    )

    # Training information
    st.subheader("📁 Training Information")

    info1, info2, info3 = st.columns(3)

    info1.metric(
        "Training Records",
        f"{eval_metrics['training_records']:,}"
    )

    info2.metric(
        "Testing Records",
        f"{eval_metrics['test_records']:,}"
    )

    info3.metric(
        "Features Used",
        eval_metrics["total_features"]
    )

    # Confusion Matrix
    st.subheader("🎯 Confusion Matrix")

    st.caption(
        "Actual vs predicted network traffic classifications"
    )

    cm = eval_metrics["confusion_matrix"]

    tn, fp = cm[0]
    fn, tp = cm[1]

    # Matrix column headings
    st.markdown(
        "<div style='text-align:center;color:#00e5ff;"
        "font-weight:700;margin-bottom:10px;'>"
        "PREDICTED CLASS</div>",
        unsafe_allow_html=True
    )

    heading1, heading2, heading3 = st.columns([1, 2, 2])

    with heading2:
        st.markdown("**PREDICTED BENIGN**")

    with heading3:
        st.markdown("**PREDICTED ATTACK**")

    # Actual Benign row
    row1, row2, row3 = st.columns([1, 2, 2])

    with row1:
        st.markdown("**ACTUAL BENIGN**")

    with row2:
        st.markdown(
            f"""
            <div style="
                background:#10352f;
                border:1px solid #00c98d;
                border-radius:12px;
                padding:20px;
                text-align:center;
            ">
                <div style="color:#8cf0cb;font-size:12px;">
                    TRUE NEGATIVE
                </div>
                <div style="color:#00e5a0;font-size:30px;
                            font-weight:800;">
                    {tn:,}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with row3:
        st.markdown(
            f"""
            <div style="
                background:#351c28;
                border:1px solid #ff718e;
                border-radius:12px;
                padding:20px;
                text-align:center;
            ">
                <div style="color:#ff9aaf;font-size:12px;">
                    FALSE POSITIVE
                </div>
                <div style="color:#ff718e;font-size:30px;
                            font-weight:800;">
                    {fp:,}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.write("")

    # Actual Attack row
    row1, row2, row3 = st.columns([1, 2, 2])

    with row1:
        st.markdown("**ACTUAL ATTACK**")

    with row2:
        st.markdown(
            f"""
            <div style="
                background:#351c28;
                border:1px solid #ff718e;
                border-radius:12px;
                padding:20px;
                text-align:center;
            ">
                <div style="color:#ff9aaf;font-size:12px;">
                    FALSE NEGATIVE
                </div>
                <div style="color:#ff718e;font-size:30px;
                            font-weight:800;">
                    {fn:,}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with row3:
        st.markdown(
            f"""
            <div style="
                background:#10352f;
                border:1px solid #00c98d;
                border-radius:12px;
                padding:20px;
                text-align:center;
            ">
                <div style="color:#8cf0cb;font-size:12px;">
                    TRUE POSITIVE
                </div>
                <div style="color:#00e5a0;font-size:30px;
                            font-weight:800;">
                    {tp:,}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.caption(
        "Green = correct predictions | Pink = incorrect predictions"
    )

else:
    st.warning(
        "Model evaluation metrics not found. "
        "Run python src/train_model.py first."
    )

# ---------------- FILE UPLOAD ----------------

st.markdown('<div class="section-title">Network Traffic Analysis</div>',
            unsafe_allow_html=True)

st.markdown("""
<div class="info-card">
    Upload a network traffic CSV file to analyze its flow records
    and identify potentially malicious activity.
</div>
""", unsafe_allow_html=True)

uploaded_file = st.file_uploader(
    "Upload CIC-IDS2017 network traffic CSV",
    type=["csv"],
    help="The first 10,000 records are analyzed."
)

if uploaded_file is not None:

    try:
        data = pd.read_csv(uploaded_file, nrows=10000)
        data.columns = data.columns.str.strip()

        if data.empty:
            st.warning("The uploaded file contains no records.")
            st.stop()

        if "Label" in data.columns:
            data = data.drop(columns=["Label"])

        missing_features = [
            feature for feature in feature_names
            if feature not in data.columns
        ]

        if missing_features:
            st.error(
                f"CSV is missing {len(missing_features)} required "
                "model features. Please upload a compatible dataset."
            )
            st.stop()

        data = data.reindex(columns=feature_names)
        data = data.apply(pd.to_numeric, errors="coerce")
        data = data.replace([np.inf, -np.inf], np.nan)

        st.success(
            f"File loaded successfully: {len(data):,} records ready."
        )

        with st.expander("Preview uploaded network traffic"):
            st.dataframe(data.head(10), use_container_width=True)

        if st.button("🔍 ANALYZE NETWORK TRAFFIC"):

            
            with st.spinner("AI model is analyzing network traffic..."):

                predictions = model.predict(data)
                probabilities = model.predict_proba(data)[:, 1]

                def classify_severity(probability):
                    if probability >= 70:
                        return "HIGH"
                    elif probability >= 40:
                        return "MEDIUM"
                    else:
                        return "LOW"

                results = pd.DataFrame({
                    "Record ID": range(1, len(predictions) + 1),
                    "Prediction": [
                        "Attack" if p == 1 else "Benign"
                        for p in predictions
                    ],
                    "Attack Probability (%)": (
                        probabilities * 100
                    ).round(2)
                })

                results["Threat Severity"] = (
                    results["Attack Probability (%)"].apply(classify_severity)
                )

                attacks = int((predictions == 1).sum())
                benign = int((predictions == 0).sum())
                total = len(results)

                st.session_state["results"] = results
                st.session_state["summary"] = {
                    "total": total,
                    "attacks": attacks,
                    "benign": benign
                }


        # ---------------- RESULTS ----------------

        if "results" in st.session_state:

            results = st.session_state["results"]
            summary = st.session_state["summary"]

            st.divider()

            st.markdown(
                '<div class="section-title">Detection Analytics</div>',
                unsafe_allow_html=True
            )

            a, b, c = st.columns(3)

            detection_cards = [
                (a, "TOTAL RECORDS", summary["total"], "#eaf4ff"),
                (b, "BENIGN TRAFFIC", summary["benign"], "#47dfae"),
                (c, "POTENTIAL ATTACKS", summary["attacks"], "#ff718e")
            ]

            for col, label, value, color in detection_cards:
                with col:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">{label}</div>
                        <div class="metric-value" style="color:{color}">
                            {value:,}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

            st.markdown(
                '<div class="section-title">Traffic Classification</div>',
                unsafe_allow_html=True
            )

            chart_data = pd.DataFrame({
                "Traffic Type": ["Benign", "Potential Attack"],
                "Records": [
                    summary["benign"],
                    summary["attacks"]
                ]
            }).set_index("Traffic Type")

            st.bar_chart(
                chart_data,
                color="#00b8d9"
            )

            # ---------------- NETWORK TRAFFIC DISTRIBUTION ----------------

            traffic_labels = ["Benign", "Potential Attack"]
            traffic_values = [
                summary["benign"],
                summary["attacks"]
            ]

            fig, ax = plt.subplots(figsize=(9, 3.5))
            fig.patch.set_alpha(0)
            ax.set_facecolor("none")

            bars = ax.barh(
                traffic_labels,
                traffic_values,
                color=["#00e5a0", "#ff3d81"],
                height=0.5
            )

            ax.set_xlim(0, max(1, max(traffic_values) * 1.2))
            ax.set_xlabel("Number of Records", color="#b8c7e0")
            ax.tick_params(colors="#b8c7e0", labelsize=11)

            for bar, value in zip(bars, traffic_values):
                ax.text(
                    value + max(1, max(traffic_values) * 0.015),
                    bar.get_y() + bar.get_height() / 2,
                    f"{value:,}",
                    va="center",
                    color="white",
                    fontsize=11,
                    fontweight="bold"
                )

            for spine in ax.spines.values():
                spine.set_visible(False)

            ax.grid(axis="x", alpha=0.15)
            ax.set_axisbelow(True)

            plt.tight_layout()
            st.pyplot(fig, use_container_width=True)
            plt.close(fig)

# ---------------- THREAT SEVERITY ANALYTICS ----------------

            st.markdown(
                '<div class="section-title">⚡ Threat Severity Analytics</div>',
                unsafe_allow_html=True
            )

            severity_counts = (
                results["Threat Severity"]
                .value_counts()
                .reindex(["LOW", "MEDIUM", "HIGH"], fill_value=0)
            )

            s1, s2, s3 = st.columns(3)

            for col, label, value, color in [
                (s1, "LOW RISK", severity_counts["LOW"], "#00e5a0"),
                (s2, "MEDIUM RISK", severity_counts["MEDIUM"], "#ffbd4a"),
                (s3, "HIGH RISK", severity_counts["HIGH"], "#ff3d81")
            ]:
                with col:
                    st.markdown(f"""
                    <div class="metric-card">
                        <div class="metric-label">{label}</div>
                        <div class="metric-value" style="color:{color}">
                            {value:,}
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

            st.markdown("#### Severity Distribution")

            severity_chart = severity_counts.rename_axis(
                "Threat Severity"
            ).to_frame("Records")

            st.bar_chart(severity_chart)

            # Show only predicted attack records
            st.markdown("#### 🚨 Suspicious Network Records")

            suspicious_records = results[
                results["Prediction"] == "Attack"
            ].sort_values(
                "Attack Probability (%)",
                ascending=False
            )

            if not suspicious_records.empty:
                st.dataframe(
                    suspicious_records,
                    use_container_width=True,
                    hide_index=True
                )
            else:
                st.success("No suspicious records predicted.")

            
# ---------------- AI THREAT PROBABILITY GAUGE ----------------

            st.markdown(
                '<div class="section-title">🎯 AI Threat Probability Gauge</div>',
                unsafe_allow_html=True
            )

            highest_risk = float(
                results["Attack Probability (%)"].max()
            )

            if highest_risk >= 70:
                risk_label = "HIGH RISK"
                risk_color = "#ff3d81"
            elif highest_risk >= 40:
                risk_label = "MEDIUM RISK"
                risk_color = "#ffbd4a"
            else:
                risk_label = "LOW RISK"
                risk_color = "#00e5a0"

            g1, g2 = st.columns([2, 1])

            with g1:
                st.markdown(f"""
                <div class="metric-card">
                    <div class="metric-label">HIGHEST MODEL-ESTIMATED ATTACK PROBABILITY</div>
                    <div style="
                        font-size:38px;
                        font-weight:800;
                        color:{risk_color};
                        margin-top:12px;
                    ">
                        {highest_risk:.2f}%
                    </div>
                    <div style="color:{risk_color};font-weight:700;">
                        {risk_label}
                    </div>
                </div>
                """, unsafe_allow_html=True)

                st.progress(min(100, max(0, int(highest_risk))))

            with g2:
                st.metric(
                    "Highest Risk Score",
                    f"{highest_risk:.2f}%"
                )

            st.caption(
                "This indicator shows the highest model-estimated attack "
                "probability among the uploaded records. It is not a confirmed attack."
            )


            if summary["attacks"] > 0:
                st.markdown(f"""
                <div class="danger-box">
                    ⚠️ &nbsp; <b>{summary["attacks"]} potential
                    attack records detected.</b><br>
                    Review the prediction details below.
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown("""
                <div class="success-box">
                    ✅ &nbsp; No attacks were predicted in this upload.
                </div>
                """, unsafe_allow_html=True)

            st.markdown(
                '<div class="section-title">Prediction Details</div>',
                unsafe_allow_html=True
            )

            st.dataframe(
                results[
                    [
                        "Prediction",
                        "Attack Probability (%)",
                        "Threat Severity"
                    ]
                ],
                use_container_width=True,
                hide_index=True
            )

            report = results.to_csv(index=False).encode("utf-8")

            st.download_button(
                "📥 DOWNLOAD DETECTION REPORT",
                data=report,
                file_name="cyber_threat_detection_report.csv",
                mime="text/csv"
            )

    except Exception as error:
        st.error(f"Unable to analyze the uploaded file: {error}")


# ---------------- FOOTER ----------------

st.divider()

st.markdown("""

<style>
@import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@500;600;700&family=Inter:wght@400;500;600;700&display=swap');

:root {
    --bg: #080b18;
    --panel: #11162b;
    --panel2: #171d38;
    --cyan: #00e5ff;
    --purple: #a855f7;
    --text: #edf2ff;
    --muted: #929bb8;
}

.stApp {
    background:
        radial-gradient(ellipse at 15% 0%, #17234b 0%, transparent 42%),
        radial-gradient(ellipse at 90% 15%, #29164b 0%, transparent 35%),
        var(--bg);
    color: var(--text);
    font-family: 'Inter', sans-serif;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #10152b, #0a0e1d);
    border-right: 1px solid #34305f;
}

[data-testid="stSidebar"] * {
    color: var(--text);
}

h1, h2, h3 {
    color: #f3f5ff !important;
}

.hero {
    padding: 28px;
    border: 1px solid #5540a8;
    border-radius: 18px;
    background: linear-gradient(120deg, #151d3d, #24153d);
    box-shadow: 0 0 22px #6545bd35, inset 0 0 20px #00e5ff0b;
    margin-bottom: 24px;
}

.hero h1 {
    font-family: 'Orbitron', sans-serif;
    color: var(--cyan) !important;
    text-shadow: 0 0 14px #00e5ff65;
    letter-spacing: 1px;
}

.metric-card {
    background: linear-gradient(145deg, #171e3a, #111528);
    border: 1px solid #494080;
    border-radius: 15px;
    padding: 20px;
    box-shadow: 0 0 16px #7c3aed20;
    transition: 0.2s ease;
}

.metric-card:hover {
    border-color: var(--cyan);
    box-shadow: 0 0 20px #00e5ff35;
}

.metric-card h3 {
    color: var(--muted) !important;
    font-size: 13px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.metric-card p {
    color: var(--cyan);
    font-family: 'Orbitron', sans-serif;
    font-size: 27px;
    font-weight: 700;
    margin: 5px 0 0;
}

.info-card, .success-box, .danger-box {
    padding: 18px;
    border-radius: 14px;
    background: var(--panel);
    margin: 12px 0;
}

.info-card {
    border: 1px solid #5540a8;
}

.success-box {
    border: 1px solid #00c98d;
    box-shadow: 0 0 14px #00c98d20;
}

.danger-box {
    border: 1px solid #ff3d81;
    box-shadow: 0 0 16px #ff3d8125;
}

.stButton > button {
    background: linear-gradient(100deg, #087eff, #873bdb);
    color: white;
    border: 1px solid #8c6aff;
    border-radius: 10px;
    font-weight: 700;
    box-shadow: 0 0 14px #7045d944;
}

.stButton > button:hover {
    border-color: var(--cyan);
    color: white;
    box-shadow: 0 0 20px #00e5ff55;
}

[data-testid="stFileUploader"] {
    background: #11172c;
    border: 1px dashed #7956c9;
    border-radius: 14px;
    padding: 14px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #42366e;
    border-radius: 12px;
    overflow: hidden;
}

.stTabs [data-baseweb="tab"] {
    color: #b9c1dc;
}

.stTabs [aria-selected="true"] {
    color: var(--cyan) !important;
    border-bottom-color: var(--cyan) !important;
}

hr {
    border-color: #34305f;
}

footer {
    visibility: hidden;
}

/* Blend Streamlit's top bar into the dashboard */
header[data-testid="stHeader"] {
    background: transparent !important;
}

/* Remove the dark toolbar background */
div[data-testid="stToolbar"] {
    background: transparent !important;
}

/* Hide the Deploy button */
[data-testid="stAppDeployButton"] {
    display: none !important;
}
/* Make the complete Streamlit header transparent */
header[data-testid="stHeader"] {
    background: transparent !important;
    box-shadow: none !important;
}

/* Remove the toolbar's background */
div[data-testid="stToolbar"] {
    background: transparent !important;
}

/* RESTORE the Deploy button */
[data-testid="stAppDeployButton"] {
    display: flex !important;
    visibility: visible !important;
    opacity: 1 !important;
    background: transparent !important;
    color: #eaf4ff !important;
    border: none !important;
}

/* Keep Deploy button text and icon visible */
[data-testid="stAppDeployButton"] button {
    color: #eaf4ff !important;
    background: transparent !important;
}

/* Keep the header area above the dashboard */
header[data-testid="stHeader"] {
    z-index: 999 !important;
}
</style>

""", unsafe_allow_html=True)
