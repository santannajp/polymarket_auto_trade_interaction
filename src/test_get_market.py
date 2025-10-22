from markets.get_markets import get_market
import json

# Condition ID do mercado desejado
condition_id = "0x3648ab7c146a9a85957e07c1d43a82272be71fde767822fd425e10ba0d6c0757"

market = get_market(condition_id)

# Exibir estrutura básica do mercado
print(json.dumps(market, indent=2))

# Buscar token 'Yes'
yes_token = next((item for item in market['tokens'] if item.get('outcome') == 'Yes'), None)

if yes_token:
    print("\n✅ Token YES encontrado:")
    print(json.dumps(yes_token, indent=2))
else:
    print("\n⚠️ Nenhum token 'Yes' encontrado.")
