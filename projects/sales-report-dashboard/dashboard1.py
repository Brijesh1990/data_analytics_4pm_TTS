
import streamlit as st
import pandas as pd
import numpy as np
import openpyxl
import plotly.express as px

# ---------------------------------
# PAGE CONFIGURATION
# ---------------------------------
st.set_page_config(
    page_title="Sales Analytics Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------------------------
# CUSTOM CSS
# ---------------------------------
st.markdown("""
<style>

/* Main background */
.stApp {
    background: #f4f7fb;
    color: #1e293b;
}

/* Header */
.main-title {
    font-size: 32px;
    font-weight: 800;
    color: #172554;
    margin-bottom: 5px;
}

.subtitle {
    color: #64748b;
    font-size: 15px;
    margin-bottom: 25px;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #111827, #1e293b);
}

[data-testid="stSidebar"] * {
    color: white !important;
}

.sidebar-heading {
    font-size: 25px;
    font-weight: 800;
    text-align: center;
    padding: 20px 5px;
}

/* KPI Cards */
.kpi-card {
    padding: 22px;
    border-radius: 16px;
    color: white;
    min-height: 135px;
    box-shadow: 0 5px 18px rgba(0,0,0,0.08);
    transition: 0.3s ease;
}

.kpi-card:hover {
    transform: translateY(-5px);
    box-shadow: 0 10px 25px rgba(0,0,0,0.15);
}

.kpi-title {
    font-size: 14px;
    font-weight: 600;
    opacity: 0.9;
}

.kpi-value {
    font-size: 27px;
    font-weight: 800;
    margin-top: 12px;
}

.kpi-icon {
    font-size: 25px;
    float: right;
}

/* Section heading */
.section-heading {
    color: #172554;
    font-size: 22px;
    font-weight: 750;
    margin-top: 25px;
    margin-bottom: 15px;
}

/* Content container */
[data-testid="stMetric"] {
    background: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #e2e8f0;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
}

/* Buttons */
.stButton button {
    background: #2563eb;
    color: white;
    border-radius: 8px;
    border: none;
    font-weight: 600;
}

.stButton button:hover {
    background: #1d4ed8;
    color: white;
}

/* Responsive */
@media (max-width: 768px) {
    .main-title {
        font-size: 24px;
    }

    .kpi-value {
        font-size: 21px;
    }

    .kpi-card {
        margin-bottom: 10px;
    }
}

</style>
""", unsafe_allow_html=True)


# ---------------------------------
# LOAD EXCEL DATA
# ---------------------------------
@st.cache_data
def load_data():
    data = pd.read_excel(
        "Sales.xlsx",
        engine="openpyxl",
        sheet_name="Sales"
    )

    data["Revenue"] = pd.to_numeric(
        data["Revenue"], errors="coerce"
    )

    data = data.dropna(subset=["Product", "Revenue"])

    return data


try:
    df = load_data()

except Exception as e:
    st.error(f"Unable to load Sales.xlsx: {e}")
    st.info("Keep Sales.xlsx in the same folder as app.py.")
    st.stop()


# ---------------------------------
# SIDEBAR
# ---------------------------------
with st.sidebar:

    st.markdown(
        '<div class="sidebar-heading">📊 SalesPro</div>',
        unsafe_allow_html=True
    )

    st.divider()

    st.subheader("Navigation")

    page = st.radio(
        "Select Dashboard",
        [
            "🏠 Overview",
            "📊 Sales Analytics",
            "📋 Sales Records",
            "📈 Reports"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.subheader("Filters")

    products = sorted(df["Product"].astype(str).unique())

    selected_products = st.multiselect(
        "Select Products",
        products,
        default=products
    )

    st.divider()

    st.caption("SalesPro Analytics v1.0")
    st.caption("© 2026 Sales Dashboard")


# ---------------------------------
# FILTER DATA
# ---------------------------------
filtered_df = df[
    df["Product"].astype(str).isin(selected_products)
].copy()

if filtered_df.empty:
    st.warning("Please select at least one product.")
    st.stop()


# ---------------------------------
# CALCULATE KPI
# ---------------------------------
total_products = filtered_df["Product"].nunique()
max_sale = filtered_df["Revenue"].max()
average_sale = filtered_df["Revenue"].mean()
total_revenue = filtered_df["Revenue"].sum()


# ---------------------------------
# DASHBOARD HEADER
# ---------------------------------
st.markdown(
    '<div class="main-title">Sales Analytics Dashboard 🚀</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Monitor your business performance and sales insights in real time.'
    '</div>',
    unsafe_allow_html=True
)

st.success("✔ Sales Dashboard Generated Successfully")


# ---------------------------------
# OVERVIEW PAGE
# ---------------------------------
if page == "🏠 Overview":

    st.markdown(
        '<div class="section-heading">Business Overview</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3, col4 = st.columns(4)

    cards = [
        (col1, "Total Products", f"{total_products:,}", "📦",
         "linear-gradient(135deg,#2563eb,#60a5fa)"),
        (col2, "Maximum Sale", f"₹{max_sale:,.2f}", "💰",
         "linear-gradient(135deg,#059669,#34d399)"),
        (col3, "Average Sale", f"₹{average_sale:,.2f}", "📈",
         "linear-gradient(135deg,#7c3aed,#a78bfa)"),
        (col4, "Total Revenue", f"₹{total_revenue:,.2f}", "💎",
         "linear-gradient(135deg,#ea580c,#fb923c)")
    ]

    for col, title, value, icon, gradient in cards:
        with col:
            st.markdown(f"""
            <div class="kpi-card" style="background:{gradient}">
                <div class="kpi-icon">{icon}</div>
                <div class="kpi-title">{title}</div>
                <div class="kpi-value">{value}</div>
            </div>
            """, unsafe_allow_html=True)

    # Revenue summary
    st.markdown(
        '<div class="section-heading">Revenue Summary</div>',
        unsafe_allow_html=True
    )

    st.metric(
        label="Overall Revenue",
        value=f"₹{total_revenue:,.2f}"
    )

    # Charts
    col1, col2 = st.columns(2)

    with col1:

        pie_data = filtered_df.groupby(
            "Product", as_index=False
        )["Revenue"].sum()

        pie_chart = px.pie(
            pie_data,
            names="Product",
            values="Revenue",
            hole=0.55,
            title="Product-wise Revenue Distribution",
            color_discrete_sequence=px.colors.qualitative.Set2
        )

        pie_chart.update_traces(
            textposition="inside",
            textinfo="percent+label"
        )

        pie_chart.update_layout(
            template="plotly_white",
            legend_title="Products"
        )

        st.plotly_chart(
            pie_chart,
            use_container_width=True
        )

    with col2:

        bar_data = filtered_df.groupby(
            "Product", as_index=False
        )["Revenue"].sum()

        bar_chart = px.bar(
            bar_data,
            x="Product",
            y="Revenue",
            title="Product-wise Revenue Comparison",
            color="Revenue",
            color_continuous_scale="Blues",
            text_auto=".2s"
        )

        bar_chart.update_layout(
            template="plotly_white",
            xaxis_title="Product",
            yaxis_title="Revenue (₹)"
        )

        st.plotly_chart(
            bar_chart,
            use_container_width=True
        )


# ---------------------------------
# SALES ANALYTICS PAGE
# ---------------------------------
elif page == "📊 Sales Analytics":

    st.markdown(
        '<div class="section-heading">Detailed Sales Analytics</div>',
        unsafe_allow_html=True
    )

    sales_data = filtered_df.groupby(
        "Product", as_index=False
    )["Revenue"].sum()

    line_chart = px.line(
        sales_data,
        x="Product",
        y="Revenue",
        markers=True,
        title="Revenue Trend by Product",
        line_shape="spline"
    )

    line_chart.update_traces(
        line=dict(width=4),
        marker=dict(size=10)
    )

    line_chart.update_layout(template="plotly_white")

    st.plotly_chart(
        line_chart,
        use_container_width=True
    )

    st.subheader("Revenue Breakdown")

    st.dataframe(
        sales_data,
        use_container_width=True,
        hide_index=True
    )


# ---------------------------------
# SALES RECORDS PAGE
# ---------------------------------
elif page == "📋 Sales Records":

    st.markdown(
        '<div class="section-heading">Sales Records</div>',
        unsafe_allow_html=True
    )

    search = st.text_input(
        "🔍 Search Product",
        placeholder="Enter product name..."
    )

    records = filtered_df.copy()

    if search:
        records = records[
            records["Product"].astype(str).str.contains(
                search,
                case=False,
                na=False
            )
        ]

    st.dataframe(
        records,
        use_container_width=True,
        hide_index=True
    )

    st.info(f"Total Records: {len(records)}")


# ---------------------------------
# REPORTS PAGE
# ---------------------------------
elif page == "📈 Reports":

    st.markdown(
        '<div class="section-heading">Sales Report</div>',
        unsafe_allow_html=True
    )

    report = filtered_df.groupby(
        "Product", as_index=False
    )["Revenue"].sum()

    report["Revenue"] = report["Revenue"].round(2)

    st.dataframe(
        report,
        use_container_width=True,
        hide_index=True
    )

    # Export Excel
    excel_data = report.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇ Download Sales Report CSV",
        data=excel_data,
        file_name="Sales_Report.csv",
        mime="text/csv",
        use_container_width=True
    )


# ---------------------------------
# FOOTER
# ---------------------------------
st.divider()

st.markdown("""
<div style="
    text-align:center;
    padding:15px;
    color:#64748b;
    font-size:13px;
">
    © 2026 SalesPro Analytics Dashboard |
    Designed with Streamlit & Plotly 🚀
</div>
""", unsafe_allow_html=True)
