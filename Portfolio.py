import streamlit as st

st.set_page_config(page_title="CV - Assane SAMBE", page_icon="📄")

st.title("Mon application Portfolio")
st.header("👤 INFORMATION PERSONELLE")
st.write("""
**Nom :** Assane SAMBE  
**Email :** assanesamb05@gmail.com  
**Téléphone :** +221 77 804 76 50  
**Pays :** Sénégal  
""")

st.header("🎓 Formation")
st.write("""
- Premier année en Geomatique  
""")

st.header("💼 Expériences")
st.write("""
- Création de carte sur arcgis 
- Dessin de plan
- Collecte de donnée de MASALIKOUL DJINANE
""")

st.header("🛠️ Compétences")
st.progress(90)
st.write("Dessin plan")

st.progress(80)
st.write("technique de base de la geographie")

st.progress(50)
st.write("Anglais")

st.header("🌍 Langues")
st.write("""
- Français : Excellent  
- Wolof : Langue maternelle  
- Anglais : Faible 
- Espagnol : Moyen
""")

st.success("Merci d'avoir lu le CV 🚀")