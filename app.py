import streamlit as st
import joblib
import pandas as pd

# load model
model = joblib.load("dynamic_pricing_model.pkl")

# page setup
st.set_page_config(page_title="Dynamic Pricing System", layout="wide")
st.title("Dynamic Pricing Intelligence System")

# sidebar inputs
st.sidebar.header("Input Parameters")
brand = st.sidebar.selectbox("Brand", ["Apple", "Samsung", "Nike", "LG", "Sony"])
category = st.sidebar.selectbox("Category", ["Electronics", "Fashion"])
tier = st.sidebar.selectbox("Brand Tier", ["Premium", "Mid", "Budget"])

base_price = st.sidebar.number_input("Base Price", value=50000)
competitor_price = st.sidebar.number_input("Competitor Price", value=48000)

orders = st.sidebar.slider("Orders Last Hour", 1, 100, 20)
inventory = st.sidebar.slider("Inventory Level", 0, 500, 100)
hour = st.sidebar.slider("Hour of Day", 0, 23, 12)
festival = st.sidebar.selectbox("Festival", [0, 1])

day_type = st.sidebar.selectbox("Day Type", ["Weekday", "Weekend"])
season = st.sidebar.selectbox("Season", ["Summer", "Winter", "Monsoon"])

# feature calculations
conversion_rate = orders / (orders + 50)
demand_supply_ratio = orders / (inventory + 1)
price_gap = competitor_price - base_price
peak_hour = 1 if hour in [18, 19, 20, 21, 22] else 0

demand_pressure_score = min(100, demand_supply_ratio * 50)

# prepare input
input_data = pd.DataFrame([{
    'brand': brand,
    'product_category': category,
    'brand_tier': tier,
    'base_price': base_price,
    'product_rating': 4.5,
    'num_reviews': 1000,
    'product_age_days': 200,
    'views_last_hour': 300,
    'orders_last_hour': orders,
    'cart_additions': 50,
    'conversion_rate': conversion_rate,
    'supply_level': 50,
    'inventory_level': inventory,
    'restock_time_days': 5,
    'competitor_price': competitor_price,
    'competitor_count': 5,
    'discount_percentage': 10,
    'hour_of_day': hour,
    'is_peak_hour': peak_hour,
    'day_type': day_type,
    'season': season,
    'is_festival': festival,
    'demand_supply_ratio': demand_supply_ratio,
    'price_gap': price_gap,
    'inventory_pressure': inventory / 51,
    'peak_hour_indicator': peak_hour,
    'demand_intensity': 200,
    'supply_stress': 0.1,
    'competition_intensity': 3,
    'demand_pressure_score': demand_pressure_score,
    'price_elasticity_proxy': orders / (abs(price_gap) + 1)
}])
prediction = None

# button
if st.button("Predict Price"):
    prediction = model.predict(input_data)[0]

# results
if prediction is not None:

    # price output
    low = prediction * 0.95
    high = prediction * 1.05

    col1, col2 = st.columns(2)
    col1.metric("Recommended Price", f"₹ {round(prediction, 2)}")
    col2.metric("Price Range", f"₹ {round(low)} - ₹ {round(high)}")
    st.markdown("---")

    # key metrics
    st.subheader("Key Metrics")
    demand_score = min(100, orders * 1.5)
    supply_pressure = max(0, 100 - (inventory / 5))
    competitive_gap = ((prediction - competitor_price) / competitor_price) * 100
    revenue_projection = prediction * orders

    confidence = 70
    if demand_supply_ratio > 1:
        confidence += 10
    if abs(competitive_gap) < 10:
        confidence += 10
    if inventory > 50:
        confidence += 10
    confidence = min(100, confidence)

    c1, c2, c3, c4, c5 = st.columns(5)
    c1.metric("Demand Score", int(demand_score))
    c2.metric("Supply Pressure", f"{int(supply_pressure)}%")
    c3.metric("Price Gap", f"{round(competitive_gap, 2)}%")
    c4.metric("Revenue", f"₹ {round(revenue_projection)}")
    c5.metric("Confidence", f"{confidence}%")
    st.markdown("---")

    # market intelligence
    st.subheader("Market Intelligence")
    demand_level = "High" if orders > 60 else "Medium" if orders > 30 else "Low"
    inventory_status = "Low" if inventory < 50 else "Healthy" if inventory < 200 else "High"

    c1, c2, c3 = st.columns(3)
    c1.metric("Demand Level", demand_level)
    c2.metric("Inventory Status", inventory_status)
    c3.metric("Demand Pressure", int(demand_pressure_score))
    st.markdown("---")

    # strategy
    st.subheader("Pricing Strategy")
    if demand_supply_ratio > 1.2:
        strategy = "Surge Pricing"
    elif competitor_price < base_price:
        strategy = "Competitive Pricing"
    elif tier == "Premium":
        strategy = "Premium Pricing"
    else:
        strategy = "Balanced Pricing"

    st.write(strategy)
    st.markdown("---")

    # alerts
    st.subheader("Alerts")
    if demand_supply_ratio > 1.5:
        st.warning("Surge pricing opportunity")

    if inventory < 30:
        st.warning("Low inventory risk")

    if competitor_price < prediction:
        st.warning("Competitor pricing risk")

    st.markdown("---")

    # business insights
    st.subheader("Business Insights")
    st.write(f"Estimated revenue: ₹ {round(revenue_projection)}")
    if demand_supply_ratio > 1.3:
        st.write("Strong demand with limited supply allows higher pricing.")
    elif demand_supply_ratio < 0.7:
        st.write("Demand is weak compared to supply. Pricing pressure expected.")
    else:
        st.write("Demand and supply are balanced.")

    if inventory > 250:
        st.write("High inventory — price reductions may help clear stock faster.")

    if peak_hour == 1:
        st.write("Peak demand period — customers may accept higher prices.")