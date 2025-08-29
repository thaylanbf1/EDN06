import requests

cep = input("Digite o CEP (somente números): ")

url = f"https://viacep.com.br/ws/{cep}/json/"
resposta = requests.get(url)

if resposta.status_code == 200:
    dados = resposta.json()
    if "erro" not in dados:
        print("Endereço encontrado:")
        print("Logradouro:", dados["logradouro"])
        print("Bairro:", dados["bairro"])
        print("Cidade:", dados["localidade"])
        print("Estado:", dados["uf"])
    else:
        print("CEP não encontrado.")
else:
    print("Erro ao acessar a API ViaCEP.")
