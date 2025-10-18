import gspread
from oauth2client.service_account import ServiceAccountCredentials
import random
from datetime import datetime

# Conectar ao Google Sheets
scope = ["https://spreadsheets.google.com/feeds","https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name("credenciais.json", scope)
client = gspread.authorize(creds)

# Abrir planilha
sheet = client.open("Loja")
produtos_sheet = sheet.worksheet("Produtos")
pedidos_sheet = sheet.worksheet("Pedidos")

# Simular pedido de WhatsApp / e-commerce
def gerar_pedido():
    produtos = produtos_sheet.get_all_records()
    produto = random.choice(produtos)
    quantidade = random.randint(1, 3)
    return {"produto": produto["Nome"], "quantidade": quantidade, "canal": random.choice(["WhatsApp", "E-commerce"])}

# Processar pedido
def processar_pedido(pedido):
    # Atualizar estoque
    produtos = produtos_sheet.get_all_records()
    for i, p in enumerate(produtos, start=2):  # Planilha tem cabeçalho
        if p["Nome"] == pedido["produto"]:
            novo_estoque = p["Estoque"] - pedido["quantidade"]
            produtos_sheet.update_cell(i, 2, max(novo_estoque, 0))  # Coluna 2 = Estoque
            break

    # Registrar pedido
    pedidos_sheet.append_row([datetime.now().strftime("%d/%m/%Y %H:%M"), pedido["produto"], pedido["quantidade"], pedido["canal"]])
    print(f"Pedido processado: {pedido}")

# Simulação de pedidos
for _ in range(5):
    pedido = gerar_pedido()
    processar_pedido(pedido)
