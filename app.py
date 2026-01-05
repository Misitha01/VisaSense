import streamlit as st
import json
from utils.prompts import visa_prompt

# Load visa rules
with open("data/visa_rules.json") as f:
    visa_rules = json.load(f)

st.set_page_config(page_title="VisaSense", layout="centered")

st.title("🌍 VisaSense")
st.subheader("Smart Visa & Document Guidance System")

country = st.selectbox("Select Destination Country", visa_rules.keys())
purpose = st.selectbox("Purpose of Travel", ["study", "work"])

uploaded_docs = st.multiselect(
    "Documents you already have",
    visa_rules[country].get(purpose, [])
)

def demo_explanation(country, purpose, missing_docs):
    explanation = f"For {purpose} visa to {country}, the following documents are mandatory:\n\n"
    for doc in missing_docs:
        explanation += f"- {doc}: This document is required for visa verification and eligibility checks.\n"
    explanation += "\nPlease arrange these documents before submitting your visa application."
    return explanation

if st.button("Generate Visa Guidance"):
    required_docs = visa_rules[country].get(purpose, [])
    missing_docs = list(set(required_docs) - set(uploaded_docs))

    st.markdown("### 📋 Required Documents")
    for doc in required_docs:
        st.write("✅" if doc in uploaded_docs else "❌", doc)

    if missing_docs:
        st.markdown("### ⚠️ Missing Documents Explanation")

        # Demo response instead of OpenAI
        demo_response = demo_explanation(country, purpose, missing_docs)
        st.write(demo_response)

    else:
        st.success("You have all required documents 🎉")

