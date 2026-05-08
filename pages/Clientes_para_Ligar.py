import streamlit as st
import pandas as pd

st.set_page_config(layout="wide")
st.title("📞 Clientes para Ligar Hoje")

# =========================
# MOCK DE CLIENTES
# =========================
df_clientes = pd.DataFrame({
    "cliente": ["João", "Maria", "Carlos", "Ana"],
    "ultima_compra": pd.to_datetime(["2025-01-01", "2025-03-01", "2025-02-15", "2025-04-01"]),
    "total_comprado": [10000, 5000, 8000, 2000],
    "produto_top": ["Filtro", "Óleo", "Correia", "Pneu"]
})

# =========================
# CÁLCULOS
# =========================
df_clientes["dias_sem_compra"] = (pd.Timestamp.today() - df_clientes["ultima_compra"]).dt.days

# =========================
# SCORE DE PRIORIDADE
# =========================
def calcular_score(row):
    score = 0

    # tempo sem comprar
    if row["dias_sem_compra"] > 90:
        score += 3
    elif row["dias_sem_compra"] > 60:
        score += 2
    elif row["dias_sem_compra"] > 30:
        score += 1

    # valor do cliente
    if row["total_comprado"] > 8000:
        score += 2
    elif row["total_comprado"] > 4000:
        score += 1

    return score

df_clientes["score"] = df_clientes.apply(calcular_score, axis=1)

# =========================
# CLASSIFICAÇÃO
# =========================
def classificar(score):
    if score >= 4:
        return "🔥 Alta Prioridade"
    elif score >= 2:
        return "⚠️ Média"
    else:
        return "🟢 Baixa"

df_clientes["prioridade"] = df_clientes["score"].apply(classificar)

# =========================
# ORDENAR
# =========================
df_clientes = df_clientes.sort_values(by="score", ascending=False)

# =========================
# EXIBIÇÃO
# =========================
st.subheader("📊 Lista Prioritária")

st.dataframe(df_clientes)

# =========================
# MODO VENDEDOR EM MASSA
# =========================
st.subheader("🧠 Sugestões de abordagem")

for _, row in df_clientes.iterrows():

    if row["dias_sem_compra"] > 60:
        mensagem = f"{row['cliente']}, faz um tempo que você não compra conosco. Posso te mostrar algumas condições?"
    else:
        mensagem = f"{row['cliente']}, vi que você costuma comprar {row['produto_top']}. Temos novidades que podem te interessar."

    with st.expander(f"📞 {row['cliente']} ({row['prioridade']})"):
        st.write(mensagem)
        st.code(mensagem, language="text")