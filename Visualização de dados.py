import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


df = pd.read_csv('C:/Users/victo/Downloads/ecommerce_preparados.csv')
print(df.head().to_string())

# Selecionar colunas
df = df[["Preço", "Qtd_Vendidos", "Gênero"]]

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Exemplo de DataFrame
# df = df[["Preço", "Qtd_Vendidos", "Gênero"]]

# Converter colunas numéricas (caso estejam como string)
df["Preço"] = df["Preço"].replace(",", ".", regex=True)
df["Preço"] = pd.to_numeric(df["Preço"], errors="coerce")
df["Qtd_Vendidos"] = pd.to_numeric(df["Qtd_Vendidos"], errors="coerce")

# -------------------------------
# 1. Gráfico de Histograma
plt.figure(figsize=(8,6))
sns.histplot(df["Preço"], bins=20, kde=True, color="blue")
plt.title("Distribuição dos Preços")
plt.xlabel("Preço")
plt.ylabel("Frequência")
plt.show()

# -------------------------------
# 2. Gráfico de Dispersão
plt.figure(figsize=(8,6))
sns.scatterplot(data=df, x="Preço", y="Qtd_Vendidos", hue="Gênero", alpha=0.7)
plt.title("Relação entre Preço e Vendas")
plt.xlabel("Preço")
plt.ylabel("Quantidade Vendida")
plt.show()

# -------------------------------
# 3. Mapa de Calor (Correlação)
plt.figure(figsize=(6,4))
corr = df[["Preço", "Qtd_Vendidos"]].corr()
sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
plt.title("Mapa de Calor das Correlações")
plt.show()

# -------------------------------
# 4. Gráfico de Barra
plt.figure(figsize=(10,6))
sns.barplot(data=df, x="Gênero", y="Qtd_Vendidos", hue="Gênero", palette="Blues_d", legend=False)
plt.title("Quantidade Vendida por Gênero")
plt.xlabel("Gênero")
plt.ylabel("Quantidade Vendida")
plt.show()

# -------------------------------
# 5. Gráfico de Pizza
plt.figure(figsize=(8,8))
plt.pie(
    df.groupby("Gênero")["Qtd_Vendidos"].sum(),
    labels=df.groupby("Gênero")["Qtd_Vendidos"].sum().index,
    autopct="%1.1f%%",
    startangle=90,
    colors=plt.cm.Paired.colors
)
plt.title("Participação de Vendas por Gênero")
plt.show()

# -------------------------------
# 6. Gráfico de Densidade
plt.figure(figsize=(8,6))
sns.kdeplot(df["Preço"], fill=True, color="green", alpha=0.5)
plt.title("Distribuição de Densidade dos Preços")
plt.xlabel("Preço")
plt.ylabel("Densidade")
plt.show()

# -------------------------------
# 7. Gráfico de Regressão
plt.figure(figsize=(8,6))
sns.regplot(data=df, x="Preço", y="Qtd_Vendidos", scatter_kws={"alpha":0.6}, line_kws={"color":"red"})
plt.title("Regressão Linear: Preço vs Vendas")
plt.xlabel("Preço")
plt.ylabel("Quantidade Vendida")
plt.show()