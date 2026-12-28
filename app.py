import plotly.express as px
import pandas as pd

# Importer les données depuis le fichier CSV publié
données = pd.read_csv(
    "https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv"
)

# 1. Graphique existant (exemple du dépôt) : quantités vendues par région
figure = px.pie(données, values="qte", names="region", title="Quantité vendue par région")
# Écrire le résultat sur une page HTML
figure.write_html("ventes-par-region.html")
print("ventes-par-region.html généré avec succès !")

# --- Ajouts pour le brief Simplon (6.a et 6.b) ---
# Copier le DataFrame d'origine pour travailler sans le modifier
df_analyse = données.copy()

# Calculer le chiffre d'affaires pour chaque vente (ligne par ligne)
df_analyse["ca"] = df_analyse["prix"] * df_analyse["qte"]

# Regrouper par produit (groupby) pour calculer la quantité totale et le CA par produit
par_produit = (
    df_analyse.groupby("produit", as_index=False)
    .agg(
        quantite_totale=("qte", "sum"),
        chiffre_affaires=("ca", "sum"),
    )
)

# Afficher un contrôle rapide dans le terminal (vérification de cohérence avec SQL)
print(f"Chiffre d'affaires total : {df_analyse['ca'].sum()}")
print(par_produit)

# 6.a — Ventes par produit (quantités totales)
fig_ventes_produit = px.bar(
    par_produit.sort_values("quantite_totale", ascending=False),
    x="produit",
    y="quantite_totale",
    color="produit",
    text="quantite_totale",
    title="Ventes par produit (quantités totales)",
    labels={
        "produit": "Produit",
        "quantite_totale": "Quantité vendue (unités)",
    },
)
# Afficher les valeurs au-dessus des barres sans les couper si elles touchent le bord
fig_ventes_produit.update_traces(textposition="outside", cliponaxis=False)
fig_ventes_produit.update_layout(showlegend=False)
fig_ventes_produit.write_html("ventes-par-produit.html")

# 6.b — Chiffre d'affaires par produit
fig_ca_produit = px.bar(
    par_produit.sort_values("chiffre_affaires", ascending=False),
    x="produit",
    y="chiffre_affaires",
    color="produit",
    text="chiffre_affaires",
    title="Chiffre d'affaires par produit",
    labels={
        "produit": "Produit",
        "chiffre_affaires": "Chiffre d'affaires (unité non précisée)",
    },
)
fig_ca_produit.update_traces(textposition="outside", cliponaxis=False)
fig_ca_produit.update_layout(showlegend=False)
fig_ca_produit.write_html("chiffre-affaires-par-produit.html")

print("Graphiques générés avec succès : ventes-par-produit.html et chiffre-affaires-par-produit.html")