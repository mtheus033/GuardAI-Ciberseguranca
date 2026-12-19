"""Geração de relatórios em português."""
import json
from .scanner import Finding

def render_json(alertas: list[Finding]) -> str:
    return json.dumps([a.__dict__ for a in alertas], indent=2, ensure_ascii=False)

def render_markdown(alertas: list[Finding]) -> str:
    totais = {nivel: sum(a.severity == nivel for a in alertas)
              for nivel in ("ALTA", "MÉDIA", "BAIXA")}
    linhas = ["# GuardAI — Relatório de análise", "",
        f"- Total de alertas: **{len(alertas)}**",
        f"- ALTA: **{totais['ALTA']}** | MÉDIA: **{totais['MÉDIA']}** | BAIXA: **{totais['BAIXA']}**",
        "", "> Alertas heurísticos: revise manualmente. Nenhum alerta não comprova segurança.", ""]
    if not alertas:
        linhas.append("Nenhum padrão coberto pelas regras foi encontrado.")
    for a in alertas:
        linhas += [f"## {a.rule_id} — {a.title}", f"- **Gravidade:** {a.severity}",
            f"- **Arquivo:** `{a.file}` (linha {a.line})",
            f"- **Descrição:** {a.message}", f"- **Como corrigir:** {a.recommendation}", ""]
    return "\\n".join(linhas)
