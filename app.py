import streamlit as st
from fruit_manager import *
import matplotlib.pyplot as plt

st.title(" Dashboard de la Plantation ")
inventaire = ouvrir_inventaire()
prix = ouvrir_prix()
tresorerie = ouvrir_tresorerie()

with st.sidebar:
    st.header(' Vendre des Fruits')
    fruit_vendre = st.selectbox("Choisir un fruit", list(inventaire.keys()))
    quantite_vendre = st.number_input("Quantite a vendre", min_value=1, step=1)
    
    if st.button("Vendre"):
        inventaire, tresorerie = vendre(inventaire, fruit_vendre, quantite_vendre, tresorerie, prix)
    
    st.header(" Recolter des Fruits")
    
    fruit_recolter = st.selectbox("Choisir un fruit à recolter", list(inventaire.keys()), key="recolte")
    quantite_recolter = st.number_input("Quantite à recolter", min_value=1, step=1, key="quantite")
    
st.header("Tresorerie")
st.metric(label="Montant disponible", value=f"{tresorerie:.2f} $")

st.header("Inventaire")
#Inventaire sous forme de tableau
st.table(inventaire)
#Inventaire sous forme de graphique
fig, ax = plt.subplots()
#Trier l'inventaire par quantité decroissante
inventaire = dict(sorted(inventaire.items(), key=lambda item:item[1], reverse=True))
ax.bar(inventaire.keys(), inventaire.values(), color="salmon")
ax.set_xlabel("Fruit")
ax.set_ylabel("Quantité")
ax.set_title("Inventaire")
st.pyplot(fig)

ecrire_inventaire(inventaire)
ecrire_tresorerie(tresorerie)