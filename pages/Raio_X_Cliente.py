import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide")
st.title("🔎 Raio-X do Cliente")

# =========================
# BUSCA
# =========================
cliente = st.text_input("🔎 Buscar cliente")

if cliente:

    st.markdown(f"## Cliente: **{cliente}**")

    # =========================
    # DADOS MOCK (substituir depois pelo Oracle)
    # =========================
    df_vendas = pd.DataFrame({
        "data": pd.date_range(start="2025-01-01", periods=10, freq="ME"),
        "valor": [1000, 1500, 1200, 1800, 2000, 1700, 2200, 2100, 2500, 3000]
    })

    df_produtos = pd.DataFrame({
        "produto": ["Filtro", "Óleo", "Correia", "Pneu"],
        "quantidade": [50, 40, 30, 20]
    })

    df_historico = pd.DataFrame({
        "data": pd.date_range(start="2025-01-01", periods=10, freq="ME"),
        "produto": ["Filtro"]*10,
        "valor": [1000, 1500, 1200, 1800, 2000, 1700, 2200, 2100, 2500, 3000]
    })
    # =========================
    # PRODUTO QUE PAROU DE COMPRAR
    # =========================
    df_historico['data'] = pd.to_datetime(df_historico['data'])

    ultimas_compras = df_historico.sort_values("data").groupby("produto").last().reset_index()

    ultimas_compras['dias_sem_compra'] = (pd.Timestamp.today() - ultimas_compras['data']).dt.days

    produtos_parados = ultimas_compras[ultimas_compras['dias_sem_compra'] > 60]
    
    df_frota = pd.DataFrame({
        "Máquina": ["Trator X", "Colheitadeira Y"],
        "Ano": [2018, 2020]
    })

    # =========================
    # CÁLCULOS
    # =========================
    ultima_compra = df_vendas['data'].max()
    dias_sem_compra = (pd.Timestamp.today() - ultima_compra).days

    total = df_vendas['valor'].sum()
    pedidos = len(df_vendas)
    ticket_medio = total / pedidos

    # =========================
    # STATUS DO CLIENTE
    # =========================
    if dias_sem_compra <= 30:
        status = "🟢 ATIVO"
    elif dias_sem_compra <= 90:
        status = "🟡 ATENÇÃO"
    else:
        status = "🔴 INATIVO"

    st.markdown(f"### Status: {status}")

    # =========================
    # KPIs
    # =========================
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("💰 Total Comprado", f"R$ {total:,.0f}")
    col2.metric("📦 Pedidos", pedidos)
    col3.metric("🎯 Ticket Médio", f"R$ {ticket_medio:,.0f}")
    col4.metric("📅 Última Compra", ultima_compra.strftime("%d/%m/%Y"))

    # =========================
    # GRÁFICOS
    # =========================
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📈 Evolução de Compras")
        fig = px.line(df_vendas, x="data", y="valor", markers=True)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.subheader("🏆 Produtos Mais Comprados")
        fig2 = px.bar(df_produtos, x="produto", y="quantidade")
        st.plotly_chart(fig2, use_container_width=True)

    # =========================
    # 🧠 MODO VENDEDOR
    # =========================
    st.subheader("🧠 Modo Vendedor")

    # Situação
    if dias_sem_compra <= 30:
        situacao = "🟢 Cliente ativo e comprando bem"
    elif dias_sem_compra <= 90:
        situacao = "🟡 Cliente começando a esfriar"
    else:
        situacao = "🔴 Cliente inativo (risco de perda)"

    # Oportunidade
    if dias_sem_compra > 60:
        oportunidade = "Reativação de cliente"
    elif ticket_medio < 1500:
        oportunidade = "Aumentar ticket médio (cross-sell)"
    else:
        oportunidade = "Manutenção e fidelização"

    # Produto mais comprado
    produto_top = df_produtos.sort_values(by="quantidade", ascending=False).iloc[0]["produto"]
    # =========================
    # PRODUTO PARADO
    # =========================
    if not produtos_parados.empty:
        produto_parado = produtos_parados.sort_values(by="dias_sem_compra", ascending=False).iloc[0]["produto"]
        dias_parado = int(produtos_parados.sort_values(by="dias_sem_compra", ascending=False).iloc[0]["dias_sem_compra"])
    else:
        produto_parado = None
    # Abordagem
    if produto_parado:
        abordagem = f"{cliente}, notei que você comprava {produto_parado} mas faz {dias_parado} dias que não pega. Podemos verificar se está precisando novamente?"
    elif dias_sem_compra > 60:
        abordagem = f"{cliente}, faz um tempo que você não compra conosco. Posso te mostrar algumas condições especiais?"
    elif ticket_medio < 1500:
        abordagem = f"{cliente}, você costuma comprar {produto_top}. Temos itens complementares que podem melhorar seu desempenho."
    else:
        abordagem = f"{cliente}, vi que você tem um bom volume de compras, podemos alinhar condições especiais pra você."

    col1, col2 = st.columns(2)

    with col1:
        st.info(f"📊 Situação: {situacao}")
        st.warning(f"🎯 Oportunidade: {oportunidade}")

    with col2:
        st.success("💬 Sugestão de abordagem:")
        st.write(f"“{abordagem}”")

        # =========================
        # 📋 COPIAR ABORDAGEM
        # =========================
        st.markdown("### 📋 Copiar abordagem")

        st.code(abordagem, language="text")

        st.caption("💡 Clique no ícone de copiar no canto direito")

    # =========================
    # COMERCIAL
    # =========================
    st.subheader("👥 Comercial")

    col1, col2 = st.columns(2)
    col1.write("Filial principal: Campo Grande")
    col2.write("Vendedor principal: João")

    # =========================
    # FROTA
    # =========================
    st.subheader("🚜 Frota")
    st.dataframe(df_frota)

    # =========================
    # HISTÓRICO
    # =========================
    st.subheader("📋 Histórico de Compras")
    st.dataframe(df_historico)
    