import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# =========================================================
# GROWW-STYLE INVESTMENT ANALYTICS DASHBOARD
# Single-file Streamlit application
# Demo data only - not connected to Groww or live exchanges
# =========================================================

st.set_page_config(
    page_title="Groww | Investment Analytics",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------- CSS ---------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] { font-family: Inter, sans-serif; }
.stApp { background: #f6f8fb; color: #20252d; }
[data-testid="stSidebar"] { background: #ffffff; border-right: 1px solid #e8edf2; }
[data-testid="stSidebar"] * { color: #20252d; }
.block-container { padding-top: 1.6rem; padding-bottom: 2rem; }
.brand { color: #00b386; font-size: 32px; font-weight: 800; letter-spacing: -1.5px; }
.page-title { color: #17212b; font-size: 30px; font-weight: 800; margin-bottom: 2px; }
.sub-title { color: #7d8793; font-size: 13px; }
.kpi-card {
    background: #fff; border: 1px solid #e9eef2; border-radius: 15px;
    padding: 19px 20px; min-height: 132px;
    box-shadow: 0 4px 16px rgba(20,40,60,.035);
}
.kpi-label { color: #7d8793; font-size: 13px; font-weight: 600; }
.kpi-value { color: #20252d; font-size: 25px; font-weight: 800; margin: 9px 0 5px; }
.kpi-note { color: #00a878; font-size: 12px; font-weight: 700; }
.kpi-note.negative { color: #df5353; }
.section-heading { font-size: 20px; font-weight: 750; color: #20252d; margin: 8px 0 12px; }
div[data-testid="stMetric"] {
    background: white; border: 1px solid #e9eef2; border-radius: 12px;
    padding: 13px 15px;
}
.stButton > button, .stDownloadButton > button {
    background: #00b386; color: white; border: 0; border-radius: 8px; font-weight: 650;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    background: #009c75; color: white; border: 0;
}
div[data-testid="stDataFrame"] { background: white; }
.small-muted { color: #89939e; font-size: 12px; }
</style>
""", unsafe_allow_html=True)

# ---------------------- SAMPLE DATA ----------------------
# Values are illustrative and should not be treated as live prices.
data = {
    "Company": [
        "Reliance Industries", "Tata Consultancy Services", "HDFC Bank",
        "Infosys", "ICICI Bank", "Wipro", "ITC", "Adani Enterprises"
    ],
    "Symbol": [
        "RELIANCE", "TCS", "HDFCBANK", "INFY",
        "ICICIBANK", "WIPRO", "ITC", "ADANIENT"
    ],
    "Sector": [
        "Energy", "IT", "Banking", "IT",
        "Banking", "IT", "FMCG", "Infrastructure"
    ],
    "Quantity": [10, 15, 20, 12, 18, 25, 30, 8],
    "Buy_Price": [1200, 3500, 1450, 1400, 950, 450, 420, 2200],
    "Current_Price": [1350, 3750, 1520, 1550, 1050, 420, 460, 2100]
}
df = pd.DataFrame(data)

df["Investment"] = df["Quantity"] * df["Buy_Price"]
df["Current_Value"] = df["Quantity"] * df["Current_Price"]
df["Profit_Loss"] = df["Current_Value"] - df["Investment"]
df["Returns_%"] = (
    df["Profit_Loss"] / df["Investment"].replace(0, pd.NA) * 100
).fillna(0).round(2)

# ---------------------- SIDEBAR ---------------------------
with st.sidebar:
    st.markdown(
        '<div style="text-align:center;padding:12px 0 18px">'
        '<div class="brand">groww.</div>'
        '<div class="small-muted">INVESTMENT ANALYTICS</div></div>',
        unsafe_allow_html=True
    )
    st.divider()
    page = st.radio(
        "MAIN MENU",
        ["🏠 Dashboard", "💼 My Portfolio", "👀 Market Watch",
         "📊 Analytics", "📑 Reports", "⚙️ Settings"],
        label_visibility="visible"
    )
    st.divider()
    st.markdown("### Portfolio filters")
    selected_symbols = st.multiselect(
        "Choose stocks",
        options=df["Symbol"].tolist(),
        default=df["Symbol"].tolist()
    )
    selected_sector = st.selectbox(
        "Choose sector",
        ["All sectors"] + sorted(df["Sector"].unique().tolist())
    )
    st.divider()
    st.success("Demo account active")
    st.caption("Groww-style Analytics • Version 1.0")
    st.caption("Sample data only — not live market data.")

# ---------------------- FILTER DATA ------------------------
filtered_df = df[df["Symbol"].isin(selected_symbols)].copy()
if selected_sector != "All sectors":
    filtered_df = filtered_df[filtered_df["Sector"] == selected_sector].copy()

invested = float(filtered_df["Investment"].sum())
market_value = float(filtered_df["Current_Value"].sum())
profit_loss = market_value - invested
returns = (profit_loss / invested * 100) if invested else 0.0
stock_count = len(filtered_df)

def money(value):
    return f"₹{value:,.2f}"

def show_kpi(container, label, value, note, positive=True):
    note_class = "kpi-note" if positive else "kpi-note negative"
    container.markdown(
        f'<div class="kpi-card">'
        f'<div class="kpi-label">{label}</div>'
        f'<div class="kpi-value">{value}</div>'
        f'<div class="{note_class}">{note}</div>'
        f'</div>',
        unsafe_allow_html=True
    )

def show_holdings_table(frame):
    if frame.empty:
        st.info("No stocks match the selected filters. Change the filters in the sidebar.")
        return
    view = frame[[
        "Company", "Symbol", "Sector", "Quantity", "Buy_Price",
        "Current_Price", "Investment", "Current_Value", "Profit_Loss", "Returns_%"
    ]].copy()
    view = view.rename(columns={
        "Buy_Price": "Buy Price (₹)",
        "Current_Price": "Current Price (₹)",
        "Investment": "Investment (₹)",
        "Current_Value": "Current Value (₹)",
        "Profit_Loss": "Profit / Loss (₹)",
        "Returns_%": "Returns (%)"
    })
    st.dataframe(view, use_container_width=True, hide_index=True)

def make_bar_chart(frame):
    # Long-form data is reliable across Plotly Express versions.
    long_df = frame.melt(
        id_vars=["Symbol"],
        value_vars=["Investment", "Current_Value"],
        var_name="Value Type",
        value_name="Amount"
    )
    long_df["Value Type"] = long_df["Value Type"].replace({
        "Current_Value": "Current Value"
    })
    fig = px.bar(
        long_df, x="Symbol", y="Amount", color="Value Type",
        barmode="group", text_auto=".2s",
        color_discrete_map={"Investment": "#b8c5d2", "Current Value": "#00b386"},
        template="plotly_white", title="Investment vs Current Value"
    )
    fig.update_layout(height=370, margin=dict(l=15, r=15, t=55, b=15),
                      legend_title_text="", yaxis_title="Amount (₹)")
    return fig

# ---------------------- COMMON HEADER ----------------------
header_left, header_right = st.columns([3, 1])
with header_left:
    st.markdown('<div class="page-title">Investment Dashboard 👋</div>',
                unsafe_allow_html=True)
    st.markdown(
        '<div class="sub-title">A clear view of your holdings, returns and portfolio activity.</div>',
        unsafe_allow_html=True
    )
with header_right:
    st.markdown(
        f'<div style="text-align:right;padding-top:14px;color:#89939e">'
        f'📅 {datetime.now().strftime("%d %b %Y")}</div>',
        unsafe_allow_html=True
    )
st.write("")

# =========================================================
# DASHBOARD
# =========================================================
if page == "🏠 Dashboard":
    st.markdown('<div class="section-heading">Portfolio overview</div>',
                unsafe_allow_html=True)

    k1, k2, k3, k4 = st.columns(4)
    show_kpi(k1, "Total investment", money(invested), "Amount invested")
    show_kpi(k2, "Current value", money(market_value), "Illustrative portfolio value")
    show_kpi(k3, "Total profit / loss", money(profit_loss),
             f"{returns:+.2f}% overall return", profit_loss >= 0)
    show_kpi(k4, "Stocks held", str(stock_count), "Selected companies")

    st.write("")
    st.markdown('<div class="section-heading">Portfolio performance</div>',
                unsafe_allow_html=True)

    if not filtered_df.empty:
        left, right = st.columns(2)
        with left:
            st.plotly_chart(make_bar_chart(filtered_df), use_container_width=True)
        with right:
            allocation = px.pie(
                filtered_df, names="Symbol", values="Current_Value",
                hole=0.58, template="plotly_white",
                color_discrete_sequence=px.colors.qualitative.Safe,
                title="Portfolio allocation"
            )
            allocation.update_traces(textinfo="label+percent", textposition="inside")
            allocation.update_layout(height=370, margin=dict(l=15, r=15, t=55, b=15))
            st.plotly_chart(allocation, use_container_width=True)

        st.markdown('<div class="section-heading">Stock-wise profit and loss</div>',
                    unsafe_allow_html=True)
        pl_fig = px.bar(
            filtered_df, x="Symbol", y="Profit_Loss", color="Profit_Loss",
            color_continuous_scale=["#e35b5b", "#f5f5f5", "#00b386"],
            text_auto=".2s", template="plotly_white",
            title="Profit / Loss by stock"
        )
        pl_fig.update_layout(height=330, coloraxis_showscale=False,
                             margin=dict(l=15, r=15, t=55, b=15),
                             yaxis_title="Profit / Loss (₹)")
        st.plotly_chart(pl_fig, use_container_width=True)

        st.markdown('<div class="section-heading">My holdings</div>',
                    unsafe_allow_html=True)
        show_holdings_table(filtered_df)
    else:
        st.info("Select at least one stock using the sidebar filters.")

# =========================================================
# PORTFOLIO
# =========================================================
elif page == "💼 My Portfolio":
    st.markdown('<div class="section-heading">My portfolio</div>',
                unsafe_allow_html=True)
    a, b, c = st.columns(3)
    a.metric("Invested amount", money(invested))
    b.metric("Current value", money(market_value))
    c.metric("Profit / Loss", money(profit_loss), f"{returns:+.2f}%")
    st.write("")
    show_holdings_table(filtered_df)

    if not filtered_df.empty:
        st.markdown("### Top and bottom performers")
        best = filtered_df.loc[filtered_df["Returns_%"].idxmax()]
        worst = filtered_df.loc[filtered_df["Returns_%"].idxmin()]
        x, y = st.columns(2)
        x.metric("Best performer", best["Symbol"], f'{best["Returns_%"]:+.2f}%')
        y.metric("Lowest performer", worst["Symbol"], f'{worst["Returns_%"]:+.2f}%')

# =========================================================
# MARKET WATCH
# =========================================================
elif page == "👀 Market Watch":
    st.markdown('<div class="section-heading">Market watchlist</div>',
                unsafe_allow_html=True)
    st.caption("Illustrative prices based on this demo dataset. These are not live NSE/BSE quotes.")
    if filtered_df.empty:
        st.info("No stocks match the selected filters.")
    else:
        for _, row in filtered_df.iterrows():
            change = float(row["Returns_%"])
            c1, c2, c3, c4 = st.columns([3, 1.5, 1.5, 1.5])
            c1.markdown(f"**{row['Company']}**")
            c1.caption(f"{row['Symbol']} • {row['Sector']}")
            c2.markdown("**Last price**")
            c2.write(money(row["Current_Price"]))
            c3.markdown("**Change vs buy**")
            c3.write(f"{change:+.2f}%")
            c4.markdown("**Quantity held**")
            c4.write(int(row["Quantity"]))
            st.divider()

# =========================================================
# ANALYTICS
# =========================================================
elif page == "📊 Analytics":
    st.markdown('<div class="section-heading">Investment analytics</div>',
                unsafe_allow_html=True)
    if filtered_df.empty:
        st.info("Select stocks to view analytics.")
    else:
        a, b, c = st.columns(3)
        a.metric("Average stock return", f'{filtered_df["Returns_%"].mean():.2f}%')
        best = filtered_df.loc[filtered_df["Returns_%"].idxmax()]
        worst = filtered_df.loc[filtered_df["Returns_%"].idxmin()]
        b.metric("Best stock", best["Symbol"], f'{best["Returns_%"]:+.2f}%')
        c.metric("Lowest stock", worst["Symbol"], f'{worst["Returns_%"]:+.2f}%')

        st.markdown("### Returns comparison")
        returns_fig = px.bar(
            filtered_df.sort_values("Returns_%", ascending=False),
            x="Symbol", y="Returns_%", color="Returns_%",
            color_continuous_scale=["#e35b5b", "#f5f5f5", "#00b386"],
            text_auto=".2f", template="plotly_white",
            title="Return percentage by stock"
        )
        returns_fig.update_layout(height=350, coloraxis_showscale=False,
                                  yaxis_title="Return (%)")
        st.plotly_chart(returns_fig, use_container_width=True)

        st.markdown("### Descriptive statistics")
        stats = filtered_df[["Buy_Price", "Current_Price", "Returns_%"]].describe()
        st.dataframe(stats, use_container_width=True)

        std_returns = float(filtered_df["Returns_%"].std()) if len(filtered_df) > 1 else 0.0
        st.metric("Standard deviation of stock returns", f"{std_returns:.2f}%")
        st.caption("This is a simple descriptive measure across the selected holdings, not a full portfolio risk model.")

# =========================================================
# REPORTS
# =========================================================
elif page == "📑 Reports":
    st.markdown('<div class="section-heading">Portfolio reports</div>',
                unsafe_allow_html=True)
    a, b, c = st.columns(3)
    a.metric("Total investment", money(invested))
    b.metric("Current value", money(market_value))
    c.metric("Net profit / loss", money(profit_loss), f"{returns:+.2f}%")
    st.markdown("### Detailed report")
    show_holdings_table(filtered_df)

    csv_bytes = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇ Download portfolio CSV",
        data=csv_bytes,
        file_name="groww_portfolio_report.csv",
        mime="text/csv",
        disabled=filtered_df.empty
    )

# =========================================================
# SETTINGS
# =========================================================
elif page == "⚙️ Settings":
    st.markdown('<div class="section-heading">Dashboard settings</div>',
                unsafe_allow_html=True)
    st.success("The demo dashboard is running.")
    st.write("**Application:** Groww-style Investment Analytics")
    st.write("**Version:** 1.0")
    st.write("**Framework:** Streamlit")
    st.write("**Data processing:** Pandas")
    st.write("**Visualizations:** Plotly")
    st.warning("This is an independent educational demo. It is not affiliated with Groww and does not access your Groww account.")

# ------------------------- FOOTER -------------------------
st.divider()
st.markdown("""
<div style="text-align:center;padding:18px;color:#89939e;font-size:12px">
    <div style="font-size:25px;font-weight:800;color:#00b386">groww.</div>
    Investment Analytics Demo • Built with Streamlit, Pandas and Plotly<br>
    © 2026 • Sample data only • Not affiliated with Groww • Not investment advice
</div>
""", unsafe_allow_html=True)
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# =========================================================
# GROWW-STYLE INVESTMENT ANALYTICS DASHBOARD
# Single-file Streamlit application
# Demo data only - not connected to Groww or live exchanges
# =========================================================

st.set_page_config(
    page_title="Groww | Investment Analytics",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------- CSS ---------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] { font-family: Inter, sans-serif; }
.stApp { background: #f6f8fb; color: #20252d; }
[data-testid="stSidebar"] { background: #ffffff; border-right: 1px solid #e8edf2; }
[data-testid="stSidebar"] * { color: #20252d; }
.block-container { padding-top: 1.6rem; padding-bottom: 2rem; }
.brand { color: #00b386; font-size: 32px; font-weight: 800; letter-spacing: -1.5px; }
.page-title { color: #17212b; font-size: 30px; font-weight: 800; margin-bottom: 2px; }
.sub-title { color: #7d8793; font-size: 13px; }
.kpi-card {
    background: #fff; border: 1px solid #e9eef2; border-radius: 15px;
    padding: 19px 20px; min-height: 132px;
    box-shadow: 0 4px 16px rgba(20,40,60,.035);
}
.kpi-label { color: #7d8793; font-size: 13px; font-weight: 600; }
.kpi-value { color: #20252d; font-size: 25px; font-weight: 800; margin: 9px 0 5px; }
.kpi-note { color: #00a878; font-size: 12px; font-weight: 700; }
.kpi-note.negative { color: #df5353; }
.section-heading { font-size: 20px; font-weight: 750; color: #20252d; margin: 8px 0 12px; }
div[data-testid="stMetric"] {
    background: white; border: 1px solid #e9eef2; border-radius: 12px;
    padding: 13px 15px;
}
.stButton > button, .stDownloadButton > button {
    background: #00b386; color: white; border: 0; border-radius: 8px; font-weight: 650;
}
.stButton > button:hover, .stDownloadButton > button:hover {
    background: #009c75; color: white; border: 0;
}
div[data-testid="stDataFrame"] { background: white; }
.small-muted { color: #89939e; font-size: 12px; }
</style>
""", unsafe_allow_html=True)

# ---------------------- SAMPLE DATA ----------------------
# Values are illustrative and should not be treated as live prices.
data = {
    "Company": [
        "Reliance Industries", "Tata Consultancy Services", "HDFC Bank",
        "Infosys", "ICICI Bank", "Wipro", "ITC", "Adani Enterprises"
    ],
    "Symbol": [
        "RELIANCE", "TCS", "HDFCBANK", "INFY",
        "ICICIBANK", "WIPRO", "ITC", "ADANIENT"
    ],
    "Sector": [
        "Energy", "IT", "Banking", "IT",
        "Banking", "IT", "FMCG", "Infrastructure"
    ],
    "Quantity": [10, 15, 20, 12, 18, 25, 30, 8],
    "Buy_Price": [1200, 3500, 1450, 1400, 950, 450, 420, 2200],
    "Current_Price": [1350, 3750, 1520, 1550, 1050, 420, 460, 2100]
}
df = pd.DataFrame(data)

df["Investment"] = df["Quantity"] * df["Buy_Price"]
df["Current_Value"] = df["Quantity"] * df["Current_Price"]
df["Profit_Loss"] = df["Current_Value"] - df["Investment"]
df["Returns_%"] = (
    df["Profit_Loss"] / df["Investment"].replace(0, pd.NA) * 100
).fillna(0).round(2)

# ---------------------- SIDEBAR ---------------------------
with st.sidebar:
    st.markdown(
        '<div style="text-align:center;padding:12px 0 18px">'
        '<div class="brand">groww.</div>'
        '<div class="small-muted">INVESTMENT ANALYTICS</div></div>',
        unsafe_allow_html=True
    )
    st.divider()
    page = st.radio(
        "MAIN MENU",
        ["🏠 Dashboard", "💼 My Portfolio", "👀 Market Watch",
         "📊 Analytics", "📑 Reports", "⚙️ Settings"],
        label_visibility="visible"
    )
    st.divider()
    st.markdown("### Portfolio filters")
    selected_symbols = st.multiselect(
        "Choose stocks",
        options=df["Symbol"].tolist(),
        default=df["Symbol"].tolist()
    )
    selected_sector = st.selectbox(
        "Choose sector",
        ["All sectors"] + sorted(df["Sector"].unique().tolist())
    )
    st.divider()
    st.success("Demo account active")
    st.caption("Groww-style Analytics • Version 1.0")
    st.caption("Sample data only — not live market data.")

# ---------------------- FILTER DATA ------------------------
filtered_df = df[df["Symbol"].isin(selected_symbols)].copy()
if selected_sector != "All sectors":
    filtered_df = filtered_df[filtered_df["Sector"] == selected_sector].copy()

invested = float(filtered_df["Investment"].sum())
market_value = float(filtered_df["Current_Value"].sum())
profit_loss = market_value - invested
returns = (profit_loss / invested * 100) if invested else 0.0
stock_count = len(filtered_df)

def money(value):
    return f"₹{value:,.2f}"

def show_kpi(container, label, value, note, positive=True):
    note_class = "kpi-note" if positive else "kpi-note negative"
    container.markdown(
        f'<div class="kpi-card">'
        f'<div class="kpi-label">{label}</div>'
        f'<div class="kpi-value">{value}</div>'
        f'<div class="{note_class}">{note}</div>'
        f'</div>',
        unsafe_allow_html=True
    )

def show_holdings_table(frame):
    if frame.empty:
        st.info("No stocks match the selected filters. Change the filters in the sidebar.")
        return
    view = frame[[
        "Company", "Symbol", "Sector", "Quantity", "Buy_Price",
        "Current_Price", "Investment", "Current_Value", "Profit_Loss", "Returns_%"
    ]].copy()
    view = view.rename(columns={
        "Buy_Price": "Buy Price (₹)",
        "Current_Price": "Current Price (₹)",
        "Investment": "Investment (₹)",
        "Current_Value": "Current Value (₹)",
        "Profit_Loss": "Profit / Loss (₹)",
        "Returns_%": "Returns (%)"
    })
    st.dataframe(view, use_container_width=True, hide_index=True)

def make_bar_chart(frame):
    # Long-form data is reliable across Plotly Express versions.
    long_df = frame.melt(
        id_vars=["Symbol"],
        value_vars=["Investment", "Current_Value"],
        var_name="Value Type",
        value_name="Amount"
    )
    long_df["Value Type"] = long_df["Value Type"].replace({
        "Current_Value": "Current Value"
    })
    fig = px.bar(
        long_df, x="Symbol", y="Amount", color="Value Type",
        barmode="group", text_auto=".2s",
        color_discrete_map={"Investment": "#b8c5d2", "Current Value": "#00b386"},
        template="plotly_white", title="Investment vs Current Value"
    )
    fig.update_layout(height=370, margin=dict(l=15, r=15, t=55, b=15),
                      legend_title_text="", yaxis_title="Amount (₹)")
    return fig

# ---------------------- COMMON HEADER ----------------------
header_left, header_right = st.columns([3, 1])
with header_left:
    st.markdown('<div class="page-title">Investment Dashboard 👋</div>',
                unsafe_allow_html=True)
    st.markdown(
        '<div class="sub-title">A clear view of your holdings, returns and portfolio activity.</div>',
        unsafe_allow_html=True
    )
with header_right:
    st.markdown(
        f'<div style="text-align:right;padding-top:14px;color:#89939e">'
        f'📅 {datetime.now().strftime("%d %b %Y")}</div>',
        unsafe_allow_html=True
    )
st.write("")

# =========================================================
# DASHBOARD
# =========================================================
if page == "🏠 Dashboard":
    st.markdown('<div class="section-heading">Portfolio overview</div>',
                unsafe_allow_html=True)

    k1, k2, k3, k4 = st.columns(4)
    show_kpi(k1, "Total investment", money(invested), "Amount invested")
    show_kpi(k2, "Current value", money(market_value), "Illustrative portfolio value")
    show_kpi(k3, "Total profit / loss", money(profit_loss),
             f"{returns:+.2f}% overall return", profit_loss >= 0)
    show_kpi(k4, "Stocks held", str(stock_count), "Selected companies")

    st.write("")
    st.markdown('<div class="section-heading">Portfolio performance</div>',
                unsafe_allow_html=True)

    if not filtered_df.empty:
        left, right = st.columns(2)
        with left:
            st.plotly_chart(make_bar_chart(filtered_df), use_container_width=True)
        with right:
            allocation = px.pie(
                filtered_df, names="Symbol", values="Current_Value",
                hole=0.58, template="plotly_white",
                color_discrete_sequence=px.colors.qualitative.Safe,
                title="Portfolio allocation"
            )
            allocation.update_traces(textinfo="label+percent", textposition="inside")
            allocation.update_layout(height=370, margin=dict(l=15, r=15, t=55, b=15))
            st.plotly_chart(allocation, use_container_width=True)

        st.markdown('<div class="section-heading">Stock-wise profit and loss</div>',
                    unsafe_allow_html=True)
        pl_fig = px.bar(
            filtered_df, x="Symbol", y="Profit_Loss", color="Profit_Loss",
            color_continuous_scale=["#e35b5b", "#f5f5f5", "#00b386"],
            text_auto=".2s", template="plotly_white",
            title="Profit / Loss by stock"
        )
        pl_fig.update_layout(height=330, coloraxis_showscale=False,
                             margin=dict(l=15, r=15, t=55, b=15),
                             yaxis_title="Profit / Loss (₹)")
        st.plotly_chart(pl_fig, use_container_width=True)

        st.markdown('<div class="section-heading">My holdings</div>',
                    unsafe_allow_html=True)
        show_holdings_table(filtered_df)
    else:
        st.info("Select at least one stock using the sidebar filters.")

# =========================================================
# PORTFOLIO
# =========================================================
elif page == "💼 My Portfolio":
    st.markdown('<div class="section-heading">My portfolio</div>',
                unsafe_allow_html=True)
    a, b, c = st.columns(3)
    a.metric("Invested amount", money(invested))
    b.metric("Current value", money(market_value))
    c.metric("Profit / Loss", money(profit_loss), f"{returns:+.2f}%")
    st.write("")
    show_holdings_table(filtered_df)

    if not filtered_df.empty:
        st.markdown("### Top and bottom performers")
        best = filtered_df.loc[filtered_df["Returns_%"].idxmax()]
        worst = filtered_df.loc[filtered_df["Returns_%"].idxmin()]
        x, y = st.columns(2)
        x.metric("Best performer", best["Symbol"], f'{best["Returns_%"]:+.2f}%')
        y.metric("Lowest performer", worst["Symbol"], f'{worst["Returns_%"]:+.2f}%')

# =========================================================
# MARKET WATCH
# =========================================================
elif page == "👀 Market Watch":
    st.markdown('<div class="section-heading">Market watchlist</div>',
                unsafe_allow_html=True)
    st.caption("Illustrative prices based on this demo dataset. These are not live NSE/BSE quotes.")
    if filtered_df.empty:
        st.info("No stocks match the selected filters.")
    else:
        for _, row in filtered_df.iterrows():
            change = float(row["Returns_%"])
            c1, c2, c3, c4 = st.columns([3, 1.5, 1.5, 1.5])
            c1.markdown(f"**{row['Company']}**")
            c1.caption(f"{row['Symbol']} • {row['Sector']}")
            c2.markdown("**Last price**")
            c2.write(money(row["Current_Price"]))
            c3.markdown("**Change vs buy**")
            c3.write(f"{change:+.2f}%")
            c4.markdown("**Quantity held**")
            c4.write(int(row["Quantity"]))
            st.divider()

# =========================================================
# ANALYTICS
# =========================================================
elif page == "📊 Analytics":
    st.markdown('<div class="section-heading">Investment analytics</div>',
                unsafe_allow_html=True)
    if filtered_df.empty:
        st.info("Select stocks to view analytics.")
    else:
        a, b, c = st.columns(3)
        a.metric("Average stock return", f'{filtered_df["Returns_%"].mean():.2f}%')
        best = filtered_df.loc[filtered_df["Returns_%"].idxmax()]
        worst = filtered_df.loc[filtered_df["Returns_%"].idxmin()]
        b.metric("Best stock", best["Symbol"], f'{best["Returns_%"]:+.2f}%')
        c.metric("Lowest stock", worst["Symbol"], f'{worst["Returns_%"]:+.2f}%')

        st.markdown("### Returns comparison")
        returns_fig = px.bar(
            filtered_df.sort_values("Returns_%", ascending=False),
            x="Symbol", y="Returns_%", color="Returns_%",
            color_continuous_scale=["#e35b5b", "#f5f5f5", "#00b386"],
            text_auto=".2f", template="plotly_white",
            title="Return percentage by stock"
        )
        returns_fig.update_layout(height=350, coloraxis_showscale=False,
                                  yaxis_title="Return (%)")
        st.plotly_chart(returns_fig, use_container_width=True)

        st.markdown("### Descriptive statistics")
        stats = filtered_df[["Buy_Price", "Current_Price", "Returns_%"]].describe()
        st.dataframe(stats, use_container_width=True)

        std_returns = float(filtered_df["Returns_%"].std()) if len(filtered_df) > 1 else 0.0
        st.metric("Standard deviation of stock returns", f"{std_returns:.2f}%")
        st.caption("This is a simple descriptive measure across the selected holdings, not a full portfolio risk model.")

# =========================================================
# REPORTS
# =========================================================
elif page == "📑 Reports":
    st.markdown('<div class="section-heading">Portfolio reports</div>',
                unsafe_allow_html=True)
    a, b, c = st.columns(3)
    a.metric("Total investment", money(invested))
    b.metric("Current value", money(market_value))
    c.metric("Net profit / loss", money(profit_loss), f"{returns:+.2f}%")
    st.markdown("### Detailed report")
    show_holdings_table(filtered_df)

    csv_bytes = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "⬇ Download portfolio CSV",
        data=csv_bytes,
        file_name="groww_portfolio_report.csv",
        mime="text/csv",
        disabled=filtered_df.empty
    )

# =========================================================
# SETTINGS
# =========================================================
elif page == "⚙️ Settings":
    st.markdown('<div class="section-heading">Dashboard settings</div>',
                unsafe_allow_html=True)
    st.success("The demo dashboard is running.")
    st.write("**Application:** Groww-style Investment Analytics")
    st.write("**Version:** 1.0")
    st.write("**Framework:** Streamlit")
    st.write("**Data processing:** Pandas")
    st.write("**Visualizations:** Plotly")
    st.warning("This is an independent educational demo. It is not affiliated with Groww and does not access your Groww account.")

# ------------------------- FOOTER -------------------------
st.divider()
st.markdown("""
<div style="text-align:center;padding:18px;color:#89939e;font-size:12px">
    <div style="font-size:25px;font-weight:800;color:#00b386">groww.</div>
    Investment Analytics Demo • Built with Streamlit, Pandas and Plotly<br>
    © 2026 • Sample data only • Not affiliated with Groww • Not investment advice
</div>
""", unsafe_allow_html=True)
