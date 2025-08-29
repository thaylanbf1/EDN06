import requests

url = "https://randomuser.me/api/"
resposta = requests.get(url)

if resposta.status_code == 200:
    dados = resposta.json()["results"][0]
    nome = f"{dados['name']['first']} {dados['name']['last']}"
    email = dados['email']
    pais = dados['location']['country']

    print("Perfil gerado:")
    print("Nome:", nome)
    print("Email:", email)
    print("País:", pais)
else:
    print("Erro ao acessar a API Random User.")
