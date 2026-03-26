import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import sqlite3
from sklearn.linear_model import LinearRegression

# Titre du dashboard
st.title("📊 Sales Data Analysis Dashboard")
st.markdown("Analyse des ventes 2019 et prédictions 2020")

# Charger les données
conn = sqlite3.connect('data/sales.db')

# --- Section 1 : Revenus par mois ---
st.header("📅 Revenus par mois")
query1 = """
SELECT Month, ROUND(SUM(Sales), 2) AS Total_Revenus
FROM sales GROUP BY Month ORDER BY Month
"""
result1 = pd.read_sql_query(query1, conn)

fig1, ax1 = plt.subplots(figsize=(10,4))
ax1.bar(result1['Month'], result1['Total_Revenus'], color='#3498db')
ax1.set_xlabel('Mois')
ax1.set_ylabel('Revenus ($)')
st.pyplot(fig1)

# --- Section 2 : Revenus par ville ---
st.header("🏙️ Revenus par ville")
query2 = """
SELECT City, ROUND(SUM(Sales), 2) AS Total_Revenus
FROM sales GROUP BY City ORDER BY Total_Revenus DESC
"""
result2 = pd.read_sql_query(query2, conn)

fig2, ax2 = plt.subplots(figsize=(10,4))
ax2.bar(result2['City'], result2['Total_Revenus'], color='#e74c3c')
ax2.set_xlabel('Ville')
ax2.set_ylabel('Revenus ($)')
plt.xticks(rotation=45)
st.pyplot(fig2)

# --- Section 3 : Produits les plus vendus ---
st.header("📦 Produits les plus vendus")
query3 = """
SELECT Product, SUM("Quantity Ordered") AS Total_Vendu
FROM sales GROUP BY Product ORDER BY Total_Vendu DESC
"""
result3 = pd.read_sql_query(query3, conn)

fig3, ax3 = plt.subplots(figsize=(10,6))
ax3.barh(result3['Product'], result3['Total_Vendu'], color='#2ecc71')
ax3.set_xlabel('Quantité vendue')
st.pyplot(fig3)

# --- Section 4 : Prédictions 2020 ---
st.header("🤖 Prédictions des ventes 2020")
X = result1[['Month']]
y = result1['Total_Revenus']
model = LinearRegression()
model.fit(X, y)
mois_futurs = pd.DataFrame({'Month': range(1, 13)})
predictions = model.predict(mois_futurs)

fig4, ax4 = plt.subplots(figsize=(10,4))
ax4.plot(result1['Month'], result1['Total_Revenus'], 
         color='#3498db', marker='o', label='Réel 2019')
ax4.plot(range(1,13), predictions, 
         color='#e74c3c', marker='s', linestyle='--', label='Prédit 2020')
ax4.set_xlabel('Mois')
ax4.set_ylabel('Revenus ($)')
ax4.legend()
st.pyplot(fig4)

st.success("✅ Dashboard créé avec succès !")