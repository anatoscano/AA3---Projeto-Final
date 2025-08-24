import os

def remover_txt_sem_imagem(pasta):
    for ficheiro in os.listdir(pasta):
        if ficheiro.endswith('.txt'):
            caminho_txt = os.path.join(pasta, ficheiro)
            nome_base = os.path.splitext(ficheiro)[0]
            
            tem_imagem = any(
                os.path.exists(os.path.join(pasta, f"{nome_base}{ext}"))
                for ext in ['.jpg', '.png', '.jpeg']
            )
            
            if not tem_imagem:
                os.remove(caminho_txt)
                print(f"Removido: {caminho_txt}")

remover_txt_sem_imagem('D:/Ambiente 2025/final/train')
remover_txt_sem_imagem('D:/Ambiente 2025/final/val')
