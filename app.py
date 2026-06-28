import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from analyzer import analyze_email
from predictor import predict_email

from utils import (
    find_keywords,
    count_links,
    count_emails,
    count_phone_numbers,
    uppercase_percentage,
)
# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="AI Powered Phishing Email Detector",
    page_icon="🛡️",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

html,body,[class*="css"]{
background:#0b1220;
color:white;
}

.main{
padding-top:20px;
}

.block-container{
padding-top:2rem;
padding-bottom:2rem;
}

.title{
font-size:45px;
font-weight:700;
color:#00d4ff;
text-align:center;
}

.subtitle{
font-size:18px;
text-align:center;
color:#b5c2d1;
margin-bottom:30px;
}

.resultSafe{
background:#143d26;
padding:20px;
border-radius:15px;
border:2px solid #00ff84;
}

.resultDanger{
background:#451515;
padding:20px;
border-radius:15px;
border:2px solid red;
}

.card{

background:#151d31;

padding:20px;

border-radius:15px;

margin-top:20px;

box-shadow:0px 0px 15px rgba(0,212,255,.15);

}

.stButton>button{

background:#00d4ff;

color:black;

font-weight:bold;

border-radius:10px;

width:100%;

height:50px;

font-size:18px;

}

footer{

visibility:hidden;

}

</style>
""", unsafe_allow_html=True)

# ---------------- SIDEBAR ----------------

st.sidebar.title("🛡️ Dashboard")

st.sidebar.markdown("---")

st.sidebar.success("Model Loaded")

st.sidebar.write("Dataset")

st.sidebar.info("18,650 Emails")

st.sidebar.markdown("---")

st.sidebar.subheader("👨‍💻 Project Information")

st.sidebar.write("**Student:** Panchal Harsh M.")

st.sidebar.write("**Enrollment No.:** 246170341038")

st.sidebar.write("**Department:** Automation & Robotics")

st.sidebar.write("**College:** Government Polytechnic Ahmedabad")

st.sidebar.write("**Academic Year:** 2025-26")

# ---------------- TITLE ----------------

st.markdown("<div class='title'>AI Powered Phishing Email Detector</div>",unsafe_allow_html=True)

st.markdown("<div class='subtitle'>Detect phishing emails using Artificial Intelligence</div>",unsafe_allow_html=True)

# ---------------- INPUT ----------------

email=st.text_area("📧 Paste Email Here",height=250)

uploaded=st.file_uploader("OR Upload .txt File",type=["txt"])

if uploaded is not None:

    email=uploaded.read().decode()

# ---------------- BUTTON ----------------

scan=st.button("🔍 Scan Email")

# ---------------- SCAN ----------------

if scan:

    if email.strip()=="":

        st.warning("Please enter an email.")

    else:

        result = predict_email(email)
        analysis = analyze_email(email)

        prediction = result["prediction"]
        confidence = result["confidence"]
        safe = result["safe"]
        phishing = result["phishing"]
        score = analysis["score"]
        risk = analysis["risk"]
        reasons = analysis["reasons"]

        if prediction==1:

            st.markdown("<div class='resultDanger'><h2>🚨 PHISHING EMAIL DETECTED</h2></div>",unsafe_allow_html=True)

        else:

            st.markdown("<div class='resultSafe'><h2>✅ SAFE EMAIL</h2></div>",unsafe_allow_html=True)

        st.progress(int(confidence))

        st.write(f"### Confidence : {confidence:.2f}%")

        st.subheader("🛡 Threat Score")

        st.progress(score)

        st.write(f"Threat Score : {score}/100")

        if risk == "HIGH":
            st.error("🔴 HIGH RISK")

        elif risk == "MEDIUM":
            st.warning("🟠 MEDIUM RISK")

        else:
            st.success("🟢 LOW RISK")

        risk = analysis["risk"]

        score = analysis["score"]

        reasons = analysis["reasons"]

        col1, col2, col3, col4, col5 = st.columns(5)

        col1.metric("Words", len(email.split()))

        col2.metric("Characters", len(email))

        col3.metric("Links", count_links(email))

        col4.metric("Emails", count_emails(email))

        col5.metric("Uppercase %", uppercase_percentage(email))

        links = count_links(email)

        st.markdown("---")

        st.subheader("⚠ Suspicious Keywords")

        found = find_keywords(email)

        if len(found)==0:

            st.success("No suspicious keywords found.")

        else:

            for i in found:

                st.write("•",i)

        st.markdown("---")

        st.subheader("📊 Prediction Probability")

        fig=go.Figure(data=[

            go.Bar(

            x=["Safe","Phishing"],

            y=[safe,phishing],

            text=[f"{safe:.1f}%",f"{phishing:.1f}%"],

            textposition="auto"

            )

        ])

        fig.update_layout(

        height=400,

        template="plotly_dark"

        )

        st.plotly_chart(fig,use_container_width=True)

        st.markdown("---")

        st.subheader("📋 Why was this email flagged?")

        if len(reasons) == 0:
            st.success("No suspicious behaviour detected.")
        else:
            for reason in reasons:
                st.write("✔", reason)

        st.subheader("🤖 AI Explanation")

        if prediction==1:

            st.error("""

This email contains characteristics commonly associated with phishing attacks.

The AI detected suspicious language patterns and keywords that are frequently used to trick users into revealing sensitive information.

Never click unknown links or share passwords, OTPs or banking details.

""")

        else:

            st.success("""

The email appears legitimate.

The AI did not detect phishing-related patterns commonly seen in malicious emails.

Always verify unexpected emails before responding.

""")