import os
import random

# Caminho da pasta onde estão os arquivos
pasta = r"C:\Users\erick\Music\SD"

# Lista todos os arquivos da pasta
arquivos = os.listdir(pasta)

# Ordena os arquivos (opcional, mas geralmente útil)
arquivos.sort()

# Renomeia cada arquivo
for i, nome in enumerate(arquivos, start=1):
    # Pega a extensão do arquivo
    extensao = os.path.splitext(nome)[1]

    # Novo nome (ex: 1.txt, 2.jpg, 3.pdf...)
    novo_nome = f"{random.randint(1,10000000)}{extensao}"

    # Caminho completo
    caminho_antigo = os.path.join(pasta, nome)
    caminho_novo = os.path.join(pasta, novo_nome)

    # Renomeia
    os.rename(caminho_antigo, caminho_novo)

print("Arquivos renomeados com sucesso!")
