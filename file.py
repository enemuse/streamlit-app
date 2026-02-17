import streamlit as st

st.title("Streamlit App")
nom = st.text_input('quel est votre nom ?')

if nom:
    st.success(f"bonjour {nom} ! wlcm to streamlit")

age = st.slider("quel est votre age?", 0, 100, 25)
st.write("vous avez", age, "ans")