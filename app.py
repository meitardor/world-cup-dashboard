import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="גביע העולם בכדורגל – היסטוריה",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Heebo:wght@300;400;600;700;900&display=swap');

html, body, [class*="css"], .stApp {
    font-family: 'Heebo', 'Arial Hebrew', Arial, sans-serif;
    background-color: #0d1117;
    color: #e6edf3;
}

.main .block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1300px;
}

.hero-title {
    text-align: center;
    font-size: 3rem;
    font-weight: 900;
    background: linear-gradient(135deg, #f6c90e 0%, #ff8c42 60%, #e94560 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.3rem;
    letter-spacing: -1px;
    direction: rtl;
}

.hero-subtitle {
    text-align: center;
    color: #8b949e;
    font-size: 1.1rem;
    margin-bottom: 0rem;
    direction: rtl;
}

.section-title {
    direction: rtl;
    text-align: right;
    font-size: 1.35rem;
    font-weight: 700;
    color: #f6c90e;
    margin-bottom: 0.8rem;
    border-right: 4px solid #e94560;
    padding-right: 12px;
}

div[data-testid="metric-container"] {
    background: linear-gradient(135deg, #161b22 0%, #1c2333 100%);
    border: 1px solid #30363d;
    border-radius: 14px;
    padding: 18px 16px;
    text-align: center;
    transition: border-color 0.2s;
}

div[data-testid="metric-container"]:hover {
    border-color: #f6c90e;
}

div[data-testid="metric-container"] > label {
    color: #8b949e !important;
    font-size: 0.85rem !important;
    direction: rtl;
}

div[data-testid="metric-container"] > div[data-testid="stMetricValue"] {
    font-size: 1.6rem !important;
    font-weight: 700 !important;
    color: #f6c90e !important;
    direction: rtl;
}

div[data-testid="metric-container"] > div[data-testid="stMetricDelta"] {
    color: #58a6ff !important;
    direction: rtl;
}

.tournament-card {
    background: linear-gradient(135deg, #161b22 0%, #1c2333 100%);
    border: 1px solid #30363d;
    border-radius: 16px;
    padding: 1.5rem 2rem;
    margin: 0.5rem 0 1.5rem 0;
    direction: rtl;
    text-align: right;
}

.tournament-card h2 {
    text-align: center;
    color: #f6c90e;
    font-size: 1.8rem;
    font-weight: 900;
    margin-bottom: 0;
}

.stSelectbox label {
    direction: rtl;
    color: #8b949e !important;
    font-weight: 600;
}

.stSelectbox > div > div {
    background-color: #161b22;
    border: 1px solid #30363d;
    border-radius: 10px;
    color: #e6edf3;
}

hr {
    border-color: #21262d;
}

.stDataFrame {
    border-radius: 12px;
    overflow: hidden;
}

.footer {
    text-align: center;
    color: #484f58;
    font-size: 0.82rem;
    margin-top: 2rem;
    padding-top: 1rem;
    border-top: 1px solid #21262d;
    direction: rtl;
}
</style>
""", unsafe_allow_html=True)

# ── Dataset ──────────────────────────────────────────────────────────────────

FINALS = [
    # year, host, winner, runner_up, score, aet, penalties, w_goals, l_goals
    (1930, "אורוגוואי",       "אורוגוואי",      "ארגנטינה",        "4–2",  False, None,  4, 2),
    (1934, "איטליה",          "איטליה",          "צ'כוסלובקיה",     "2–1",  True,  None,  2, 1),
    (1938, "צרפת",            "איטליה",          "הונגריה",         "4–2",  False, None,  4, 2),
    (1950, "ברזיל",           "אורוגוואי",       "ברזיל",           "2–1",  False, None,  2, 1),
    (1954, "שווייץ",          "מערב גרמניה",     "הונגריה",         "3–2",  False, None,  3, 2),
    (1958, "שוודיה",          "ברזיל",           "שוודיה",          "5–2",  False, None,  5, 2),
    (1962, "צ'ילה",           "ברזיל",           "צ'כוסלובקיה",     "3–1",  False, None,  3, 1),
    (1966, "אנגליה",          "אנגליה",          "מערב גרמניה",     "4–2",  True,  None,  4, 2),
    (1970, "מקסיקו",          "ברזיל",           "איטליה",          "4–1",  False, None,  4, 1),
    (1974, "מערב גרמניה",     "מערב גרמניה",     "הולנד",           "2–1",  False, None,  2, 1),
    (1978, "ארגנטינה",        "ארגנטינה",        "הולנד",           "3–1",  True,  None,  3, 1),
    (1982, "ספרד",            "איטליה",          "מערב גרמניה",     "3–1",  False, None,  3, 1),
    (1986, "מקסיקו",          "ארגנטינה",        "מערב גרמניה",     "3–2",  False, None,  3, 2),
    (1990, "איטליה",          "מערב גרמניה",     "ארגנטינה",        "1–0",  False, None,  1, 0),
    (1994, "ארצות הברית",     "ברזיל",           "איטליה",          "0–0",  True,  "3–2", 0, 0),
    (1998, "צרפת",            "צרפת",            "ברזיל",           "3–0",  False, None,  3, 0),
    (2002, "דרום קוריאה/יפן", "ברזיל",           "גרמניה",          "2–0",  False, None,  2, 0),
    (2006, "גרמניה",          "איטליה",          "צרפת",            "1–1",  True,  "5–3", 1, 1),
    (2010, "דרום אפריקה",     "ספרד",            "הולנד",           "1–0",  True,  None,  1, 0),
    (2014, "ברזיל",           "גרמניה",          "ארגנטינה",        "1–0",  True,  None,  1, 0),
    (2018, "רוסיה",           "צרפת",            "קרואטיה",         "4–2",  False, None,  4, 2),
    (2022, "קטאר",            "ארגנטינה",        "צרפת",            "3–3",  True,  "4–2", 3, 3),
]

cols = ["שנה", "מארחת", "אלוף", "סגנית", "תוצאה", "הארכה", "פנדלים",
        "שערי_אלוף", "שערי_סגנית"]
df = pd.DataFrame(FINALS, columns=cols)
df["סה״כ שערים"] = df["שערי_אלוף"] + df["שערי_סגנית"]

FLAGS = {
    "ברזיל":         "🇧🇷",
    "גרמניה":        "🇩🇪",
    "מערב גרמניה":   "🇩🇪",
    "איטליה":        "🇮🇹",
    "ארגנטינה":      "🇦🇷",
    "צרפת":          "🇫🇷",
    "אורוגוואי":     "🇺🇾",
    "אנגליה":        "🏴󠁧󠁢󠁥󠁮󠁧󠁿",
    "ספרד":          "🇪🇸",
    "הולנד":         "🇳🇱",
    "הונגריה":       "🇭🇺",
    "צ'כוסלובקיה":  "🇨🇿",
    "שוודיה":        "🇸🇪",
    "קרואטיה":       "🇭🇷",
}

CHART_BG = "rgba(0,0,0,0)"
GRID_COLOR = "rgba(255,255,255,0.07)"
FONT = dict(color="#e6edf3", family="Heebo, Arial, sans-serif")


def flag(country: str) -> str:
    return FLAGS.get(country, "🏳️")


def wins_df() -> pd.DataFrame:
    tmp = df.copy()
    tmp["אלוף"] = tmp["אלוף"].replace("מערב גרמניה", "גרמניה")
    w = tmp["אלוף"].value_counts().reset_index()
    w.columns = ["מדינה", "זכיות"]
    return w


# ── Header ───────────────────────────────────────────────────────────────────

st.markdown('<div class="hero-title">⚽ היסטוריית גביע העולם בכדורגל</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-subtitle">כל אלופות העולם מ-1930 עד 2022 · 22 טורנירים · FIFA World Cup</div>', unsafe_allow_html=True)
st.markdown("<br>", unsafe_allow_html=True)

# ── KPI Row ──────────────────────────────────────────────────────────────────

wdf = wins_df()
top = wdf.iloc[0]
most_goals_row = df.loc[df["סה״כ שערים"].idxmax()]

k1, k2, k3, k4, k5 = st.columns(5)
with k1:
    st.metric("🏆 טורנירים", len(df))
with k2:
    st.metric("👑 האלוף הגדול ביותר",
              f"{flag(top['מדינה'])} {top['מדינה']}",
              f"{int(top['זכיות'])} זכיות")
with k3:
    st.metric("⚽ שערים בגמרים", int(df["סה״כ שערים"].sum()))
with k4:
    st.metric("🔥 גמר עם הכי הרבה שערים",
              f"{int(most_goals_row['שנה'])}",
              f"{most_goals_row['תוצאה']} ({int(most_goals_row['סה״כ שערים'])} שערים)")
with k5:
    penalty_finals = df["פנדלים"].notna().sum()
    st.metric("🎯 גמרים שהוכרעו בפנדלים", int(penalty_finals))

st.divider()

# ── Charts row ───────────────────────────────────────────────────────────────

col_bar, col_timeline = st.columns([1.15, 1], gap="large")

with col_bar:
    st.markdown('<div class="section-title">🏆 אלופות לפי מספר זכיות</div>', unsafe_allow_html=True)

    wdf_sorted = wdf.sort_values("זכיות", ascending=True)
    wdf_sorted["תווית"] = wdf_sorted["מדינה"].apply(lambda x: f"{flag(x)}  {x}")

    fig_bar = go.Figure(go.Bar(
        x=wdf_sorted["זכיות"],
        y=wdf_sorted["תווית"],
        orientation="h",
        marker=dict(
            color=wdf_sorted["זכיות"],
            colorscale=[[0, "#1c2333"], [0.4, "#e94560"], [1, "#f6c90e"]],
            showscale=False,
            line=dict(color="rgba(255,255,255,0.08)", width=1),
        ),
        text=wdf_sorted["זכיות"],
        textposition="outside",
        textfont=dict(color="#f6c90e", size=14, family="Heebo"),
        hovertemplate="<b>%{y}</b><br>זכיות: %{x}<extra></extra>",
    ))
    fig_bar.update_layout(
        paper_bgcolor=CHART_BG,
        plot_bgcolor=CHART_BG,
        font=FONT,
        xaxis=dict(showgrid=True, gridcolor=GRID_COLOR, tickfont=dict(color="#8b949e"),
                   title="מספר זכיות", title_font=dict(color="#8b949e")),
        yaxis=dict(tickfont=dict(color="#e6edf3", size=13)),
        margin=dict(l=5, r=60, t=10, b=10),
        height=360,
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with col_timeline:
    st.markdown('<div class="section-title">📅 זכיות לאורך השנים</div>', unsafe_allow_html=True)

    tl = df.copy()
    tl["אלוף_תצוגה"] = tl["אלוף"].replace("מערב גרמניה", "גרמניה")
    tl["hover_score"] = tl.apply(
        lambda r: r["תוצאה"] + (" (אח״מ)" if r["הארכה"] else "") +
                  (f" | פנדלים {r['פנדלים']}" if pd.notna(r["פנדלים"]) else ""),
        axis=1,
    )

    fig_tl = px.scatter(
        tl, x="שנה", y="אלוף_תצוגה",
        size="סה״כ שערים", size_max=30,
        color="אלוף_תצוגה",
        color_discrete_sequence=px.colors.qualitative.Bold,
        custom_data=["סגנית", "hover_score", "סה״כ שערים"],
    )
    fig_tl.update_traces(
        hovertemplate=(
            "<b>%{y}</b> %{x}<br>"
            "סגנית: %{customdata[0]}<br>"
            "תוצאה: %{customdata[1]}<br>"
            "שערים: %{customdata[2]}<extra></extra>"
        )
    )
    fig_tl.update_layout(
        paper_bgcolor=CHART_BG, plot_bgcolor=CHART_BG, font=FONT,
        xaxis=dict(showgrid=True, gridcolor=GRID_COLOR, tickfont=dict(color="#8b949e")),
        yaxis=dict(tickfont=dict(color="#e6edf3", size=11), title=""),
        showlegend=False,
        margin=dict(l=5, r=10, t=10, b=10),
        height=360,
    )
    st.plotly_chart(fig_tl, use_container_width=True)

st.divider()

# ── Tournament selector ───────────────────────────────────────────────────────

st.markdown('<div class="section-title">🔍 פרטי טורניר לפי שנה</div>', unsafe_allow_html=True)

years_desc = sorted(df["שנה"].tolist(), reverse=True)
selected_year = st.selectbox(
    "בחר שנה:",
    options=years_desc,
    format_func=lambda y: f"⚽  גביע העולם {y}",
)

t = df[df["שנה"] == selected_year].iloc[0]

score_label = t["תוצאה"]
if t["הארכה"]:
    score_label += "  (אחרי הארכה)"
if pd.notna(t["פנדלים"]):
    score_label += f"  |  פנדלים {t['פנדלים']}"

st.markdown(f"""
<div class="tournament-card">
  <h2>⚽ גביע העולם {int(t['שנה'])}</h2>
</div>
""", unsafe_allow_html=True)

m1, m2, m3, m4, m5 = st.columns(5)
with m1:
    st.metric("🌍 מארחת", t["מארחת"])
with m2:
    st.metric("🏆 אלוף", f"{flag(t['אלוף'])}  {t['אלוף']}")
with m3:
    st.metric("🥈 סגנית", f"{flag(t['סגנית'])}  {t['סגנית']}")
with m4:
    st.metric("📊 תוצאת הגמר", score_label)
with m5:
    st.metric("⚽ סה״כ שערים", int(t["סה״כ שערים"]))

st.divider()

# ── Bottom charts ─────────────────────────────────────────────────────────────

col_pie, col_stacked = st.columns(2, gap="large")

with col_pie:
    st.markdown('<div class="section-title">🥧 שערים שנכבשו ע״י אלופות בגמרים</div>', unsafe_allow_html=True)

    pie_df = df.copy()
    pie_df["אלוף"] = pie_df["אלוף"].replace("מערב גרמניה", "גרמניה")
    pie_data = pie_df.groupby("אלוף")["שערי_אלוף"].sum().reset_index()
    pie_data.columns = ["מדינה", "שערים"]
    pie_data = pie_data.sort_values("שערים", ascending=False)
    pie_data["תווית"] = pie_data["מדינה"].apply(lambda x: f"{flag(x)} {x}")

    fig_pie = go.Figure(go.Pie(
        labels=pie_data["תווית"],
        values=pie_data["שערים"],
        hole=0.45,
        textfont=dict(size=13, family="Heebo"),
        hovertemplate="<b>%{label}</b><br>שערים: %{value}<br>%{percent}<extra></extra>",
        marker=dict(colors=px.colors.qualitative.Bold),
    ))
    fig_pie.update_layout(
        paper_bgcolor=CHART_BG,
        font=FONT,
        legend=dict(font=dict(color="#e6edf3", size=12)),
        margin=dict(l=10, r=10, t=10, b=10),
        height=340,
    )
    st.plotly_chart(fig_pie, use_container_width=True)

with col_stacked:
    st.markdown('<div class="section-title">📈 שערים בכל גמר לאורך השנים</div>', unsafe_allow_html=True)

    fig_stack = go.Figure()
    fig_stack.add_trace(go.Bar(
        x=df["שנה"], y=df["שערי_אלוף"],
        name="אלוף",
        marker_color="#f6c90e",
        hovertemplate="שנה: %{x}<br>שערי אלוף: %{y}<extra></extra>",
    ))
    fig_stack.add_trace(go.Bar(
        x=df["שנה"], y=df["שערי_סגנית"],
        name="סגנית",
        marker_color="#e94560",
        hovertemplate="שנה: %{x}<br>שערי סגנית: %{y}<extra></extra>",
    ))
    fig_stack.update_layout(
        barmode="stack",
        paper_bgcolor=CHART_BG, plot_bgcolor=CHART_BG, font=FONT,
        xaxis=dict(showgrid=False, tickfont=dict(color="#8b949e"),
                   tickvals=df["שנה"].tolist(), tickangle=-45),
        yaxis=dict(showgrid=True, gridcolor=GRID_COLOR,
                   tickfont=dict(color="#8b949e"), title="שערים",
                   title_font=dict(color="#8b949e")),
        legend=dict(font=dict(color="#e6edf3", size=12),
                    orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(l=10, r=10, t=30, b=60),
        height=340,
    )
    st.plotly_chart(fig_stack, use_container_width=True)

st.divider()

# ── Full table ────────────────────────────────────────────────────────────────

st.markdown('<div class="section-title">📋 טבלת כל הגמרים</div>', unsafe_allow_html=True)

table = df[["שנה", "מארחת", "אלוף", "סגנית", "תוצאה", "פנדלים", "סה״כ שערים"]].copy()
table["הארכה"] = df["הארכה"].map({True: "✓", False: ""})
table["פנדלים"] = table["פנדלים"].fillna("")
table["אלוף"] = table["אלוף"].apply(lambda x: f"{flag(x)} {x}")
table["סגנית"] = table["סגנית"].apply(lambda x: f"{flag(x)} {x}")
table = table.sort_values("שנה", ascending=False).reset_index(drop=True)
table.columns = ["שנה", "מארחת", "🏆 אלוף", "🥈 סגנית", "תוצאה", "פנדלים", "שערים", "אח״מ"]

st.dataframe(
    table,
    use_container_width=True,
    hide_index=True,
    height=420,
    column_config={
        "שנה": st.column_config.NumberColumn(format="%d"),
        "שערים": st.column_config.NumberColumn(),
    },
)

# ── Footer ────────────────────────────────────────────────────────────────────

st.markdown("""
<div class="footer">
    ⚽ נתוני כל גביעי העולם מ-1930 עד 2022 &nbsp;·&nbsp;
    22 טורנירים &nbsp;·&nbsp; 9 אלופות שונות &nbsp;·&nbsp;
    FIFA World Cup History Dashboard
</div>
""", unsafe_allow_html=True)
