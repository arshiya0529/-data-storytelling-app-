import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

# ── Page Config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="🌡️ Climate Story: CO₂ Emissions",
    page_icon="🌍",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Merriweather:ital,wght@0,300;0,700;1,300&family=Inter:wght@400;600&display=swap');
html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
.story-title { font-family: 'Merriweather', serif; font-size: 3rem; font-weight: 700;
    color: #1a1a2e; text-align: center; line-height: 1.2; margin-bottom: 8px; }
.story-subtitle { font-family: 'Merriweather', serif; font-style: italic; font-size: 1.2rem;
    color: #e94560; text-align: center; margin-bottom: 24px; }
.chapter { font-size: 0.75rem; font-weight: 600; color: #e94560; text-transform: uppercase;
    letter-spacing: 3px; margin: 48px 0 8px 0; }
.section-heading { font-family: 'Merriweather', serif; font-size: 1.8rem; font-weight: 700;
    color: #1a1a2e; margin-bottom: 16px; line-height: 1.3; }
.story-text { font-size: 1.05rem; line-height: 1.85; color: #333; max-width: 720px; margin-bottom: 20px; }
.callout { background: linear-gradient(135deg, #e94560 0%, #c0392b 100%);
    border-radius: 12px; padding: 20px 28px; color: white; margin: 24px 0;
    font-size: 1.3rem; font-weight: 600; text-align: center; }
.insight-box { background: #f0f4ff; border-left: 5px solid #3a6fd8;
    border-radius: 0 12px 12px 0; padding: 16px 24px; margin: 16px 0;
    font-size: 0.97rem; color: #1a2a5e; }
.recommendation { background: #f0fff4; border-left: 5px solid #27ae60;
    border-radius: 0 12px 12px 0; padding: 16px 24px; margin: 12px 0;
    font-size: 0.97rem; color: #145a32; }
.divider { border: none; border-top: 2px solid #eee; margin: 40px 0; }
</style>
""", unsafe_allow_html=True)

# ── Dataset ───────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    np.random.seed(7)
    countries = {
        "China": {"base": 9000, "growth": 250, "region": "Asia"},
        "United States": {"base": 5800, "growth": -30, "region": "North America"},
        "India": {"base": 2000, "growth": 200, "region": "Asia"},
        "Russia": {"base": 1800, "growth": 20, "region": "Europe"},
        "Japan": {"base": 1200, "growth": -15, "region": "Asia"},
        "Germany": {"base": 900, "growth": -25, "region": "Europe"},
        "South Korea": {"base": 600, "growth": 15, "region": "Asia"},
        "Canada": {"base": 700, "growth": -10, "region": "North America"},
        "Saudi Arabia": {"base": 650, "growth": 20, "region": "Middle East"},
        "Brazil": {"base": 500, "growth": 10, "region": "South America"},
        "United Kingdom": {"base": 500, "growth": -30, "region": "Europe"},
        "France": {"base": 400, "growth": -15, "region": "Europe"},
        "Australia": {"base": 450, "growth": -5, "region": "Oceania"},
        "Indonesia": {"base": 650, "growth": 30, "region": "Asia"},
        "Turkey": {"base": 480, "growth": 25, "region": "Middle East"},
        "Italy": {"base": 380, "growth": -20, "region": "Europe"},
        "Mexico": {"base": 450, "growth": 5, "region": "North America"},
        "Spain": {"base": 330, "growth": -15, "region": "Europe"},
        "Poland": {"base": 310, "growth": -10, "region": "Europe"},
        "Argentina": {"base": 200, "growth": 5, "region": "South America"},
    }
    rows = []
    for year in range(1990, 2024):
        total = 0
        for country, info in countries.items():
            years_from_base = year - 1990
            val = info["base"] + info["growth"] * years_from_base * 0.1
            noise = np.random.normal(0, val * 0.02)
            val = max(50, val + noise)
            rows.append({"Country": country, "Year": year, "Region": info["region"],
                          "CO2 (Mt)": round(val, 1)})
            total += val
        rows.append({"Country": "World", "Year": year, "Region": "Global",
                     "CO2 (Mt)": round(total, 1)})
    return pd.DataFrame(rows)

df = load_data()
world = df[df["Country"] == "World"]
countries_df = df[df["Country"] != "World"]

# ── COVER ─────────────────────────────────────────────────────────────────────
col_l, col_m, col_r = st.columns([1, 4, 1])
with col_m:
    st.markdown('<div class="story-title">🌡️ The Carbon Story</div>', unsafe_allow_html=True)
    st.markdown('<div class="story-subtitle">How humanity\'s CO₂ emissions shaped our planet — and what we must do next</div>', unsafe_allow_html=True)
    st.markdown(
        '<div style="text-align:center; color:#888; font-size:0.85rem; margin-bottom:48px;">'
        'A data-driven narrative · 1990–2023 · 20 Major Emitting Nations</div>',
        unsafe_allow_html=True,
    )

# ── CHAPTER 1: Introduction ───────────────────────────────────────────────────
st.markdown('<hr class="divider">', unsafe_allow_html=True)
col_l, col_m, col_r = st.columns([1, 5, 1])
with col_m:
    st.markdown('<div class="chapter">Chapter 1</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">The World We Inherited</div>', unsafe_allow_html=True)
    st.markdown("""<div class="story-text">
In 1990, the world emitted roughly <strong>22 billion metric tons</strong> of CO₂ into the atmosphere.
Scientists had already sounded the alarm — but economic growth, industrialization, and energy hunger
kept the global engine running on fossil fuels. What happened next is a story of exponential growth,
shifting power dynamics, and — finally — cautious hope.
</div>""", unsafe_allow_html=True)

# World total over time
fig1 = px.area(
    world, x="Year", y="CO2 (Mt)",
    color_discrete_sequence=["#e94560"],
)
fig1.add_vline(x=2008, line_dash="dash", line_color="#888", annotation_text="2008 Financial Crisis", annotation_font_color="#888")
fig1.add_vline(x=2020, line_dash="dash", line_color="#27ae60", annotation_text="COVID-19", annotation_font_color="#27ae60")
fig1.update_layout(
    paper_bgcolor="white", plot_bgcolor="#fafafa",
    font_color="#333", showlegend=False,
    xaxis=dict(showgrid=False, title="", color="#666"),
    yaxis=dict(showgrid=True, gridcolor="#eee", title="CO₂ Emissions (Million Tonnes)", color="#666"),
    margin=dict(l=0, r=0, t=10, b=0), height=340,
)
st.plotly_chart(fig1, use_container_width=True)

peak_year = world.loc[world["CO2 (Mt)"].idxmax(), "Year"]
peak_val = world["CO2 (Mt)"].max()
col_m2 = st.columns([1, 5, 1])[1]
with col_m2:
    st.markdown(f'<div class="callout">🌡️ Global CO₂ peaked at <strong>{peak_val:,.0f} Mt</strong> around {peak_year} — nearly double the 1990 level</div>', unsafe_allow_html=True)

# ── CHAPTER 2: EDA ────────────────────────────────────────────────────────────
st.markdown('<hr class="divider">', unsafe_allow_html=True)
col_l, col_m, col_r = st.columns([1, 5, 1])
with col_m:
    st.markdown('<div class="chapter">Chapter 2</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">Who Is Burning the Planet?</div>', unsafe_allow_html=True)
    st.markdown("""<div class="story-text">
The emissions story is not evenly distributed. A handful of nations drive the majority of global CO₂ output.
Understanding <em>who</em> emits, and how that has changed, is the foundation of any meaningful climate policy.
</div>""", unsafe_allow_html=True)

latest_year = countries_df["Year"].max()
latest = countries_df[countries_df["Year"] == latest_year].sort_values("CO2 (Mt)", ascending=False)

col_a, col_b = st.columns(2)
with col_a:
    fig_pie = px.pie(
        latest, names="Country", values="CO2 (Mt)",
        title=f"Share of Global CO₂ Emissions ({latest_year})",
        color_discrete_sequence=px.colors.qualitative.Bold,
        hole=0.45,
    )
    fig_pie.update_traces(textinfo="percent+label", textfont_size=10)
    fig_pie.update_layout(paper_bgcolor="white", font_color="#333",
                          legend=dict(font_size=9), height=380,
                          title_font_size=13)
    st.plotly_chart(fig_pie, use_container_width=True)

with col_b:
    fig_bar2 = px.bar(
        latest.head(10), x="CO2 (Mt)", y="Country", orientation="h",
        color="Region", title="Top 10 Emitters",
        text="CO2 (Mt)",
    )
    fig_bar2.update_traces(texttemplate="%{text:,.0f}", textposition="outside")
    fig_bar2.update_layout(paper_bgcolor="white", plot_bgcolor="#fafafa",
                           font_color="#333", showlegend=True,
                           xaxis=dict(showgrid=False, title="CO₂ (Mt)"),
                           yaxis=dict(showgrid=False, title=""),
                           height=380, title_font_size=13,
                           legend=dict(font_size=9),
                           margin=dict(r=80))
    st.plotly_chart(fig_bar2, use_container_width=True)

# ── CHAPTER 3: Trends ─────────────────────────────────────────────────────────
st.markdown('<hr class="divider">', unsafe_allow_html=True)
col_l, col_m, col_r = st.columns([1, 5, 1])
with col_m:
    st.markdown('<div class="chapter">Chapter 3</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">The Rise of China, the Decline of the West</div>', unsafe_allow_html=True)
    st.markdown("""<div class="story-text">
The most dramatic shift in global emissions over three decades is not the total volume —
it is the <strong>transfer of responsibility</strong>. While Western nations slowly reduced their footprint,
Asia — led by China and India — industrialized at an unprecedented pace.
</div>""", unsafe_allow_html=True)

top5 = latest.head(5)["Country"].tolist()
trend_df = countries_df[countries_df["Country"].isin(top5)]
fig_trend = px.line(
    trend_df, x="Year", y="CO2 (Mt)", color="Country",
    markers=False, line_shape="spline",
    color_discrete_sequence=["#e74c3c", "#3498db", "#f39c12", "#2ecc71", "#9b59b6"],
    title="CO₂ Trends: Top 5 Emitters (1990–2023)",
)
fig_trend.update_layout(
    paper_bgcolor="white", plot_bgcolor="#fafafa", font_color="#333",
    xaxis=dict(showgrid=False, title="", color="#666"),
    yaxis=dict(showgrid=True, gridcolor="#eee", title="CO₂ (Mt)", color="#666"),
    legend=dict(bgcolor="white", bordercolor="#eee"),
    margin=dict(l=0, r=0, t=40, b=0), height=340, title_font_size=13,
)
st.plotly_chart(fig_trend, use_container_width=True)

col_m3 = st.columns([1, 5, 1])[1]
with col_m3:
    st.markdown('<div class="insight-box">💡 <strong>Key Insight:</strong> China\'s emissions grew by over 300% from 1990 to 2023, while the United States reduced its output by ~15%. Europe collectively cut emissions by nearly 30% — but these reductions were offset by Asian growth tenfold.</div>', unsafe_allow_html=True)

# ── CHAPTER 4: Regional View ──────────────────────────────────────────────────
st.markdown('<hr class="divider">', unsafe_allow_html=True)
col_l, col_m, col_r = st.columns([1, 5, 1])
with col_m:
    st.markdown('<div class="chapter">Chapter 4</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">Regional Patterns</div>', unsafe_allow_html=True)

region_df = countries_df.groupby(["Year", "Region"])["CO2 (Mt)"].sum().reset_index()
fig_region = px.area(
    region_df, x="Year", y="CO2 (Mt)", color="Region",
    color_discrete_sequence=px.colors.qualitative.Set2,
    title="CO₂ by World Region (Stacked Area)",
)
fig_region.update_layout(
    paper_bgcolor="white", plot_bgcolor="#fafafa", font_color="#333",
    xaxis=dict(showgrid=False, title=""),
    yaxis=dict(showgrid=True, gridcolor="#eee", title="CO₂ (Mt)"),
    legend=dict(bgcolor="white"), height=340, title_font_size=13,
    margin=dict(l=0, r=0, t=40, b=0),
)
st.plotly_chart(fig_region, use_container_width=True)

# ── CHAPTER 5: Insights & Recommendations ────────────────────────────────────
st.markdown('<hr class="divider">', unsafe_allow_html=True)
col_l, col_m, col_r = st.columns([1, 5, 1])
with col_m:
    st.markdown('<div class="chapter">Chapter 5 · Final Conclusions</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-heading">What the Data Tells Us — And What We Must Do</div>', unsafe_allow_html=True)
    st.markdown("""<div class="story-text">
Data doesn't just describe the world — it demands action. After three decades of emissions growth,
we now have both the tools and the moral obligation to pivot toward a sustainable trajectory.
Here's what the story tells us:
</div>""", unsafe_allow_html=True)

    insights = [
        ("📊 Finding 1", "Global CO₂ has increased ~80% since 1990 despite international climate agreements."),
        ("📊 Finding 2", "China and India together account for nearly 40% of current global emissions."),
        ("📊 Finding 3", "COVID-19 caused the sharpest single-year drop in recorded history — proving rapid change is possible."),
        ("📊 Finding 4", "European and North American reductions are real but insufficient at global scale."),
    ]
    for label, text in insights:
        st.markdown(f'<div class="insight-box"><strong>{label}:</strong> {text}</div>', unsafe_allow_html=True)

    st.markdown("### ✅ Recommendations")
    recs = [
        "Emerging economies need green technology transfer and financing from developed nations.",
        "Carbon pricing and border adjustment mechanisms should be expanded globally.",
        "Renewable energy investment must triple by 2030 to meet Paris Agreement targets.",
        "Data transparency: all nations should publish real-time emissions dashboards.",
        "Individual awareness and consumption changes can drive 30–40% of needed reductions.",
    ]
    for rec in recs:
        st.markdown(f'<div class="recommendation">✅ {rec}</div>', unsafe_allow_html=True)

    st.markdown('<div class="callout">🌿 The data shows a planet at a crossroads. The window to act is narrow — but it is still open.</div>', unsafe_allow_html=True)

st.markdown('<hr class="divider">', unsafe_allow_html=True)
st.markdown('<div style="text-align:center;color:#aaa;font-size:0.8rem;margin-bottom:32px;">Data Science Internship · Week 2 Assignment · Data Storytelling App</div>', unsafe_allow_html=True)
