import streamlit as st
import pickle
import numpy as np

# Load the trained K-Means model
model = pickle.load(open('/Users/rehmankhan/Desktop/ kmean/myenv/kmeanmodel.pkl', 'rb'))

# App Title and Description
st.set_page_config(page_title="Customer Segmentation App", page_icon="🧍‍♂️")
st.title(" Customer Segmentation App")
st.markdown("Use this app to identify which customer segment a person belongs to based on **Annual Income** and **Spending Score**.")

st.markdown("---")

# Input Section
st.subheader(" Enter Customer Details")
age = st.slider("Age", 18, 70, 30)
income = st.slider("Annual Income (k$)", 10, 150, 50)
spending = st.slider("Spending Score (1–100)", 1, 100, 50)

st.markdown("---")

# Prediction Button
if st.button("🔍 Predict Segment"):
    input_data = np.array([[income, spending]])
    cluster = model.predict(input_data)[0]
    
    # Segment meanings
    segments = {
        0: " **High Income, High Spenders** – Premium customers who spend a lot.",
        1: " **Low Income, Low Spenders** – Budget-conscious customers.",
        2: " **Average Income, Moderate Spenders** – Stable mid-level customers.",
        3: " **Young High Spenders** – Young customers with high spending habits.",
        4: " **Elderly Low Spenders** – Older customers with limited spending."
    }

    st.success(f"The customer belongs to **Segment {cluster}** ")
    st.info(f"**Segment Meaning:** {segments.get(cluster, 'Unknown')}")

    st.markdown("---")
    st.caption("Tip: Businesses can use this segmentation to target marketing campaigns effectively!")

else:
    st.warning(" Adjust the sliders and click *Predict Segment* to see the result.")
st.markdown("---")  

st.write("""¸ˀ
**Customer segmentation** helps businesses understand different customer groups and tailor marketing strategies accordingly.  
By identifying spending patterns, companies can offer personalized products and improve customer satisfaction.
""")