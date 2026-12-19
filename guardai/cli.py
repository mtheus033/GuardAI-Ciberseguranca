"""Interface de linha de comando do GuardAI."""
import argparse
from pathlib import Path
from .scanner import scan_path
from .reporters import render_json, render_markdown

def main(argv=None):
    parser = argparse.ArgumentParser(prog="guardai",
        description="Analisador educacional de segurança para código Python")
    sub = parser.add_subparsers(dest="acao", required=True)
    analisar = sub.add_parser("scan", help="Analisa um arquivo Python ou uma pasta")
    analisar.add_argument("caminho", help="Caminho do arquivo ou pasta")
    analisar.add_argument("--format", choices=("text", "markdown", "json"), default="text",
        help="Formato do relatório")
    analisar.add_argument("--output", help="Salva o relatório em um arquivo")
    args = parser.parse_args(argv)
    try:
        alertas = scan_path(args.caminho)
    except (FileNotFoundError, PermissionError) as erro:
        print(f"Erro: {erro}")
        return 2
    if args.format == "json":
        saida = render_json(alertas)
    elif args.format == "markdown":
        saida = render_markdown(alertas)
    else:
        saida = "\\n".join(
            f"[{a.severity}] {a.rule_id} {a.file}:{a.line} — {a.title}: {a.message}\\n  Correção: {a.recommendation}"
            for a in alertas) or "Nenhum alerta encontrado nas regras implementadas."
    if args.output:
        Path(args.output).write_text(saida + "\\n", encoding="utf-8")
        print(f"Relatório salvo em: {args.output}")
    else:
        print(saida)
    return 1 if alertas else 0
