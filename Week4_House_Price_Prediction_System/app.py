import joblib
import pandas as pd
import streamlit as st
from pathlib import Path

MODEL_PATH = Path(__file__).parent/"models"/"house_price_model.pkl"

st.set_page_config(
    page_title="House Price Prediction System",
    page_icon="🏠",
    layout="centered",
)

@st.cache_resource
def load_model():
    return joblib.load(MODEL_PATH)

model = load_model()

st.title("🏠 House Price Prediction System")
st.write("Enter the property details below to estimate its market price.")

with st.form("prediction_form"):
    col1, col2 = st.columns(2)

    with col1:
        area_sqft = st.number_input("Area (sq. ft.)", min_value=450 ,max_value=6000, value=1800, step=50)
        bedrooms = st.selectbox("Bedrooms", [1,2,3,4,5,6], index=2)
        bathrooms = st.selectbox("Bathrooms", [1,2,3,4,5,6], index=1)
        stories = st.selectbox("Stories", [1,2,3,4], index=1)
        parking = st.selectbox("Parking Spaces", [0,1,2,3], index=1)
        distance_to_center_km = st.slider("Distance to City Center (km)", 0.5, 40.0, 5.0, step=0.5)

    with col2:
        year_built = st.number_input("Year Built", min_value=1975, max_value=2026, value=2018, step=1)
        location = st.selectbox(
            "Location",
            ["Downtown", "Suburb", "City Center", "Industrial", "Waterfront", "Hillside"],
        )
        property_type = st.selectbox(
            "Property Type",
            ["Apartment", "Independent House", "Villa", "Townhouse"],
        )
        furnishing_status = st.selectbox(
            "Furnishing Status",
            ["Furnished", "Semi-Furnished", "Unfurnished"],
        )
        air_conditioning = st.selectbox("Air Conditioning", ["Yes", "No"])
        garden = st.selectbox("Garden", ["Yes", "No"])

    submitted = st.form_submit_button("Predict Price", use_container_width=True)

if submitted:
    house_age = 2026 - year_built

    input_df = pd.DataFrame(
        [
            {
                "area_sqft": area_sqft,
                "bedrooms": bedrooms,
                "bathrooms": bathrooms,
                "stories": stories,
                "parking": parking,
                "distance_to_center_km": distance_to_center_km,
                "house_age": house_age,
                "location": location,
                "property_type": property_type,
                "furnishing_status": furnishing_status,
                "air_conditioning": air_conditioning,
                "garden": garden,
            }
        ]
    )

    prediction = model.predict(input_df)[0]
    estimated_price = max(0, prediction)

    st.success(f"### Estimated House Price: **${estimated_price:,.2f}**")
    st.caption(
        f"Summary: {area_sqft:,} sq. ft. {property_type} in {location} | "
        f"{bedrooms} BHK | Built {year_built} ({house_age} yrs old)"
    )