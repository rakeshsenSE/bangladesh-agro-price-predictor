import datetime
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="DAM Product Price Predictor", page_icon="🛒", layout="wide")
st.title("🛒 DAM বাজারদর অনুযায়ী পণ্যের দাম অনুমান ও ট্রেন্ড")
st.write("পণ্যের নাম, বাজার এবং তারিখ নির্বাচন করলে Linear Regression মডেল আনুমানিক দাম (BDT) এবং দামের ট্রেন্ড দেখাবে।")

@st.cache_data
def load_data():
    data = pd.read_csv("dam_prices.csv")
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    data = data.dropna(subset=["date", "product_name", "price_bdt"]).sort_values("date")
    return data

@st.cache_resource
def load_model():
    return joblib.load("price_model.joblib")

try:
    df = load_data()
    model = load_model()
except Exception as e:
    st.error(f"ডেটা বা মডেল লোড করা যায়নি। আগে `dam_prices.csv` এবং `price_model.joblib` তৈরি আছে কি না দেখুন। বিবরণ: {e}")
    st.stop()

products = sorted(df["product_name"].dropna().unique().tolist())
markets = sorted(df["market"].dropna().unique().tolist()) if "market" in df.columns else ["সাধারণ বাজার"]

col1, col2, col3 = st.columns(3)
with col1:
    selected_product = st.selectbox("পণ্যের নাম (Product Name)", products)
with col2:
    selected_market = st.selectbox("বাজার / অঞ্চল", markets)
with col3:
    selected_date = st.date_input("তারিখ", value=datetime.date.today())

if st.button("দাম অনুমান করুন ও ট্রেন্ড দেখুন", type="primary"):
    input_df = pd.DataFrame([{
        "product_name": selected_product,
        "market": selected_market,
        "month": selected_date.month,
        "day_of_year": selected_date.timetuple().tm_yday,
    }])

    predicted_price = max(0.0, float(model.predict(input_df)[0]))

    # ফিল্টার করা ডেটা (নির্বাচিত পণ্য ও বাজার)
    filtered_df = df[df["product_name"] == selected_product]
    if "market" in df.columns:
        market_df = filtered_df[filtered_df["market"] == selected_market]
        if not market_df.empty:
            filtered_df = market_df

    avg_price = filtered_df["price_bdt"].mean() if not filtered_df.empty else predicted_price
    diff_from_avg = predicted_price - avg_price

    m1, m2, m3 = st.columns(3)
    m1.metric(
        label=f"আনুমানিক দাম ({selected_date})",
        value=f"৳ {predicted_price:.2f}",
        delta=f"৳ {diff_from_avg:+.2f} (গড় দামের তুলনায়)"
    )
    m2.metric(
        label="ঐতিহাসিক গড় দাম",
        value=f"৳ {avg_price:.2f}"
    )
    m3.metric(
        label="সর্বোচ্চ / সর্বনিম্ন দাম",
        value=f"৳ {filtered_df['price_bdt'].max():.2f} / ৳ {filtered_df['price_bdt'].min():.2f}"
    )

    st.subheader(f"📈 {selected_product} ({selected_market}) — দাম বৃদ্ধির/কমার ট্রেন্ড")
    if not filtered_df.empty:
        chart_df = filtered_df.set_index("date")[["price_bdt"]].rename(columns={"price_bdt": "দাম (BDT)"})
        st.line_chart(chart_df, height=320)

    st.subheader("📋 সাম্প্রতিক রেকর্ড")
    display_df = filtered_df.sort_values("date", ascending=False).head(10).copy()
    display_df["date"] = display_df["date"].dt.strftime("%Y-%m-%d")
    st.dataframe(display_df, use_container_width=True)