"""Exemplos ilustrativos de práticas mais seguras."""
import hashlib
import os
import subprocess

def buscar_usuario(cursor, nome):
    cursor.execute("SELECT * FROM usuarios WHERE nome = ?", (nome,))

def executar_busca(endereco):
    subprocess.run(["ping", "-c", "1", endereco], check=False)

token_servico = os.getenv("TOKEN_SERVICO")
resumo_arquivo = hashlib.sha256(b"exemplo").hexdigest()
