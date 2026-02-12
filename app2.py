import streamlit as st
import pandas as pd

# ===========================
# CONFIGURATION DE PAGE
# ===========================
st.set_page_config(page_title="Taxi Explorer", layout="centered")

# ===========================
# CHARGER LE CSS EXTERNE
# ===========================
def load_css():
    with open("style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()



# ===========================
# TITRE
# ===========================
st.title("Taxi Explorer 🚖")

# ===========================
# CHARGER LES DONNÉES
# ===========================
@st.cache_data
def load_data():
    return pd.read_csv("data/taxis.csv")

df = load_data()

# ===========================
# SIDEBAR NAVIGATION
# ===========================
page = st.sidebar.radio(
    "Navigation :",
    ["🏠 Destination", "📊 Analyse globale"]
)

# ===========================
# MAPPING IMAGES
# ===========================
image_map = {
    "Manhattan": "images/Manhattan.png",
    "Queens": "images/Queens.png",
    "Bronx": "images/Bronx.png",
    "Staten Island": "images/Staten_Island.png",
}

default_img = "images/default.png"

# =====================================================
# PAGE 1 : DESTINATION
# =====================================================
if page == "🏠 Destination":

    st.header("Choisir une destination")

    boroughs = (
        df["dropoff_borough"]
        .dropna()
        .unique()
    )

    choice = st.selectbox("Arrondissement :", boroughs)

    df_choice = df[df["dropoff_borough"] == choice]

    # ---- METRICS ----
    col1, col2 = st.columns(2)

    col1.metric("Nombre de courses", len(df_choice))
    col2.metric("Total moyen ($)", round(df_choice["total"].mean(), 2))

    # ---- IMAGE ----
    img_path = image_map.get(choice, default_img)
    st.image(img_path, use_container_width=True)

# =====================================================
# PAGE 2 : ANALYSE GLOBALE
# =====================================================
else:

    st.header("Analyse globale")

    col1, col2 = st.columns(2)

    col1.metric("Nombre total de courses", len(df))
    col2.metric("Distance moyenne (miles)", round(df["distance"].mean(), 2))

    st.subheader("Top destinations")

    top_borough = (
        df["dropoff_borough"]
        .dropna()
        .value_counts()
    )

    st.bar_chart(top_borough)
