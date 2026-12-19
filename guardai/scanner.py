"""Analisador estático educacional. O código analisado nunca é executado."""
from __future__ import annotations
import ast
import re
from dataclasses import dataclass
from pathlib import Path

@dataclass
class Finding:
    rule_id: str
    severity: str
    title: str
    message: str
    file: str
    line: int
    recommendation: str

def scan_source(source: str, filename: str = "<memoria>") -> list[Finding]:
    """Analisa o código-fonte e retorna os alertas encontrados."""
    try:
        tree = ast.parse(source, filename=filename)
    except SyntaxError as erro:
        return [Finding("G000", "BAIXA", "Erro de sintaxe",
            f"Não foi possível interpretar o arquivo: {erro.msg}", filename,
            erro.lineno or 1, "Corrija a sintaxe e execute a análise novamente.")]

    alertas = []
    def adicionar(regra, gravidade, titulo, mensagem, no, recomendacao):
        alertas.append(Finding(regra, gravidade, titulo, mensagem, filename,
            getattr(no, "lineno", 1), recomendacao))

    for no in ast.walk(tree):
        if isinstance(no, ast.Call):
            nome = no.func.attr if isinstance(no.func, ast.Attribute) else (
                no.func.id if isinstance(no.func, ast.Name) else "")
            if nome in {"execute", "executemany", "raw"} and no.args:
                consulta = no.args[0]
                if isinstance(consulta, (ast.BinOp, ast.JoinedStr, ast.Call)):
                    adicionar("G001", "ALTA", "Possível SQL Injection",
                        "A consulta SQL parece estar sendo montada dinamicamente.",
                        no, "Use consultas parametrizadas e envie os valores separadamente.")
            if nome in {"eval", "exec"}:
                adicionar("G002", "MÉDIA", "Execução dinâmica de código",
                    f"O uso de {nome}() pode executar dados como código.", no,
                    "Evite eval() e exec(); use operações permitidas explicitamente.")
            if nome in {"run", "Popen", "call", "check_call", "check_output"}:
                if any(k.arg == "shell" and isinstance(k.value, ast.Constant)
                       and k.value.value is True for k in no.keywords):
                    adicionar("G003", "ALTA", "Execução de comando pelo shell",
                        "Uma chamada de subprocesso está usando shell=True.", no,
                        "Prefira uma lista de argumentos com shell=False e valide as entradas.")
            if nome.lower() in {"md5", "sha1"}:
                adicionar("G005", "MÉDIA", "Algoritmo de hash fraco",
                    f"Foi detectado o uso de {nome}; não é adequado para armazenar senhas.",
                    no, "Para senhas, use Argon2id, scrypt, bcrypt ou PBKDF2.")

        if isinstance(no, (ast.Assign, ast.AnnAssign)):
            alvos = no.targets if isinstance(no, ast.Assign) else [no.target]
            valor = no.value
            if isinstance(valor, ast.Constant) and isinstance(valor.value, str) and valor.value:
                for alvo in alvos:
                    nomes = [n.id.lower() for n in ast.walk(alvo) if isinstance(n, ast.Name)]
                    for variavel in nomes:
                        if re.search(r"(password|passwd|secret|api_key|token|private_key|senha|segredo|chave)", variavel):
                            adicionar("G004", "ALTA", "Possível credencial exposta",
                                f"A variável '{variavel}' parece guardar um segredo diretamente no código.",
                                no, "Use variáveis de ambiente ou um gerenciador de segredos. Troque credenciais expostas.")

    unicos = {(a.rule_id, a.line, a.message): a for a in alertas}
    return sorted(unicos.values(), key=lambda a: (a.line, a.rule_id))

def scan_path(caminho: str | Path) -> list[Finding]:
    """Analisa um arquivo .py ou todos os arquivos Python de uma pasta."""
    alvo = Path(caminho)
    if alvo.is_file():
        arquivos = [alvo] if alvo.suffix == ".py" else []
    elif alvo.is_dir():
        arquivos = sorted(p for p in alvo.rglob("*.py")
                          if ".venv" not in p.parts and "__pycache__" not in p.parts)
    else:
        raise FileNotFoundError(f"Caminho não encontrado: {alvo}")
    resultados = []
    for arquivo in arquivos:
        try:
            codigo = arquivo.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        resultados.extend(scan_source(codigo, str(arquivo)))
    return resultados
