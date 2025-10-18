import streamlit as st
import pandas as pd
from datetime import datetime

# ===== Dados fictícios (pode ser trocado pela planilha real) =====
if "produtos" not in st.session_state:
    st.session_state.produtos = pd.DataFrame({
        "Nome": ["Geladeira", "Fogão", "Micro-ondas", "Máquina de Lavar", "Liquidificador"],
        "Estoque": [10, 15, 20, 8, 30]
    })

if "pedidos" not in st.session_state:
    st.session_state.pedidos = pd.DataFrame(columns=["Data", "Produto", "Quantidade", "Canal"])

# ===== Interface =====
st.title("📦 Integração de Pedidos - Loja")

st.subheader("📊 Estoque Atual")
st.dataframe(st.session_state.produtos, width="stretch")

st.subheader("🛒 Novo Pedido")
col1, col2, col3 = st.columns(3)

with col1:
    produto = st.selectbox("Produto", st.session_state.produtos["Nome"])

with col2:
    quantidade = st.number_input("Quantidade", min_value=1, step=1)

with col3:
    canal = st.selectbox("Canal", ["WhatsApp", "E-commerce"])

if st.button("Registrar Pedido"):
    # Atualizar estoque
    idx = st.session_state.produtos[st.session_state.produtos["Nome"] == produto].index[0]
    estoque_atual = st.session_state.produtos.at[idx, "Estoque"]
    novo_estoque = max(estoque_atual - quantidade, 0)
    st.session_state.produtos.at[idx, "Estoque"] = novo_estoque

    # Registrar pedido
    novo_pedido = {
        "Data": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "Produto": produto,
        "Quantidade": quantidade,
        "Canal": canal
    }
    st.session_state.pedidos = pd.concat(
        [st.session_state.pedidos, pd.DataFrame([novo_pedido])],
        ignore_index=True
    )

    st.success("✅ Pedido registrado com sucesso!")

st.subheader("📋 Histórico de Pedidos")
st.dataframe(st.session_state.pedidos, width="stretch")
