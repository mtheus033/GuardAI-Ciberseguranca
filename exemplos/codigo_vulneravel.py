"""Exemplos intencionalmente inseguros para testar o analisador."""
import hashlib
import subprocess

def buscar_usuario(cursor, nome):
    consulta = f"SELECT * FROM usuarios WHERE nome = '{nome}'"
    cursor.execute(consulta)

def calcular(expressao):
    return eval(expressao)

def executar_busca(endereco):
    subprocess.run("ping -c 1 " + endereco, shell=True, check=False)

senha_demo = "valor-falso-apenas-para-teste"
resumo_antigo = hashlib.md5(b"exemplo").hexdigest()
