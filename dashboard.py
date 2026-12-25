
import statistics
import pandas as pd
import plotly.express as px
import streamlit as st


def show_dashboard(df):

    # ==========================================
    # LUXURY BROWN & CREAM CSS
    # ==========================================

    st.markdown("""
    <style>

    .stApp {
        background: #F5F0E8;
        color: #382820;
        font-family: 'Segoe UI', sans-serif;
    }

    .block-container {
        max-width: 1450px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }

    #MainMenu, footer {
        visibility: hidden;
    }

    /* SIDEBAR */
    [data-testid="stSidebar"] {
        background: #35251F;
        border-right: 2px solid #80604B;
    }

    [data-testid="stSidebar"] * {
        color: #F8EFE3;
    }

    /* HERO */
    .hero {
        background: linear-gradient(
            135deg, #35251F, #674638, #A67C5B
        );
        padding: 42px;
        border-radius: 22px;
        margin-bottom: 28px;
        box-shadow: 0 10px 30px rgba(53,37,31,0.15);
    }

    .hero-tag {
        color: #E8C9A8;
        font-size: 12px;
        font-weight: bold;
        letter-spacing: 3px;
    }

    .hero-title {
        color: #FFF9F0;
        font-size: 38px;
        font-weight: 800;
        margin: 15px 0;
    }

    .hero-description {
        color: #F0DFCE;
        font-size: 15px;
        line-height: 1.8;
    }

    /* KPI CARDS */
    .kpi-card {
        background: #FFFCF7;
        border: 1px solid #E6D8C8;
        border-left: 5px solid #8B624B;
        padding: 23px;
        border-radius: 17px;
        min-height: 145px;
        box-shadow: 0 5px 18px rgba(60,40,30,0.07);
        transition: 0.3s;
    }

    .kpi-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 25px rgba(60,40,30,0.13);
    }

    .kpi-label {
        color: #8D7666;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 1px;
    }

    .kpi-value {
        color: #493126;
        font-size: 32px;
        font-weight: 800;
        margin-top: 17px;
    }

    .kpi-description {
        color: #A18D7C;
        font-size: 12px;
        margin-top: 7px;
    }

    .section-heading {
        color: #493126;
        font-size: 23px;
        font-weight: 750;
        margin-top: 30px;
        margin-bottom: 15px;
    }

    /* STREAMLIT METRICS */
    [data-testid="stMetric"] {
        background: #FFFCF7;
        border: 1px solid #E6D8C8;
        border-radius: 14px;
        padding: 18px;
    }

    /* TABLE AND CHART */
    [data-testid="stDataFrame"],
    [data-testid="stPlotlyChart"] {
        background: #FFFCF7;
        border: 1px solid #E6D8C8;
        border-radius: 16px;
        padding: 10px;
    }

    /* BUTTONS */
    .stButton button,
    .stDownloadButton button {
        background: #76513D;
        color: white;
        border: none;
        border-radius: 10px;
        padding: 10px 20px;
        font-weight: 600;
    }

    .stButton button:hover,
    .stDownloadButton button:hover {
        background: #35251F;
        color: white;
    }

    hr {
        border-color: #E6D8C8;
    }

    </style>
    """, unsafe_allow_html=True)

    # ==========================================
    # SIDEBAR
    # ==========================================

    st.sidebar.markdown("""
    <div style="padding:20px 5px 30px 5px;">
    <h1 style="color:#F1D7BA;">☕ WEEKLYTICS</h1>
    <p style="font-size:11px;letter-spacing:3px;">SALES INTELLIGENCE</p>
    <hr>
    <h4>MAIN MENU</h4>
    <p>🏠 Overview</p>
    <p>📊 Performance Analytics</p>
    <p>📋 Sales Records</p>
    <hr>
    <h4>ABOUT</h4>
    <p>Weekly Business Intelligence</p>
    <p>Powered by Python & Streamlit</p>
    </div>
    """, unsafe_allow_html=True)

    # ==========================================
    # HERO SECTION
    # ==========================================

    st.markdown("""
    <div class="hero">
    <div class="hero-tag">✦ BUSINESS INTELLIGENCE PLATFORM</div>
    <div class="hero-title">Welcome to Weeklytics 🤎</div>
    <div class="hero-description">
    Your business. Your numbers. Your growth.<br>
    Explore weekly sales performance and discover meaningful business insights.
    </div>
    </div>
    """, unsafe_allow_html=True)

    st.success("✓ Your weekly sales report is ready!")

    # ==========================================
    # CALCULATIONS
    # ==========================================

    sales = df["Sales (Units)"]

    total = sales.sum()
    maximum = sales.max()
    minimum = sales.min()
    average = sales.mean()
    median = statistics.median(sales)
    mode = statistics.mode(sales)

    # ==========================================
    # KPI CARDS
    # ==========================================

    st.markdown(
        '<div class="section-heading">✦ Business Overview</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    cards = [
        (col1, "💰 TOTAL SALES", total, "Total units sold"),
        (col2, "🚀 MAXIMUM SALES", maximum, "Highest units sold"),
        (col3, "📉 MINIMUM SALES", minimum, "Lowest units sold"),
        (col4, "📊 AVERAGE SALES", f"{average:.2f}", "Average units sold"),
    ]

    for column, label, value, description in cards:
        with column:
            st.markdown(f"""
            <div class="kpi-card">
                <div class="kpi-label">{label}</div>
                <div class="kpi-value">{value}</div>
                <div class="kpi-description">{description}</div>
            </div>
            """, unsafe_allow_html=True)

    # ==========================================
    # STATISTICAL ANALYSIS
    # ==========================================

    st.markdown(
        '<div class="section-heading">📈 Statistical Analysis</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Median Sales", f"{median:.2f}")
    c2.metric("Mode Sales", f"{mode:.2f}")
    c3.metric(
        "Standard Deviation",
        f"{statistics.stdev(sales):.2f}" if len(sales) > 1 else "N/A"
    )

    # ==========================================
    # FILTER
    # ==========================================

    st.markdown(
        '<div class="section-heading">🔎 Explore Sales Data</div>',
        unsafe_allow_html=True
    )

    selected_day = st.multiselect(
        "Select Day",
        options=df["Day"].dropna().unique(),
        default=list(df["Day"].dropna().unique())
    )

    filtered_df = df[df["Day"].isin(selected_day)]

    # ==========================================
    # CHARTS
    # ==========================================

    st.markdown(
        '<div class="section-heading">📊 Sales Analytics</div>',
        unsafe_allow_html=True
    )

    chart1, chart2 = st.columns(2)

    with chart1:
        bar_fig = px.bar(
            filtered_df,
            x="Day",
            y="Sales (Units)",
            color="Day Type",
            text="Sales (Units)",
            title="Day-wise Sales Performance",
            color_discrete_map={
                "Weekday": "#795548",
                "Weekend": "#C18B62"
            }
        )

        bar_fig.update_layout(
            paper_bgcolor="#FFFCF7",
            plot_bgcolor="#FFFCF7",
            font_color="#493126",
            title_font_size=17
        )

        st.plotly_chart(bar_fig, use_container_width=True)

    with chart2:
        pie_fig = px.pie(
            filtered_df,
            names="Product",
            values="Sales (Units)",
            hole=0.55,
            title="Product-wise Sales Distribution",
            color_discrete_sequence=[
                "#493126",
                "#795548",
                "#A97954",
                "#C18B62",
                "#D9B99B",
                "#E9D7C3"
            ]
        )

        pie_fig.update_layout(
            paper_bgcolor="#FFFCF7",
            font_color="#493126",
            title_font_size=17
        )

        st.plotly_chart(pie_fig, use_container_width=True)

    # ==========================================
    # SALES TABLE
    # ==========================================

    st.markdown(
        '<div class="section-heading">📋 Weekly Sales Records</div>',
        unsafe_allow_html=True
    )

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    # ==========================================
    # DOWNLOAD REPORT
    # ==========================================

    st.markdown(
        '<div class="section-heading">📥 Download Your Report</div>',
        unsafe_allow_html=True
    )

    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇ Download Sales Report",
        data=csv,
        file_name="Weekly_Sales_Report.csv",
        mime="text/csv"
    )

    # ==========================================
    # FOOTER
    # ==========================================

    st.markdown("""
    <hr>
    <center>
    <p style="color:#987D69;font-size:12px;">
    © 2026 WEEKLYTICS | BUSINESS INTELLIGENCE<br>
    Designed with 🤎 using Python & Streamlit
    </p>
    </center>
    """, unsafe_allow_html=True)
