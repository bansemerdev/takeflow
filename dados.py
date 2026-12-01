import json
import os

ARQUIVO_DADOS = "projetos.json"

def carregar_projetos(caminho=ARQUIVO_DADOS):
    """
    Lê os projetos salvos no arquivo JSON.
    Complexidade: O(n), onde n é o número de projetos no arquivo JSON.
    """

    if not os.path.exists(caminho):
        return [] 
    with open(caminho, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)

def salvar_projetos(projetos, caminho=ARQUIVO_DADOS):
    """
    Persiste a lista completa de projetos no arquivo JSON.
    Complexidade: O(n), onde n é o numero de projetos serializados.
    """

    with open (caminho, "w", encoding= "utf-8") as arquivo:
        json.dump(projetos, arquivo, ensure_ascii=False, indent=2)