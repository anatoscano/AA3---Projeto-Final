import os

def alterar_primeiro_numero_pasta(pasta):
    for ficheiro in os.listdir(pasta):
        caminho_completo = os.path.join(pasta, ficheiro)
        if os.path.isfile(caminho_completo) and ficheiro.endswith('.txt'):
            with open(caminho_completo, 'r') as f:
                linhas = f.readlines()
            
            with open(caminho_completo, 'w') as f:
                for linha in linhas:
                    partes = linha.split()
                    if partes:
                        partes[0] = '0'  # Altera o primeiro número para 1
                        f.write(' '.join(partes) + '\n')


alterar_primeiro_numero_pasta('Normais')
