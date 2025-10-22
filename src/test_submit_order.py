from trades.trade_specific_market import create_and_submit_order
from py_clob_client.order_builder.constants import BUY

# Token ID do 'Yes' (insira o que veio de test_get_market.py)
token_id = "2006684570364241896555682377056547936147873475006821796350135481625081540323"  # substitua pelo seu token válido

# Simulação: preço 0.044, quantidade 26
print("🧩 Simulando criação da ordem...")
order = create_and_submit_order(token_id, BUY, 0.044, 26)

print("\n✅ Ordem criada (simulação):")
print(order)
