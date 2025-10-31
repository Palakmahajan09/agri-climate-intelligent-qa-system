import streamlit as st
import pandas as pd

from analysis_module import (
    load_datasets,
    analyze_crop_production,
    compare_rainfall,
    handle_user_question,
    DATA_SOURCES
)
# Streamlit Page Settings
st.set_page_config(
    page_title="Crop & Rainfall Analysis",
    page_icon="🌾",
    layout="wide"
)

st.title("🌾 Crop and Rainfall Analysis Dashboard")
st.write(
    "This simple dashboard lets you explore Gujarat and Madhya Pradesh crop data, "
    "rainfall trends and ask basic questions based on the datasets."
)
# Loading all datasets
try:
    crop_df, guj_df, rain_df = load_datasets()
    st.success("Datasets loaded successfully.")
except Exception as e:
    st.error(f"Error loading datasets: {e}")
    st.stop()
# Tabs for sections
tab1, tab2, tab3, tab4 = st.tabs([
    "Gujarat Crop Analysis",
    "Rainfall Comparison",
    "Ask a Question",
    "Data Sources"
])
# TAB 1 - Gujarat Crops
with tab1:
    st.subheader("Top Crops in Gujarat (based on production)")

    n = st.slider("Number of crops to show:", 3, 10, 5)

    try:
        top_crops = analyze_crop_production(guj_df, n)
        st.dataframe(top_crops, use_container_width=True)
    except Exception as e:
        st.error(f"Could not analyze Gujarat crop data: {e}")

# TAB 2 - Rainfall Compare
with tab2:
    st.subheader("Compare Rainfall Between Two States")

    col1, col2 = st.columns(2)
    with col1:
        s1 = st.text_input("First state:", "Madhya Pradesh")
    with col2:
        s2 = st.text_input("Second state:", "Gujarat")

    yrs = st.slider("Number of years to compare:", 3, 10, 5)

    if st.button("Compare"):
        try:
            out = compare_rainfall(rain_df, s1, s2, yrs)
            st.dataframe(out, use_container_width=True)
        except Exception as e:
            st.error(f"Error during rainfall comparison: {e}")

# TAB 3 - Question/Answer
with tab3:
    st.subheader("Ask a Question")

    st.write("Examples:")
    st.write("- top crops in Gujarat")
    st.write("- compare rainfall")
    st.write("- show data sources")

    q = st.text_input("Type your question:")

    if st.button("Get Answer"):
        try:
            reply = handle_user_question(q, crop_df, guj_df, rain_df)
            st.text_area("Answer:", reply, height=260)
        except Exception as e:
            st.error(f"Error: {e}")
# TAB 4 - Data Sources
with tab4:
    st.subheader("Official Data Sources (data.gov.in)")
    st.write("Below are the original dataset links used in this project.")

    for name, link in DATA_SOURCES.items():
        st.markdown(f"- **{name}** → [Open Link]({link})")

# Footer
st.markdown("---")
st.markdown(
    "<div style='text-align:center;'>"
    "Developed by <b>Palak Mahajan</b> 🌱 | Built for 'Build For Bharat Fellowship – 2026 Cohort'"
    "</div>",
    unsafe_allow_html=True
)
