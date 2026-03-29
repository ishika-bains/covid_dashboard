import streamlit as st
import requests
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="COVID-19 Analytics",
    page_icon="🦠",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── CSS injection ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700&family=DM+Mono:wght@400;500&display=swap');

/* ── Reset & base ── */
*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body, [data-testid="stAppViewContainer"] {
    background: #0a0a0f !important;
    font-family: 'DM Sans', -apple-system, BlinkMacSystemFont, sans-serif !important;
    color: #e8e8f0 !important;
}

[data-testid="stAppViewContainer"] {
    background: radial-gradient(ellipse 80% 50% at 50% -10%, rgba(99,102,241,.18) 0%, transparent 70%),
                radial-gradient(ellipse 60% 40% at 80% 80%, rgba(236,72,153,.10) 0%, transparent 60%),
                #0a0a0f !important;
}

[data-testid="stHeader"] { background: transparent !important; }
[data-testid="stSidebar"] { background: rgba(15,15,25,.95) !important; }
.block-container { padding: 2rem 2.5rem 4rem !important; max-width: 1400px !important; }

/* ── Glassmorphism card ── */
.glass-card {
    background: rgba(255,255,255,.04);
    border: 1px solid rgba(255,255,255,.09);
    border-radius: 20px;
    padding: 1.6rem 1.8rem;
    backdrop-filter: blur(24px);
    -webkit-backdrop-filter: blur(24px);
    box-shadow: 0 4px 40px rgba(0,0,0,.35), inset 0 1px 0 rgba(255,255,255,.06);
    transition: transform .2s ease, box-shadow .2s ease;
}
.glass-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 50px rgba(0,0,0,.45), inset 0 1px 0 rgba(255,255,255,.08);
}

/* ── Hero section ── */
.hero-header {
    text-align: center;
    padding: 2.5rem 0 1.5rem;
}
.hero-badge {
    display: inline-flex;
    align-items: center;
    gap: .45rem;
    background: rgba(99,102,241,.15);
    border: 1px solid rgba(99,102,241,.3);
    border-radius: 999px;
    padding: .3rem .9rem;
    font-size: .75rem;
    font-weight: 600;
    letter-spacing: .08em;
    text-transform: uppercase;
    color: #a5b4fc;
    margin-bottom: 1.1rem;
}
.hero-title {
    font-size: clamp(2rem, 5vw, 3.2rem);
    font-weight: 700;
    letter-spacing: -.03em;
    line-height: 1.1;
    background: linear-gradient(135deg, #fff 30%, #a5b4fc 70%, #f472b6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: .6rem;
}
.hero-sub {
    font-size: 1rem;
    color: rgba(232,232,240,.45);
    font-weight: 400;
    letter-spacing: -.01em;
}

/* ── Stat cards ── */
.stat-card {
    background: rgba(255,255,255,.04);
    border: 1px solid rgba(255,255,255,.09);
    border-radius: 18px;
    padding: 1.4rem 1.6rem;
    backdrop-filter: blur(20px);
    -webkit-backdrop-filter: blur(20px);
    box-shadow: 0 2px 30px rgba(0,0,0,.3), inset 0 1px 0 rgba(255,255,255,.06);
    position: relative;
    overflow: hidden;
    transition: transform .2s ease;
}
.stat-card:hover { transform: translateY(-2px); }
.stat-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    border-radius: 18px 18px 0 0;
}
.stat-card.confirmed::before { background: linear-gradient(90deg, #6366f1, #8b5cf6); }
.stat-card.deaths::before    { background: linear-gradient(90deg, #f43f5e, #ec4899); }
.stat-card.recovered::before { background: linear-gradient(90deg, #10b981, #34d399); }
.stat-card.active::before    { background: linear-gradient(90deg, #f59e0b, #fbbf24); }

.stat-label {
    font-size: .72rem;
    font-weight: 600;
    letter-spacing: .1em;
    text-transform: uppercase;
    margin-bottom: .55rem;
}
.stat-card.confirmed .stat-label { color: #a5b4fc; }
.stat-card.deaths    .stat-label { color: #fda4af; }
.stat-card.recovered .stat-label { color: #6ee7b7; }
.stat-card.active    .stat-label { color: #fcd34d; }

.stat-value {
    font-size: clamp(1.6rem, 3vw, 2.2rem);
    font-weight: 700;
    letter-spacing: -.03em;
    color: #fff;
    line-height: 1;
    margin-bottom: .3rem;
    font-family: 'DM Mono', monospace;
}
.stat-delta {
    font-size: .78rem;
    font-weight: 500;
    color: rgba(232,232,240,.45);
}

/* ── Section title ── */
.section-title {
    font-size: 1.15rem;
    font-weight: 650;
    letter-spacing: -.02em;
    color: #fff;
    margin-bottom: .35rem;
    display: flex;
    align-items: center;
    gap: .5rem;
}
.section-sub {
    font-size: .82rem;
    color: rgba(232,232,240,.38);
    margin-bottom: 1.1rem;
}

/* ── Search box override ── */
[data-testid="stTextInput"] input {
    background: rgba(255,255,255,.06) !important;
    border: 1px solid rgba(255,255,255,.1) !important;
    border-radius: 10px !important;
    color: #e8e8f0 !important;
    font-family: 'DM Sans', sans-serif !important;
    padding: .55rem 1rem !important;
}
[data-testid="stTextInput"] input:focus {
    border-color: rgba(99,102,241,.5) !important;
    box-shadow: 0 0 0 3px rgba(99,102,241,.15) !important;
}

/* ── Dataframe ── */
[data-testid="stDataFrame"] {
    border-radius: 14px;
    overflow: hidden;
    border: 1px solid rgba(255,255,255,.08) !important;
}

/* ── Selectbox / metric ── */
[data-testid="stSelectbox"] select,
[data-testid="stMetric"] {
    background: rgba(255,255,255,.05) !important;
}

/* ── Plotly chart bg ── */
.js-plotly-plot .plotly { border-radius: 14px; overflow: hidden; }

/* ── Spinner ── */
[data-testid="stSpinner"] > div { color: #a5b4fc !important; }

/* ── Footer ── */
.footer {
    text-align: center;
    padding: 2rem 0 1rem;
    font-size: .75rem;
    color: rgba(232,232,240,.22);
    letter-spacing: .04em;
}
.footer a { color: rgba(165,180,252,.5); text-decoration: none; }
.footer a:hover { color: #a5b4fc; }

/* ── Divider ── */
hr { border-color: rgba(255,255,255,.07) !important; margin: 1.5rem 0 !important; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; height: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(255,255,255,.12); border-radius: 4px; }

/* ── Tab ── */
[data-baseweb="tab"] { color: rgba(232,232,240,.5) !important; }
[aria-selected="true"][data-baseweb="tab"] { color: #fff !important; }
[data-testid="stTabs"] [role="tablist"] {
    background: rgba(255,255,255,.04);
    border-radius: 12px;
    padding: .25rem;
    gap: .25rem;
    border: 1px solid rgba(255,255,255,.07);
}
</style>
""", unsafe_allow_html=True)


# ── Data fetching ───────────────────────────────────────────────────────────────
@st.cache_data(ttl=900, show_spinner=False)
def fetch_global():
    try:
        r = requests.get("https://disease.sh/v3/covid-19/all", timeout=10)
        r.raise_for_status()
        return r.json()
    except Exception:
        return None

@st.cache_data(ttl=900, show_spinner=False)
def fetch_countries():
    try:
        r = requests.get("https://disease.sh/v3/covid-19/countries?sort=cases", timeout=10)
        r.raise_for_status()
        return r.json()
    except Exception:
        return None

@st.cache_data(ttl=900, show_spinner=False)
def fetch_historical():
    try:
        r = requests.get("https://disease.sh/v3/covid-19/historical/all?lastdays=90", timeout=10)
        r.raise_for_status()
        return r.json()
    except Exception:
        return None


def fmt(n):
    if n is None: return "N/A"
    if n >= 1_000_000_000: return f"{n/1_000_000_000:.2f}B"
    if n >= 1_000_000:     return f"{n/1_000_000:.2f}M"
    if n >= 1_000:         return f"{n/1_000:.1f}K"
    return f"{n:,}"

def fmt_full(n):
    if n is None: return "N/A"
    return f"{n:,}"


# ── Hero ────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-header">
  <div class="hero-badge">🦠 &nbsp; Live Global Data</div>
  <div class="hero-title">COVID-19 Analytics</div>
  <div class="hero-sub">Real-time pandemic intelligence · Powered by disease.sh</div>
</div>
""", unsafe_allow_html=True)


# ── Fetch data with spinner ─────────────────────────────────────────────────────
with st.spinner("Fetching live data…"):
    global_data   = fetch_global()
    country_data  = fetch_countries()
    hist_data     = fetch_historical()

if global_data is None or country_data is None:
    st.error("⚠️  Unable to reach the COVID-19 API. Please check your internet connection or try again later.")
    st.stop()


# ── Global stat cards ───────────────────────────────────────────────────────────
confirmed  = global_data.get("cases", 0)
deaths     = global_data.get("deaths", 0)
recovered  = global_data.get("recovered", 0)
active     = global_data.get("active", 0)
today_c    = global_data.get("todayCases", 0)
today_d    = global_data.get("todayDeaths", 0)
today_r    = global_data.get("todayRecovered", 0)
updated    = global_data.get("updated", 0)
pop        = global_data.get("population", 1)
cfr        = (deaths / confirmed * 100) if confirmed else 0
updated_dt = datetime.utcfromtimestamp(updated / 1000).strftime("%b %d, %Y %H:%M UTC") if updated else "N/A"

c1, c2, c3, c4 = st.columns(4)
cards = [
    (c1, "confirmed", "🔵", "Total Confirmed", confirmed, f"+{fmt(today_c)} today"),
    (c2, "deaths",    "🔴", "Total Deaths",    deaths,    f"+{fmt(today_d)} today"),
    (c3, "recovered", "🟢", "Total Recovered", recovered, f"+{fmt(today_r)} today"),
    (c4, "active",    "🟡", "Active Cases",    active,    f"CFR: {cfr:.2f}%"),
]
for col, cls, ico, label, val, delta in cards:
    with col:
        st.markdown(f"""
        <div class="stat-card {cls}">
          <div class="stat-label">{ico} &nbsp;{label}</div>
          <div class="stat-value">{fmt(val)}</div>
          <div class="stat-delta">{delta}</div>
        </div>
        """, unsafe_allow_html=True)

st.markdown(f"<div style='text-align:right;font-size:.72rem;color:rgba(232,232,240,.28);margin-top:.6rem;'>Last updated: {updated_dt}</div>", unsafe_allow_html=True)
st.markdown("<hr>", unsafe_allow_html=True)


# ── Build DataFrame ─────────────────────────────────────────────────────────────
df = pd.DataFrame([{
    "Country":       c.get("country", ""),
    "Cases":         c.get("cases", 0),
    "Deaths":        c.get("deaths", 0),
    "Recovered":     c.get("recovered", 0),
    "Active":        c.get("active", 0),
    "Today Cases":   c.get("todayCases", 0),
    "Today Deaths":  c.get("todayDeaths", 0),
    "Population":    c.get("population", 0),
    "Cases/1M":      c.get("casesPerOneMillion", 0),
    "Deaths/1M":     c.get("deathsPerOneMillion", 0),
    "CFR (%)":       round(c.get("deaths", 0) / max(c.get("cases", 1), 1) * 100, 2),
    "Flag":          c.get("countryInfo", {}).get("flag", ""),
} for c in country_data])

df_top10 = df.nlargest(10, "Cases")


# ── Two-column section: chart + mini stats ──────────────────────────────────────
col_chart, col_side = st.columns([3, 1.1], gap="medium")

with col_chart:
    st.markdown("""
    <div class="glass-card" style="padding:1.4rem 1.6rem 1rem;">
      <div class="section-title">🌍 &nbsp;Top 10 Countries by Confirmed Cases</div>
      <div class="section-sub">Ranked by cumulative confirmed cases</div>
    </div>
    """, unsafe_allow_html=True)

    color_vals = df_top10["Cases"].tolist()
    fig = go.Figure(go.Bar(
        x=df_top10["Cases"],
        y=df_top10["Country"],
        orientation='h',
        marker=dict(
            color=color_vals,
            colorscale=[
                [0.0,  "rgba(99,102,241,.55)"],
                [0.4,  "rgba(139,92,246,.75)"],
                [0.75, "rgba(236,72,153,.85)"],
                [1.0,  "rgba(244,63,94,1)"],
            ],
            line=dict(width=0),
        ),
        text=[fmt(v) for v in df_top10["Cases"]],
        textposition="outside",
        textfont=dict(family="DM Mono", size=11, color="rgba(232,232,240,.65)"),
        hovertemplate="<b>%{y}</b><br>Cases: %{x:,}<extra></extra>",
        customdata=df_top10[["Deaths", "Recovered", "CFR (%)"]].values,
    ))
    fig.update_traces(
        hovertemplate="<b>%{y}</b><br>Cases: %{x:,}<br>Deaths: %{customdata[0]:,}<br>Recovered: %{customdata[1]:,}<br>CFR: %{customdata[2]:.2f}%<extra></extra>"
    )
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=420,
        margin=dict(l=0, r=70, t=10, b=10),
        xaxis=dict(
            showgrid=True,
            gridcolor="rgba(255,255,255,.06)",
            zeroline=False,
            tickfont=dict(family="DM Mono", size=10, color="rgba(232,232,240,.4)"),
            tickformat=".2s",
        ),
        yaxis=dict(
            tickfont=dict(family="DM Sans", size=12, color="rgba(232,232,240,.8)"),
            categoryorder="total ascending",
        ),
        hoverlabel=dict(
            bgcolor="rgba(15,15,25,.95)",
            bordercolor="rgba(255,255,255,.12)",
            font=dict(family="DM Sans", size=13, color="#e8e8f0"),
        ),
    )
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

with col_side:
    st.markdown("<div style='height:.4rem'></div>", unsafe_allow_html=True)
    total_countries = len(df)
    death_rate = f"{cfr:.2f}%"
    most_hit = df_top10.iloc[0]["Country"]
    cases_per_m = df["Cases/1M"].median()

    mini_stats = [
        ("🌐", "Countries Tracked", str(total_countries)),
        ("💀", "Global CFR",        death_rate),
        ("📍", "Most Affected",     most_hit),
        ("📊", "Median Cases/1M",   fmt(int(cases_per_m))),
    ]
    for ico, label, val in mini_stats:
        st.markdown(f"""
        <div class="glass-card" style="margin-bottom:.7rem;padding:1rem 1.2rem;">
          <div style="font-size:.68rem;font-weight:600;letter-spacing:.09em;text-transform:uppercase;
                      color:rgba(232,232,240,.38);margin-bottom:.3rem;">{ico} &nbsp;{label}</div>
          <div style="font-size:1.15rem;font-weight:700;letter-spacing:-.02em;color:#fff;
                      font-family:'DM Mono',monospace;">{val}</div>
        </div>
        """, unsafe_allow_html=True)


# ── Timeline chart ──────────────────────────────────────────────────────────────
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("""
<div class="glass-card" style="margin-bottom:1rem;">
  <div class="section-title">📈 &nbsp;90-Day Global Trend</div>
  <div class="section-sub">Cumulative cases, deaths and recoveries over the last 90 days</div>
</div>
""", unsafe_allow_html=True)

if hist_data:
    cases_hist     = hist_data.get("cases", {})
    deaths_hist    = hist_data.get("deaths", {})
    recovered_hist = hist_data.get("recovered", {})

    dates = list(cases_hist.keys())
    fig2 = go.Figure()
    traces = [
        ("Confirmed",  list(cases_hist.values()),     "rgba(99,102,241,1)",  "rgba(99,102,241,.10)"),
        ("Deaths",     list(deaths_hist.values()),    "rgba(244,63,94,1)",   "rgba(244,63,94,.08)"),
        ("Recovered",  list(recovered_hist.values()), "rgba(16,185,129,1)",  "rgba(16,185,129,.08)"),
    ]
    for name, vals, line_c, fill_c in traces:
        fig2.add_trace(go.Scatter(
            x=dates, y=vals, name=name, mode="lines",
            line=dict(color=line_c, width=2),
            fill="tozeroy", fillcolor=fill_c,
            hovertemplate=f"<b>{name}</b><br>%{{x}}<br>%{{y:,}}<extra></extra>",
        ))
    fig2.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=320,
        margin=dict(l=0, r=0, t=10, b=10),
        legend=dict(
            bgcolor="rgba(0,0,0,0)", bordercolor="rgba(0,0,0,0)",
            font=dict(family="DM Sans", size=12, color="rgba(232,232,240,.6)"),
            orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1,
        ),
        xaxis=dict(
            showgrid=False, zeroline=False,
            tickfont=dict(family="DM Mono", size=10, color="rgba(232,232,240,.35)"),
        ),
        yaxis=dict(
            showgrid=True, gridcolor="rgba(255,255,255,.05)", zeroline=False,
            tickfont=dict(family="DM Mono", size=10, color="rgba(232,232,240,.35)"),
            tickformat=".2s",
        ),
        hoverlabel=dict(
            bgcolor="rgba(15,15,25,.95)", bordercolor="rgba(255,255,255,.1)",
            font=dict(family="DM Sans", size=13, color="#e8e8f0"),
        ),
    )
    st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar": False})
else:
    st.info("Historical timeline data unavailable.")


# ── Scatter: Cases vs Deaths ────────────────────────────────────────────────────
st.markdown("<hr>", unsafe_allow_html=True)

col_sc, col_pie = st.columns([1.6, 1], gap="medium")

with col_sc:
    st.markdown("""
    <div class="glass-card" style="margin-bottom:.8rem;">
      <div class="section-title">⚖️ &nbsp;Cases vs Deaths — Country Scatter</div>
      <div class="section-sub">Bubble size = population · Color = CFR</div>
    </div>
    """, unsafe_allow_html=True)
    df_sc = df[df["Cases"] > 100_000].copy()
    fig3 = px.scatter(
        df_sc, x="Cases", y="Deaths", size="Population",
        color="CFR (%)", hover_name="Country",
        color_continuous_scale=["#6366f1","#8b5cf6","#ec4899","#f43f5e"],
        size_max=45, log_x=True, log_y=True,
        labels={"Cases":"Confirmed Cases (log)","Deaths":"Deaths (log)"},
    )
    fig3.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        height=340, margin=dict(l=0,r=0,t=10,b=10),
        font=dict(family="DM Sans", color="rgba(232,232,240,.5)"),
        coloraxis_colorbar=dict(
            tickfont=dict(family="DM Mono",size=10,color="rgba(232,232,240,.4)"),
            title=dict(text="CFR%",font=dict(size=11,color="rgba(232,232,240,.5)")),
            bgcolor="rgba(0,0,0,0)", borderwidth=0,
        ),
        xaxis=dict(showgrid=True,gridcolor="rgba(255,255,255,.05)",zeroline=False,
                   tickfont=dict(family="DM Mono",size=10)),
        yaxis=dict(showgrid=True,gridcolor="rgba(255,255,255,.05)",zeroline=False,
                   tickfont=dict(family="DM Mono",size=10)),
        hoverlabel=dict(bgcolor="rgba(15,15,25,.95)",bordercolor="rgba(255,255,255,.1)",
                        font=dict(family="DM Sans",size=13,color="#e8e8f0")),
    )
    fig3.update_traces(marker=dict(line=dict(width=.5,color="rgba(255,255,255,.15)")))
    st.plotly_chart(fig3, use_container_width=True, config={"displayModeBar":False})

with col_pie:
    st.markdown("""
    <div class="glass-card" style="margin-bottom:.8rem;">
      <div class="section-title">🥧 &nbsp;Global Case Split</div>
      <div class="section-sub">Distribution of outcomes</div>
    </div>
    """, unsafe_allow_html=True)
    pie_labels = ["Active", "Deaths", "Recovered"]
    pie_vals   = [active, deaths, recovered]
    fig4 = go.Figure(go.Pie(
        labels=pie_labels, values=pie_vals,
        hole=.62,
        marker=dict(colors=["#f59e0b","#f43f5e","#10b981"],
                    line=dict(color="rgba(0,0,0,0)",width=0)),
        textfont=dict(family="DM Sans",size=12,color="#fff"),
        hovertemplate="<b>%{label}</b><br>%{value:,}<br>%{percent}<extra></extra>",
    ))
    fig4.add_annotation(
        text=f"<b>{fmt(confirmed)}</b><br><span style='font-size:11px'>Total Cases</span>",
        x=.5,y=.5,showarrow=False,
        font=dict(family="DM Mono",size=16,color="#fff"),
        align="center",
    )
    fig4.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        height=340, margin=dict(l=0,r=0,t=10,b=10),
        showlegend=True,
        legend=dict(bgcolor="rgba(0,0,0,0)",bordercolor="rgba(0,0,0,0)",
                    font=dict(family="DM Sans",size=12,color="rgba(232,232,240,.6)"),
                    orientation="v",x=.85,y=.5),
        hoverlabel=dict(bgcolor="rgba(15,15,25,.95)",bordercolor="rgba(255,255,255,.1)",
                        font=dict(family="DM Sans",size=13,color="#e8e8f0")),
    )
    st.plotly_chart(fig4, use_container_width=True, config={"displayModeBar":False})


# ── Data Table ──────────────────────────────────────────────────────────────────
st.markdown("<hr>", unsafe_allow_html=True)
st.markdown("""
<div class="glass-card" style="margin-bottom:1rem;">
  <div class="section-title">📋 &nbsp;Country-Level Data</div>
  <div class="section-sub">Search and explore all tracked countries</div>
</div>
""", unsafe_allow_html=True)

col_s, col_metric = st.columns([2, 1])
with col_s:
    search = st.text_input("", placeholder="🔍  Search country…", label_visibility="collapsed")
with col_metric:
    sort_by = st.selectbox("Sort by", ["Cases","Deaths","Recovered","Active","CFR (%)","Cases/1M"],
                           label_visibility="collapsed")

df_display = df[["Country","Cases","Deaths","Recovered","Active","Today Cases","Today Deaths",
                  "Cases/1M","Deaths/1M","CFR (%)","Population"]].copy()
if search:
    df_display = df_display[df_display["Country"].str.contains(search, case=False, na=False)]
df_display = df_display.sort_values(sort_by, ascending=False).reset_index(drop=True)
df_display.index = df_display.index + 1

st.dataframe(
    df_display.style
        .format({
            "Cases": "{:,.0f}", "Deaths": "{:,.0f}", "Recovered": "{:,.0f}",
            "Active": "{:,.0f}", "Today Cases": "{:,.0f}", "Today Deaths": "{:,.0f}",
            "Cases/1M": "{:,.0f}", "Deaths/1M": "{:,.0f}", "Population": "{:,.0f}",
            "CFR (%)": "{:.2f}%",
        })
        .background_gradient(subset=["Cases"], cmap="Purples")
        .background_gradient(subset=["Deaths"], cmap="Reds")
        .background_gradient(subset=["CFR (%)"], cmap="OrRd"),
    use_container_width=True,
    height=420,
)

st.markdown(f"""
<div class="footer">
  Data source: <a href="https://disease.sh" target="_blank">disease.sh</a> ·
  Refreshes every 15 minutes · Built with Streamlit & Plotly
</div>
""", unsafe_allow_html=True)
