# 🦠 COVID-19 Analytics Dashboard

A sophisticated, real-time COVID-19 analytics dashboard built with **Streamlit**, **Plotly**, and Apple-inspired **Glassmorphism** design.

[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_black_white.svg)](https://your-app-name.streamlit.app)

---

## ✨ Features

| Feature | Description |
|---|---|
| 🌐 Live Data | Fetches real-time data from [disease.sh](https://disease.sh) API |
| 💎 Glassmorphism UI | Backdrop-blur, semi-transparent cards, Apple Design Language |
| 🃏 Bento Grid | Modular stat card layout with color-coded accent borders |
| 📊 Interactive Charts | Horizontal bar, scatter bubble, area timeline, donut pie |
| 🔍 Searchable Table | Full country-level data with gradient formatting |
| ⚡ Caching | `@st.cache_data` with 15-min TTL for optimal performance |
| 🎨 Dark Theme | Deep space dark mode with indigo/pink gradient accents |

---

## 📸 Dashboard Sections

1. **Hero Stats** — Global Confirmed, Deaths, Recovered, Active cases
2. **Top 10 Bar Chart** — Horizontal ranked bar with custom gradient color scale
3. **90-Day Timeline** — Area chart showing pandemic progression
4. **Scatter Plot** — Cases vs Deaths with population bubble sizing
5. **Donut Chart** — Global outcome distribution
6. **Data Table** — Searchable, sortable country data with heatmap formatting

---

## 🚀 Run Locally

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/covid-dashboard.git
cd covid-dashboard

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run the app
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## ☁️ Deploy to Streamlit Community Cloud

1. Push this repo to GitHub
2. Go to [share.streamlit.io](https://share.streamlit.io)
3. Click **"New app"**
4. Select your repository, branch (`main`), and set **Main file path** to `app.py`
5. Click **Deploy**

> ✅ No secrets or API keys required — disease.sh is a free, open API.

---

## 🗂️ Project Structure

```
covid-dashboard/
├── app.py                  # Main Streamlit application
├── requirements.txt        # Python dependencies
├── .streamlit/
│   └── config.toml         # Theme & server configuration
└── README.md
```

---

## 📡 Data Source

All data is sourced from **[disease.sh](https://disease.sh)** — an open-source disease API aggregating data from Johns Hopkins University, Worldometers, and official government sources.

- Global stats: `GET /v3/covid-19/all`
- Country data: `GET /v3/covid-19/countries`
- Historical data: `GET /v3/covid-19/historical/all?lastdays=90`

Cache TTL: **15 minutes**

---

## 🛠️ Tech Stack

- **[Streamlit](https://streamlit.io)** — App framework
- **[Plotly](https://plotly.com/python/)** — Interactive charts
- **[Pandas](https://pandas.pydata.org)** — Data manipulation
- **[disease.sh](https://disease.sh)** — COVID-19 API
- **CSS** — Glassmorphism, DM Sans/Mono fonts, custom dark theme

---

## 📄 License

MIT License — free to use and modify.
