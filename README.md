# Live Global Cyberattack Radar

I built this interactive threat intelligence dashboard using **Python** and **Streamlit** to track real-time global Layer 7 DDoS and web attack trends via the **Cloudflare Radar API**.

🔗 **Live Demo:** [https://radar-tracker-a9st7sgfjo2kppxjdqoymc.streamlit.app/]

## Why I Built This
As a cybersecurity analyst, having clear visibility into where attacks are originating and which regions are being targeted helps turn raw threat intelligence into actionable defense. Instead of manually parsing raw JSON logs, I wanted a clean, SOC-style dashboard that pulls live telemetry directly from Cloudflare's network and breaks down global attack traffic at a glance.

## What It Does
* **Live Threat Intelligence Feed:** Connects to the Cloudflare Radar v4 REST API (`attacks/layer7/top/locations`) using Bearer token authentication to pull real-time attack metrics.
* **Origin vs. Target Tracking:** Compares the top source countries originating Layer 7 HTTP attacks against the top targeted countries by traffic share.
* **Time-Window Filtering:** Lets users switch between `1d` (24 hours), `7d` (7 days), and `30d` (30 days) views, using response caching (`@st.cache_data`) to keep performance fast and respect API rate limits.
* **Server-Side Credential Handling:** Loads the API token strictly on the backend from Streamlit Cloud Secrets (in production) or a local `.env` file (in development), keeping credentials completely hidden from the public UI and version control.

## How to Run It Locally (Ubuntu / Debian Linux)

1. **Clone my repository:**
   ```bash
   git clone https://github.com/ifeawoyemi/Radar-tracker
   cd Radar-tracker
   ```

2. **Set up a virtual environment and install dependencies:**
   ```bash
   sudo apt update && sudo apt install python3-venv -y
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

3. **Add your Cloudflare API Token:**
   Generate a read-only API token in your Cloudflare Dashboard (`Account -> Radar -> Read`), then save it to a `.env` file in the project folder:
   ```bash
   echo "CLOUDFLARE_TOKEN=your_actual_token_here" > .env
   ```

4. **Start the dashboard:**
   ```bash
   streamlit run app.py
   ```
   Open `http://localhost:8501` in your browser to view the live charts.

## Security Practices I Applied
* **Least Privilege:** Configured a scoped, read-only Cloudflare Radar token instead of using a global account key.
* **Zero Frontend Token Exposure:** Removed API key input fields from the public interface and managed secrets via encrypted server-side environment variables.
* **Secret Hygiene:** Added `.env` and `venv/` to `.gitignore` so sensitive credentials never enter version control.
