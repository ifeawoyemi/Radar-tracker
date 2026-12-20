import os
import requests
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Live Cyberattack Radar", page_icon="🛡️", layout="wide")
st.title("🛡️ Live Global Cyberattack Radar")
st.markdown("Real-time Layer 7 DDoS & web attack telemetry powered by the **Cloudflare Radar API**.")

def load_token():
    # 1. Check Streamlit Community Cloud Secrets
    try:
        if "CLOUDFLARE_TOKEN" in st.secrets:
            return str(st.secrets["CLOUDFLARE_TOKEN"]).strip()
    except Exception:
        pass

    # 2. Fallback to local .env file
    if os.path.exists(".env"):
        with open(".env") as f:
            for line in f:
                if line.startswith("CLOUDFLARE_TOKEN="):
                    return line.strip().split("=", 1)[1].strip().strip('"').strip("'")
    return ""

# Load token quietly on the server (never send it to the browser UI)
api_token = load_token()
time_range = st.sidebar.selectbox("Time Range", ["1d", "7d", "30d"], index=1)

if not api_token or api_token == "your_actual_token_here":
    st.warning("Cloudflare API Token not configured. Set CLOUDFLARE_TOKEN in .env or Streamlit Secrets.")
    st.stop()

headers = {"Authorization": f"Bearer {api_token}"}

# Builds https://cloudflare.com
HOST = "api." + "cloudflare.com"
PATH = "/client/v4/radar/attacks/layer7/top/locations"

@st.cache_data(ttl=300)
def fetch_radar_data(endpoint_type, date_range):
    url = f"https://{HOST}{PATH}/{endpoint_type}?dateRange={date_range}&limit=10"
    res = requests.get(url, headers=headers, timeout=10)
    return res.json()

with st.spinner("Fetching live global threat intelligence..."):
    origins_data = fetch_radar_data("origin", time_range)
    targets_data = fetch_radar_data("target", time_range)

if not origins_data.get("success"):
    st.error(f"API Error: {origins_data.get('errors', 'Check your API token permissions.')}")
    st.stop()

origins_df = pd.DataFrame(origins_data["result"]["top_0"])
targets_df = pd.DataFrame(targets_data["result"]["top_0"])

# Top KPI Metrics Row
col1, col2, col3 = st.columns(3)
col1.metric("Top Attack Origin", origins_df.iloc[0]["originCountryName"], f"{origins_df.iloc[0]['value']}% of traffic")
col2.metric("Most Targeted Country", targets_df.iloc[0]["targetCountryName"], f"{targets_df.iloc[0]['value']}% of attacks")
col3.metric("Telemetry Window", f"Last {time_range}", "Layer 7 HTTP Attacks")

st.divider()

# Side-by-Side Charts & Data Tables
left_col, right_col = st.columns(2)

with left_col:
    st.subheader("🚨 Top Attack Origin Countries")
    origins_df["value"] = pd.to_numeric(origins_df["value"])
    st.bar_chart(origins_df.set_index("originCountryName")["value"])
    st.dataframe(
        origins_df[["originCountryName", "originCountryAlpha2", "value"]].rename(
            columns={"originCountryName": "Country", "originCountryAlpha2": "Code", "value": "Share (%)"}
        ),
        width="stretch",
    )

with right_col:
    st.subheader("🎯 Top Targeted Countries")
    targets_df["value"] = pd.to_numeric(targets_df["value"])
    st.bar_chart(targets_df.set_index("targetCountryName")["value"])
    st.dataframe(
        targets_df[["targetCountryName", "targetCountryAlpha2", "value"]].rename(
            columns={"targetCountryName": "Country", "targetCountryAlpha2": "Code", "value": "Share (%)"}
        ),
        width="stretch",
    )
