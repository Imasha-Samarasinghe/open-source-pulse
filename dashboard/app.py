import streamlit as st
import snowflake.connector
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ── Page config ────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Open Source Pulse",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ── Theme ── BRIGHTER & MORE VIBRANT ──────────────────────────────────
st.markdown("""
<style>
    .stApp { background-color: #0a0a0f; color: #e8e8f0; }
    .block-container { padding-top: 1.5rem; padding-bottom: 1rem; }

    .metric-card {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        border: 1px solid #2d3a5e;
        border-radius: 14px;
        padding: 20px 22px;
        margin: 3px 0;
        transition: all 0.2s ease;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3);
    }
    .metric-card:hover {
        border-color: #4a7cff;
        box-shadow: 0 4px 16px rgba(74,124,255,0.2);
    }
    .metric-value {
        font-size: 1.9rem;
        font-weight: 800;
        letter-spacing: -0.5px;
        text-shadow: 0 0 10px rgba(74,124,255,0.3);
    }
    .metric-label {
        font-size: 0.68rem;
        color: #8a8ab0;
        letter-spacing: 1.5px;
        text-transform: uppercase;
        margin-top: 5px;
    }
    .metric-sub {
        font-size: 0.73rem;
        color: #6a6a90;
        margin-top: 3px;
    }
    .section-header {
        font-size: 0.65rem;
        color: #7a7aa0;
        letter-spacing: 2px;
        text-transform: uppercase;
        margin-bottom: 10px;
        margin-top: 4px;
    }
    .insight-box {
        background: linear-gradient(135deg, #1a1a2e 0%, #0f1123 100%);
        border: 1px solid #4a7cff;
        border-left: 3px solid #ff6b4a;
        border-radius: 10px;
        padding: 13px 18px;
        margin-bottom: 16px;
        font-size: 0.86rem;
        color: #c4c4e0;
        line-height: 1.6;
        box-shadow: 0 2px 8px rgba(74,124,255,0.1);
    }
    .insight-box strong { color: #ff9f4a; }

    div[data-testid="stTabs"] button {
        color: #7a7aa0;
        font-size: 0.84rem;
        font-weight: 600;
        letter-spacing: 0.3px;
    }
    div[data-testid="stTabs"] button[aria-selected="true"] {
        color: #4a7cff;
        border-bottom: 2px solid #ff6b4a;
    }
    div[data-testid="metric-container"] {
        background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
        border: 1px solid #2d3a5e;
        border-radius: 12px;
        padding: 14px;
    }
</style>
""", unsafe_allow_html=True)

# ── Snowflake ──────────────────────────────────────────────────────────


@st.cache_resource
def get_connection():
    return snowflake.connector.connect(
        account=st.secrets["snowflake"]["account"],
        user=st.secrets["snowflake"]["user"],
        password=st.secrets["snowflake"]["password"],
        warehouse="OSP_WH",
        database="OPEN_SOURCE_PULSE",
        role="ACCOUNTADMIN"
    )


@st.cache_data(ttl=3600)
def query(_conn, sql):
    return pd.read_sql(sql, _conn)


conn = get_connection()

df_timeline = query(
    conn, "SELECT * FROM STAGING_MARTS.mart_activity_timeline ORDER BY event_hour")
df_repos = query(
    conn, "SELECT * FROM STAGING_MARTS.mart_repo_leaderboard ORDER BY star_rank LIMIT 100")
df_languages = query(
    conn, "SELECT * FROM STAGING_MARTS.mart_language_trends ORDER BY language_rank")
df_ai = query(
    conn, "SELECT * FROM STAGING_MARTS.mart_ai_explosion ORDER BY star_rank LIMIT 100")
df_ai_cats = query(conn, """
    SELECT ai_category,
           COUNT(*)   as repo_count,
           SUM(stars) as total_stars,
           SUM(forks) as total_forks
    FROM STAGING_MARTS.mart_ai_explosion
    GROUP BY ai_category
    ORDER BY total_stars DESC
""")

# ── BRIGHT VIBRANT PALETTE ────────────────────────────────────────────
BG = "#0a0a0f"
CARD = "#1a1a2e"
BORDER = "#2d3a5e"
FONT = "#e8e8f0"
GRID = "#252542"

# Bright, high-visibility colors for dark background
BRIGHT = [
    "#4a7cff",   # electric blue
    "#ff6b4a",   # neon coral
    "#00e5a0",   # mint green
    "#ff4ae6",   # hot pink
    "#ffcc00",   # golden yellow
    "#7c3aff",   # vibrant purple
    "#00e5ff",   # cyan
    "#ff3a7c",   # raspberry
]

LAVENDER_SEQ = [
    [0.0, "#1a0a3a"],
    [0.3, "#4a2a8a"],
    [0.6, "#9b5ac4"],
    [0.8, "#ff6bff"],
    [1.0, "#ffffff"],
]

TEAL_SEQ = [
    [0.0, "#0a2a2a"],
    [0.3, "#1a7a6a"],
    [0.6, "#00d4aa"],
    [0.8, "#4affd4"],
    [1.0, "#ffffff"],
]

HOT_SEQ = [
    [0.0, "#3a0a0a"],
    [0.3, "#aa3a2a"],
    [0.6, "#ff6a3a"],
    [0.8, "#ffaa4a"],
    [1.0, "#ffffff"],
]


def chart(title="", height=380):
    return dict(
        title=dict(text=title, font=dict(color="#f0f0ff", size=13,
                   family="sans-serif", weight="bold")),
        plot_bgcolor=CARD,
        paper_bgcolor=CARD,
        font=dict(color=FONT, size=11, family="sans-serif"),
        xaxis=dict(gridcolor=GRID, linecolor=BORDER,
                   zerolinecolor=BORDER, tickfont=dict(color="#aaaacc")),
        yaxis=dict(gridcolor=GRID, linecolor=BORDER,
                   zerolinecolor=BORDER, tickfont=dict(color="#aaaacc")),
        margin=dict(l=44, r=20, t=44, b=44),
        height=height,
        legend=dict(bgcolor=CARD, bordercolor=BORDER,
                    font=dict(color=FONT, size=10)),
    )


def kpi_color(i):
    return BRIGHT[i % len(BRIGHT)]


# ── Header ─────────────────────────────────────────────────────────────
st.markdown("""
<div style='margin-bottom:22px;padding-bottom:16px;
            border-bottom:2px solid #4a7cff;display:flex;
            align-items:baseline;gap:14px'>
    <span style='font-size:1.6rem;font-weight:900;background:linear-gradient(135deg,#4a7cff,#ff6b4a);
                 -webkit-background-clip:text;background-clip:text;color:transparent;
                 letter-spacing:-0.5px'>✦ Open Source Pulse</span>
    <span style='font-size:0.78rem;color:#8a8ab0'>
        GitHub Activity &nbsp;·&nbsp; 2026-01-01 &nbsp;·&nbsp;
        2.25M events &nbsp;·&nbsp; 483K repos
    </span>
</div>
""", unsafe_allow_html=True)

# ── KPIs ───────────────────────────────────────────────────────────────
total_events = int(df_timeline["TOTAL_EVENTS"].sum())
total_stars = int(df_repos["STARS"].sum())
total_repos = int(df_repos["REPO_NAME"].nunique())
ai_events = int(df_ai["TOTAL_EVENTS"].sum())
ai_pct = round(ai_events * 100 / total_events, 1)
peak_hour = int(df_timeline.loc[
    df_timeline["TOTAL_EVENTS"].idxmax(), "EVENT_HOUR"])

kpis = [
    (f"{total_events:,}",  "Total Events",    "Jan 1 2026",         0),
    (f"{total_stars:,}",   "Stars Given",     "Top 100 repos",      1),
    (f"{total_repos:,}",   "Active Repos",    "Stars or forks",     2),
    (f"{ai_events:,}",     "AI/ML Events",    "Keyword matched",    3),
    (f"{ai_pct}%",         "AI Share",        "Of all activity",    4),
    (f"{peak_hour:02d}:00", "Peak Hour UTC",   "Most active hour",   5),
]

cols = st.columns(6)
for col, (val, label, sub, i) in zip(cols, kpis):
    col.markdown(f"""
    <div class='metric-card'>
        <div class='metric-value' style='color:{kpi_color(i)};'>{val}</div>
        <div class='metric-label'>{label}</div>
        <div class='metric-sub'>{sub}</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<div style='margin:20px 0 4px'></div>", unsafe_allow_html=True)

# ── Tabs ───────────────────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "  📈  Activity Timeline  ",
    "  🏆  Repo Leaderboard  ",
    "  💻  Language Trends  ",
    "  🤖  AI / ML Explosion  ",
])

# ─────────────────────────────────────────
# TAB 1 — Activity Timeline
# ─────────────────────────────────────────
with tab1:
    st.markdown("""
    <div class='insight-box'>
        <strong>🔥 Peak hour: 16:00 UTC</strong> — 107,807 events.
        European afternoon overlapping with American morning is when the
        world codes hardest. GitHub goes quiet at 04:00–06:00 UTC
        when Asia winds down and the West hasn't woken up.
    </div>""", unsafe_allow_html=True)

    col_a, col_b = st.columns([3, 1])

    with col_a:
        st.markdown("<div class='section-header'>Hourly event volume by type</div>",
                    unsafe_allow_html=True)
        fig = go.Figure()
        series = [
            ("PUSH_EVENTS",   "Push",          BRIGHT[0]),
            ("STAR_EVENTS",   "Stars",         BRIGHT[1]),
            ("FORK_EVENTS",   "Forks",         BRIGHT[2]),
            ("PR_EVENTS",     "Pull Requests", BRIGHT[3]),
            ("CREATE_EVENTS", "Creates",       BRIGHT[4]),
        ]
        for col_name, label, color in series:
            fig.add_trace(go.Scatter(
                x=df_timeline["EVENT_HOUR"],
                y=df_timeline[col_name],
                name=label,
                line=dict(color=color, width=2.5),
                mode="lines",
                fill='tozeroy' if label == "Push" else None,
                opacity=0.9,
            ))
        fig.update_layout(**chart(height=380))
        fig.update_xaxes(title="Hour (UTC)", dtick=2)
        fig.update_yaxes(title="Events", showgrid=True, gridwidth=0.5)
        st.plotly_chart(fig, use_container_width=True)

    with col_b:
        st.markdown("<div class='section-header'>Mix at peak hour</div>",
                    unsafe_allow_html=True)
        peak_row = df_timeline[
            df_timeline["EVENT_HOUR"] == peak_hour].iloc[0]
        other = (peak_row["TOTAL_EVENTS"]
                 - peak_row["PUSH_EVENTS"] - peak_row["STAR_EVENTS"]
                 - peak_row["FORK_EVENTS"] - peak_row["PR_EVENTS"])
        fig2 = go.Figure(go.Pie(
            labels=["Push", "Stars", "Forks", "PRs", "Other"],
            values=[peak_row["PUSH_EVENTS"], peak_row["STAR_EVENTS"],
                    peak_row["FORK_EVENTS"], peak_row["PR_EVENTS"], other],
            hole=0.54,
            marker=dict(colors=BRIGHT[:5], line=dict(color=CARD, width=2)),
            textinfo="percent+label",
            textfont=dict(size=10, color="#f0f0ff", weight="bold"),
            pull=[0.05, 0, 0, 0, 0],
        ))
        fig2.update_layout(
            paper_bgcolor=CARD, plot_bgcolor=CARD,
            font=dict(color=FONT),
            margin=dict(l=8, r=8, t=8, b=8),
            height=260,
            showlegend=True,
            legend=dict(bgcolor=CARD, font=dict(size=9, color=FONT))
        )
        st.plotly_chart(fig2, use_container_width=True)

        quiet = int(df_timeline.loc[
            df_timeline["TOTAL_EVENTS"].idxmin(), "EVENT_HOUR"])
        st.markdown(f"""
        <div class='metric-card' style='margin-top:10px'>
            <div class='metric-value' style='color:{BRIGHT[3]};
                 font-size:1.4rem'>{quiet:02d}:00 UTC</div>
            <div class='metric-label'>Quietest Hour</div>
            <div class='metric-sub'>
                {int(df_timeline["TOTAL_EVENTS"].min()):,} events
            </div>
        </div>""", unsafe_allow_html=True)

# ─────────────────────────────────────────
# TAB 2 — Repo Leaderboard
# ─────────────────────────────────────────
with tab2:
    st.markdown("""
    <div class='insight-box'>
        <strong>🚀 pathwaycom/pathway</strong> leads with 432 stars in one day —
        a real-time AI data pipeline framework. An AI infrastructure tool
        is the most starred repo on Jan 1 2026.
        <strong>anthropics/skills</strong> appears at #8.
    </div>""", unsafe_allow_html=True)

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown("<div class='section-header'>Top 15 repos by stars</div>",
                    unsafe_allow_html=True)
        top15 = df_repos.head(15).copy()
        top15["SHORT"] = top15["REPO_NAME"].str.split("/").str[1]
        fig = go.Figure(go.Bar(
            x=top15["STARS"],
            y=top15["SHORT"],
            orientation="h",
            marker=dict(color=top15["STARS"],
                        colorscale=LAVENDER_SEQ, showscale=True,
                        colorbar=dict(title="Stars", tickfont=dict(color=FONT))),
            text=top15["STARS"],
            textposition="outside",
            textfont=dict(color="#ffccaa", size=11, weight="bold"),
        ))
        fig.update_layout(**chart(height=480))
        fig.update_layout(yaxis=dict(autorange="reversed",
                          tickfont=dict(color=FONT, size=11)))
        fig.update_xaxes(title="Stars", title_font=dict(color=FONT))
        st.plotly_chart(fig, use_container_width=True)

    with col_b:
        st.markdown("<div class='section-header'>Stars vs forks — bubble = contributors</div>",
                    unsafe_allow_html=True)
        top20 = df_repos.nlargest(20, "ENGAGEMENT_SCORE").copy()
        fig = px.scatter(
            top20, x="STARS", y="FORKS",
            size="UNIQUE_CONTRIBUTORS",
            color="ENGAGEMENT_SCORE",
            hover_name="REPO_NAME",
            color_continuous_scale=HOT_SEQ,
            size_max=45,
        )
        fig.update_layout(**chart(height=480))
        fig.update_traces(marker=dict(line=dict(width=1, color="white")))
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("<div class='section-header'>Full leaderboard — top 50</div>",
                unsafe_allow_html=True)
    st.dataframe(
        df_repos[["REPO_NAME", "STARS", "FORKS", "PUSHES",
                  "PULL_REQUESTS", "UNIQUE_CONTRIBUTORS", "ENGAGEMENT_SCORE"]]
        .head(50).reset_index(drop=True),
        use_container_width=True, height=280
    )

# ─────────────────────────────────────────
# TAB 3 — Language Trends
# ─────────────────────────────────────────
with tab3:
    st.markdown("""
    <div class='insight-box'>
        <strong>💎 JavaScript vs Python</strong> — neck and neck at the top
        (164 vs 155 forks). Rust and C# are tied at 23.
        Go sits at 25. The systems language battle is quietly real.
    </div>""", unsafe_allow_html=True)

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown("<div class='section-header'>Fork activity — top 15 languages</div>",
                    unsafe_allow_html=True)
        top_l = df_languages.head(15)
        fig = go.Figure(go.Bar(
            x=top_l["LANGUAGE"],
            y=top_l["FORK_COUNT"],
            marker=dict(color=top_l["FORK_COUNT"],
                        colorscale=TEAL_SEQ, showscale=True,
                        colorbar=dict(title="Forks", tickfont=dict(color=FONT))),
            text=top_l["FORK_COUNT"],
            textposition="outside",
            textfont=dict(color="#aaffdd", size=11, weight="bold"),
        ))
        fig.update_layout(**chart(height=360))
        fig.update_xaxes(tickangle=-35, tickfont=dict(color=FONT, size=10))
        fig.update_yaxes(title="Fork Count", title_font=dict(color=FONT))
        st.plotly_chart(fig, use_container_width=True)

    with col_b:
        st.markdown("<div class='section-header'>Language share of forks</div>",
                    unsafe_allow_html=True)
        top10 = df_languages.head(10)
        fig = go.Figure(go.Pie(
            labels=top10["LANGUAGE"],
            values=top10["FORK_COUNT"],
            hole=0.54,
            marker=dict(colors=BRIGHT * 2, line=dict(color=CARD, width=2)),
            textinfo="label+percent",
            textfont=dict(size=10, color="#f0f0ff", weight="bold"),
            insidetextorientation="radial",
            pull=[0.05 if i == 0 else 0 for i in range(10)],
        ))
        fig.update_layout(
            paper_bgcolor=CARD, plot_bgcolor=CARD,
            font=dict(color=FONT),
            margin=dict(l=10, r=10, t=10, b=10),
            height=360, showlegend=False,
        )
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("<div class='section-header'>Systems language battle — C++ · Go · Rust · C</div>",
                unsafe_allow_html=True)
    systems = df_languages[
        df_languages["LANGUAGE"].isin(["Rust", "C++", "Go", "C"])
    ].set_index("LANGUAGE").reindex(["C++", "Go", "Rust", "C"]).reset_index()

    s1, s2, s3, s4 = st.columns(4)
    for col, (_, row), color in zip(
            [s1, s2, s3, s4], systems.iterrows(), BRIGHT):
        col.markdown(f"""
        <div class='metric-card'>
            <div class='metric-value' style='color:{color};
                 font-size:1.6rem'>{int(row['FORK_COUNT'])}</div>
            <div class='metric-label'>{row['LANGUAGE']} forks</div>
            <div class='metric-sub'>
                {int(row['UNIQUE_REPOS'])} repos
                · rank #{int(row['LANGUAGE_RANK'])}
            </div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<div style='margin-top:18px'></div>", unsafe_allow_html=True)
    st.markdown("<div class='section-header'>Efficiency — forks per repo by language</div>",
                unsafe_allow_html=True)
    fig = px.scatter(
        df_languages, x="UNIQUE_REPOS", y="FORK_COUNT",
        size="UNIQUE_DEVS", color="FORKS_PER_REPO",
        hover_name="LANGUAGE", text="LANGUAGE",
        color_continuous_scale=TEAL_SEQ, size_max=40,
    )
    fig.update_traces(textposition="top center",
                      textfont=dict(size=10, color="#ffccaa", weight="bold"),
                      marker=dict(line=dict(width=1, color="white")))
    fig.update_layout(**chart(height=320))
    fig.update_xaxes(title="Unique Repos", title_font=dict(color=FONT))
    fig.update_yaxes(title="Fork Count", title_font=dict(color=FONT))
    st.plotly_chart(fig, use_container_width=True)

# ─────────────────────────────────────────
# TAB 4 — AI / ML Explosion
# ─────────────────────────────────────────
with tab4:
    st.markdown("""
    <div class='insight-box'>
        <strong>🤖 9.7% of all GitHub activity on Jan 1 2026 was AI-related.</strong>
        50,481 AI repos active in a single day. LLM repos generate 4× more
        stars per repo than general AI projects. Claude and ChatGPT repos
        both appear in the global top 20.
    </div>""", unsafe_allow_html=True)

    col_a, col_b = st.columns(2)

    with col_a:
        st.markdown("<div class='section-header'>Stars vs forks by AI category</div>",
                    unsafe_allow_html=True)
        fig = go.Figure()
        fig.add_trace(go.Bar(
            name="Stars", x=df_ai_cats["AI_CATEGORY"],
            y=df_ai_cats["TOTAL_STARS"],
            marker_color=BRIGHT[0], opacity=0.85,
            marker_line=dict(color="white", width=1),
        ))
        fig.add_trace(go.Bar(
            name="Forks", x=df_ai_cats["AI_CATEGORY"],
            y=df_ai_cats["TOTAL_FORKS"],
            marker_color=BRIGHT[1], opacity=0.85,
            marker_line=dict(color="white", width=1),
        ))
        fig.update_layout(**chart(height=340))
        fig.update_layout(barmode="group", legend=dict(bgcolor=CARD))
        st.plotly_chart(fig, use_container_width=True)

    with col_b:
        st.markdown("<div class='section-header'>Top 20 AI repos by stars</div>",
                    unsafe_allow_html=True)
        top_ai = df_ai.head(20).copy()
        top_ai["SHORT"] = top_ai["REPO_NAME"].str.split("/").str[1]
        fig = go.Figure(go.Bar(
            x=top_ai["STARS"],
            y=top_ai["SHORT"],
            orientation="h",
            marker=dict(color=top_ai["STARS"],
                        colorscale=LAVENDER_SEQ, showscale=True,
                        colorbar=dict(title="Stars", tickfont=dict(color=FONT))),
            text=top_ai["STARS"],
            textposition="outside",
            textfont=dict(color="#ffccaa", size=11, weight="bold"),
        ))
        fig.update_layout(**chart(height=340))
        fig.update_layout(yaxis=dict(autorange="reversed",
                          tickfont=dict(color=FONT, size=10)))
        st.plotly_chart(fig, use_container_width=True)

    col_c, col_d = st.columns(2)

    with col_c:
        st.markdown("<div class='section-header'>Repo count by category</div>",
                    unsafe_allow_html=True)
        fig = go.Figure(go.Pie(
            labels=df_ai_cats["AI_CATEGORY"],
            values=df_ai_cats["REPO_COUNT"],
            hole=0.54,
            marker=dict(colors=BRIGHT, line=dict(color=CARD, width=2)),
            textinfo="label+percent",
            textfont=dict(size=10, color="#f0f0ff", weight="bold"),
            pull=[0.05, 0, 0, 0],
        ))
        fig.update_layout(
            paper_bgcolor=CARD, plot_bgcolor=CARD,
            font=dict(color=FONT),
            margin=dict(l=10, r=10, t=10, b=10),
            height=300, showlegend=False,
        )
        st.plotly_chart(fig, use_container_width=True)

    with col_d:
        st.markdown("<div class='section-header'>Stars per repo — which category punches hardest</div>",
                    unsafe_allow_html=True)
        df_ai_cats["STARS_PER_REPO"] = (
            df_ai_cats["TOTAL_STARS"] / df_ai_cats["REPO_COUNT"]
        ).round(2)
        fig = go.Figure(go.Bar(
            x=df_ai_cats["AI_CATEGORY"],
            y=df_ai_cats["STARS_PER_REPO"],
            marker=dict(color=df_ai_cats["STARS_PER_REPO"],
                        colorscale=HOT_SEQ, showscale=True,
                        colorbar=dict(title="Stars/Repo", tickfont=dict(color=FONT))),
            text=df_ai_cats["STARS_PER_REPO"].round(2),
            textposition="outside",
            textfont=dict(color="#aaffdd", size=11, weight="bold"),
            marker_line=dict(color="white", width=1),
        ))
        fig.update_layout(**chart(height=300))
        fig.update_yaxes(title="Stars per Repo", title_font=dict(color=FONT))
        st.plotly_chart(fig, use_container_width=True)

    st.markdown("<div class='section-header'>Full AI repo table — top 50</div>",
                unsafe_allow_html=True)
    st.dataframe(
        df_ai[["REPO_NAME", "AI_CATEGORY", "STARS", "FORKS",
               "TOTAL_EVENTS", "UNIQUE_DEVS", "POPULARITY_SCORE"]]
        .head(50).reset_index(drop=True),
        use_container_width=True, height=280
    )
