import sqlite3
from pathlib import Path

caminho_do_arquivo = Path(__file__) 
pasta_banco = caminho_do_arquivo.parent 
pasta_app = pasta_banco.parent 
raiz_projeto = pasta_app.parent 
pasta_dados = raiz_projeto / "dados"
caminho_do_banco = pasta_dados / "gestor.db"

def obter_conexao():
    pasta_dados.mkdir(parents=True, exist_ok=True)
    conexao = sqlite3.connect(caminho_do_banco)
    conexao.execute("PRAGMA foreign_keys = ON;")
    return conexao