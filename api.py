import requests

# 1. Defina a URL da API que deseja coletar
url = "https://exemplo.com"

# 2. Faça a requisição do tipo GET
response = requests.get(url)

# 3. Verifique se a requisição foi bem-sucedida (status 200)
if response.status_code == 200:
    # 4. Converta a resposta para formato JSON (dicionário Python)
    dados = response.json()

    # Exemplo: exibir os dados coletados
    print(dados)
else:
    print(f"Erro ao acessar a API. Código de status: {response.status_code}")