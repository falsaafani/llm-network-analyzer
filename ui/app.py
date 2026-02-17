import os

import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://localhost:8000")

st.set_page_config(page_title="LLM Network Analyzer", layout="wide")
st.title("LLM Network Analyzer")
st.markdown("Upload a PCAP file to get AI-powered network traffic analysis.")

uploaded_file = st.file_uploader("Choose a PCAP file", type=["pcap", "pcapng"])

if uploaded_file is not None:
    st.info(f"Uploaded: {uploaded_file.name} ({uploaded_file.size} bytes)")

    if st.button("Analyze"):
        with st.spinner("Analyzing traffic..."):
            files = {"file": (uploaded_file.name, uploaded_file.getvalue())}
            try:
                resp = requests.post(f"{API_URL}/api/v1/analyze", files=files, timeout=120)
                resp.raise_for_status()
                result = resp.json()
                st.subheader("Analysis Result")
                st.markdown(result.get("analysis", "No analysis returned."))
            except requests.exceptions.RequestException as e:
                st.error(f"API error: {e}")
