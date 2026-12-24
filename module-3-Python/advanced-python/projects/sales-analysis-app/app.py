
import streamlit as st
import pandas as pd
import statistics
import plotly.express as px

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Angel One Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f3f6fc;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg,#101c36,#1d355e);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.main-title {
    font-size: 30px;
    font-weight: 800;
    color: #172b50;
}

.subtitle {
    color: #8490a5;
    font-size: 14px;
}

.kpi-card {
    background: white;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #e8edf5;
    box-shadow: 0 5px 18px rgba(30,50,90,0.06);
    transition: 0.3s;
}

.kpi-card:hover {
    transform: translateY(-5px);
}

.kpi-label {
    color: #77839a;
    font-size: 13px;
    font-weight: 600;
}

.kpi-value {
    color: #172b50;
    font-size: 27px;
    font-weight: 800;
    margin-top: 10px;
}

.section-title {
    font-size: 21px;
    font-weight: 700;
    color: #172b50;
}

.st-emotion-cache-0,.stMarkdownEllipsis 
{
color:black;    
}
</style>
""", unsafe_allow_html=True)


# ---------------- DATASET ----------------
data = {
    "name": [
        "bhavika", "dhruv", "kalpit",
        "smith", "bahvesh", "sukesh"
    ],
    "qty": [25, 35, 5, 15, 9, 12],
    "price": [2500, 35500, 15500, 8500, 12800, 14850],
    "added_date": [
        "12-12-2026", "09-12-2026",
        "03-12-2026", "01-12-2026",
        "05-12-2026", "19-12-2026"
    ]
}

df = pd.DataFrame(data)

df["added_date"] = pd.to_datetime(
    df["added_date"],
    format="%d-%m-%Y"
)

df["revenue"] = df["qty"] * df["price"]


# ---------------- SIDEBAR ----------------
with st.sidebar:

    st.markdown("""
    <div style="text-align:center;padding:20px;">
        <h1>📊</h1>
        <h2>ANGEL ONE</h2>
        <p>BUSINESS ANALYTICS</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    menu = st.radio(
        "MAIN MENU",
        [
            "🏠 Dashboard",
            "👥 Customers",
            "📊 Analytics",
            "📋 Reports",
            "⚙️ Settings"
        ]
    )

    st.divider()

    st.subheader("Dashboard Filters")

    selected_customer = st.multiselect(
        "Select Customer",
        options=df["name"].unique(),
        default=df["name"].unique()
    )

    st.caption("Angel One Analytics v1.0")


# ---------------- FILTER DATA ----------------
filtered_df = df[
    df["name"].isin(selected_customer)
].copy()


# ---------------- HEADER ----------------
st.markdown(
    '<div class="main-title">Dashboard Overview 👋</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Monitor your business performance and sales analytics.</div>',
    unsafe_allow_html=True
)

st.write("")


# ---------------- DASHBOARD ----------------
if menu == "🏠 Dashboard":

    st.markdown("### 📈 Business Performance")

    total_revenue = filtered_df["price"].sum()
    max_sale = filtered_df["price"].max() if not filtered_df.empty else 0
    avg_sale = filtered_df["price"].mean() if not filtered_df.empty else 0
    total_users = len(filtered_df)

    # KPI CARDS
    c1, c2, c3, c4 = st.columns(4)

    cards = [
        (c1, "💰", "Total Sales", f"₹{total_revenue:,.0f}"),
        (c2, "📈", "Maximum Sale", f"₹{max_sale:,.0f}"),
        (c3, "📊", "Average Sale", f"₹{avg_sale:,.0f}"),
        (c4, "👥", "Total Customers", str(total_users))
    ]

    for col, icon, label, value in cards:
        with col:
            st.markdown(f"""
            <div class="kpi-card">
                <div style="font-size:25px">{icon}</div>
                <div class="kpi-label">{label}</div>
                <div class="kpi-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    st.write("")

    # ---------------- CHARTS ----------------
    st.markdown(
        '<div class="section-title">📊 Sales Visualization</div>',
        unsafe_allow_html=True
    )

    if not filtered_df.empty:

        col1, col2 = st.columns(2)

        # BAR CHART
        with col1:

            st.subheader("Customer Wise Sales")

            bar_chart = px.bar(
                filtered_df,
                x="name",
                y="price",
                color="name",
                text="price",
                template="plotly_white",
                title="Sales Amount by Customer"
            )

            bar_chart.update_layout(
                height=400,
                showlegend=False,
                xaxis_title="Customer",
                yaxis_title="Sales (₹)",
                margin=dict(l=20, r=20, t=60, b=20)
            )

            bar_chart.update_traces(
                textposition="outside"
            )

            st.plotly_chart(
                bar_chart,
                use_container_width=True,
                key="bar_chart"
            )

        # DONUT CHART
        with col2:

            st.subheader("Sales Distribution")

            pie_chart = px.pie(
                filtered_df,
                names="name",
                values="price",
                hole=0.5,
                template="plotly_white",
                title="Customer Sales Percentage"
            )

            pie_chart.update_traces(
                textinfo="label+percent",
                textposition="inside"
            )

            pie_chart.update_layout(
                height=400,
                margin=dict(l=20, r=20, t=60, b=20)
            )

            st.plotly_chart(
                pie_chart,
                use_container_width=True,
                key="pie_chart"
            )

    else:
        st.warning("Please select at least one customer to display charts.")

    # ---------------- STATISTICS ----------------
    st.divider()

    st.markdown("### 📋 Statistical Analysis")

    if not filtered_df.empty:

        s1, s2, s3, s4 = st.columns(4)

        s1.metric(
            "Minimum Sale",
            f"₹{filtered_df['price'].min():,.0f}"
        )

        s2.metric(
            "Median Sale",
            f"₹{statistics.median(filtered_df['price']):,.0f}"
        )

        s3.metric(
            "Total Quantity",
            filtered_df["qty"].sum()
        )

        s4.metric(
            "Standard Deviation",
            f"₹{filtered_df['price'].std():,.2f}"
            if len(filtered_df) > 1 else "N/A"
        )

    # ---------------- TABLE ----------------
    st.divider()

    st.markdown("### 👥 Customer Records")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    # ---------------- DOWNLOAD ----------------
    st.download_button(
        label="⬇️ Download CSV Report",
        data=filtered_df.to_csv(index=False).encode("utf-8"),
        file_name="angel_one_report.csv",
        mime="text/csv"
    )


# ---------------- CUSTOMERS ----------------
elif menu == "👥 Customers":

    st.header("👥 Customer Management")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    st.metric("Total Customers", len(filtered_df))


# ---------------- ANALYTICS ----------------
elif menu == "📊 Analytics":

    st.header("📊 Advanced Analytics")

    if not filtered_df.empty:

        fig = px.scatter(
            filtered_df,
            x="qty",
            y="price",
            size="price",
            color="name",
            hover_name="name",
            title="Quantity vs Sales Price"
        )

        st.plotly_chart(
            fig,
            use_container_width=True
        )

        st.subheader("Statistical Summary")

        st.dataframe(
            filtered_df["price"].describe().to_frame(),
            use_container_width=True
        )

    else:
        st.info("No customer data available.")


# ---------------- REPORTS ----------------
elif menu == "📋 Reports":

    st.header("📋 Business Reports")

    st.metric(
        "Total Sales",
        f"₹{filtered_df['price'].sum():,.0f}"
    )

    st.dataframe(filtered_df, use_container_width=True)

    st.download_button(
        "Download Report",
        filtered_df.to_csv(index=False).encode("utf-8"),
        "business_report.csv",
        "text/csv"
    )


# ---------------- SETTINGS ----------------
elif menu == "⚙️ Settings":

    st.header("⚙️ Dashboard Settings")

    st.success("Dashboard running successfully!")

    st.write("Application: Angel One Analytics")
    st.write("Version: 1.0.0")
    st.write("Framework: Streamlit")
    st.write("Charts: Plotly")


# ---------------- FOOTER ----------------
st.divider()

st.markdown("""
<div style="text-align:center;color:#8490a5;padding:20px;">
    © 2026 Angel One Analytics |
    Designed with ❤️ using Streamlit & Plotly
</div>
""", unsafe_allow_html=True)
