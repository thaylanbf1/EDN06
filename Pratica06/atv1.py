import random
import string

def GerarSenhas(tam: int) -> str:
    carc = string.ascii_letters + string.digits + string.punctuation
    senha = ''.join(random.choice(carc) for _ in range(tam))

    return senha

tamanho = int(input("Digite o tamanho da senha desejada: "))
print("Senha gerada: ", GerarSenhas(tamanho))