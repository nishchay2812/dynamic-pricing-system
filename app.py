import streamlit as st
import joblib
import pandas as pd
import matplotlib.pyplot as plt

model = joblib.load("dynamic_pricing_model.pkl")

st.set_page_config(page_title="Dynamic Pricing System", layout="wide")

st.title("Dynamic Pricing Intelligence System")

products = {
    "PlayStation 5": {"brand":"Sony","category":"Electronics","tier":"Premium","price":50000},
    "Galaxy Buds": {"brand":"Samsung","category":"Electronics","tier":"Mid","price":10000},
    "Running Shoes": {"brand":"Nike","category":"Fashion","tier":"Mid","price":7000},
    "LG Refrigerator": {"brand":"LG","category":"Electronics","tier":"Mid","price":30000},
    "iPhone 14": {"brand":"Apple","category":"Electronics","tier":"Premium","price":70000},
    "Sony TV": {"brand":"Sony","category":"Electronics","tier":"Premium","price":60000},
    "Air Max": {"brand":"Nike","category":"Fashion","tier":"Premium","price":12000},
    "LG Washing Machine": {"brand":"LG","category":"Electronics","tier":"Mid","price":25000},
    "LG TV": {"brand":"LG","category":"Electronics","tier":"Mid","price":40000},
    "MacBook Air": {"brand":"Apple","category":"Electronics","tier":"Premium","price":90000},
    "Sports Jacket": {"brand":"Adidas","category":"Fashion","tier":"Mid","price":5000},
    "Samsung TV": {"brand":"Samsung","category":"Electronics","tier":"Mid","price":45000},
    "Sony Headphones": {"brand":"Sony","category":"Electronics","tier":"Mid","price":15000},
    "Galaxy S23": {"brand":"Samsung","category":"Electronics","tier":"Premium","price":75000},
    "AirPods Pro": {"brand":"Apple","category":"Electronics","tier":"Premium","price":20000}
}

st.sidebar.header("Inputs")

product_name = st.sidebar.selectbox("Product", list(products.keys()))
selected = products[product_name]

brand = selected["brand"]
category = selected["category"]
tier = selected["tier"]
base_price = selected["price"]

orders = st.sidebar.slider("Orders", 0, 100, 20)
views = st.sidebar.slider("Views", 50, 500, 200)
cart = st.sidebar.slider("Cart Additions", 0, 100, 30)

inventory = st.sidebar.slider("Inventory", 0, 500, 100)
restock_days = st.sidebar.slider("Restock Days", 1, 10, 5)

competitor_price = st.sidebar.number_input(
    "Competitor Price",
    value=base_price - 2000
)

competitor_count = st.sidebar.slider("Competitors",1,10,5)

hour = st.sidebar.slider("Hour",0,23,12)
festival = st.sidebar.selectbox("Festival",[0,1])

day_type = st.sidebar.selectbox("Day Type",["Weekday","Weekend"])
season = st.sidebar.selectbox("Season",["Summer","Winter","Monsoon"])

st.subheader(f"Product: {product_name}")

conversion_rate = orders / (views + 1)
demand_supply_ratio = orders / (inventory + 1)
price_gap = competitor_price - base_price
peak_hour = 1 if hour in [18,19,20,21,22] else 0

input_data = pd.DataFrame([{
    "brand":brand,
    "product_category":category,
    "brand_tier":tier,
    "base_price":base_price,
    "product_rating":4.5,
    "num_reviews":1000,
    "product_age_days":200,
    "views_last_hour":views,
    "orders_last_hour":orders,
    "cart_additions":cart,
    "conversion_rate":conversion_rate,
    "supply_level":50,
    "inventory_level":inventory,
    "restock_time_days":restock_days,
    "competitor_price":competitor_price,
    "competitor_count":competitor_count,
    "discount_percentage":10,
    "hour_of_day":hour,
    "is_peak_hour":peak_hour,
    "day_type":day_type,
    "season":season,
    "is_festival":festival,
    "demand_supply_ratio":demand_supply_ratio,
    "price_gap":price_gap,
    "inventory_pressure":inventory/51,
    "peak_hour_indicator":peak_hour,
    "demand_intensity":200,
    "supply_stress":0.1,
    "competition_intensity":3,
    "demand_pressure_score":min(100,demand_supply_ratio*50),
    "price_elasticity_proxy":orders/(abs(price_gap)+1)
}])

prediction = None

if st.button("Predict Price"):
    prediction = model.predict(input_data)[0]

if prediction is not None:

    low = prediction * 0.95
    high = prediction * 1.05

    c1,c2 = st.columns(2)

    c1.metric("Recommended Price",f"₹ {round(prediction,2)}")
    c2.metric("Price Range",f"₹ {round(low)} - ₹ {round(high)}")

    st.subheader("Key Metrics")

    demand_score = min(100,orders*1.5)
    supply_pressure = max(0,100-(inventory/5))
    gap_percent=((prediction-competitor_price)/competitor_price)*100
    revenue=prediction*orders

    a,b,c,d = st.columns(4)

    a.metric("Demand Score",int(demand_score))
    b.metric("Supply Pressure",f"{int(supply_pressure)}%")
    c.metric("Price Gap",f"{round(gap_percent,2)}%")
    d.metric("Revenue",f"₹ {round(revenue)}")

    st.subheader("Demand vs Supply")

    fig,ax=plt.subplots()

    labels=["Orders","Inventory"]
    values=[orders,inventory]

    bars=ax.bar(labels,values)

    ax.set_title("Demand vs Supply")

    for bar in bars:
        h=bar.get_height()
        ax.text(
            bar.get_x()+bar.get_width()/2,
            h,
            int(h),
            ha="center"
        )

    plt.tight_layout()
    st.pyplot(fig)

    st.subheader("Price Comparison")

    fig2,ax2=plt.subplots()

    labels=["Base","Competitor","Recommended"]
    values=[base_price,competitor_price,prediction]

    bars=ax2.bar(labels,values)

    for bar in bars:
        h=bar.get_height()
        ax2.text(
            bar.get_x()+bar.get_width()/2,
            h,
            int(h),
            ha="center"
        )

    plt.tight_layout()
    st.pyplot(fig2)

    st.subheader("Pricing Trend")

    hours=["-3h","-2h","-1h","Now","+1h","+2h","+3h"]

    trend=[
        prediction*0.94,
        prediction*0.96,
        prediction*0.98,
        prediction,
        prediction*1.01,
        prediction*1.03,
        prediction*1.05
    ]

    fig3,ax3=plt.subplots()

    ax3.plot(hours,trend)

    for i,p in enumerate(trend):
        ax3.text(i,p,int(p))

    plt.tight_layout()
    st.pyplot(fig3)

    if demand_supply_ratio > 1.2:
        strategy="Surge Pricing"
    elif competitor_price < base_price:
        strategy="Competitive Pricing"
    elif tier=="Premium":
        strategy="Premium Pricing"
    else:
        strategy="Balanced Pricing"

    st.subheader("Strategy")
    st.write(strategy)

    st.subheader("Alerts")

    if demand_supply_ratio > 1.5:
        st.write("High demand, price can be increased")

    if inventory < 30:
        st.write("Low inventory risk")

    if competitor_price < prediction:
        st.write("Competitor price is lower")

    st.subheader("Business Insights")

    st.write("Estimated revenue:",round(revenue))

    if demand_supply_ratio > 1.3:
        st.write("Demand is strong")
    elif demand_supply_ratio < 0.7:
        st.write("Demand is weak")
    else:
        st.write("Demand is stable")
