# Metodologia

O GuardAI faz análise estática usando a Árvore Sintática Abstrata (AST) do Python. O código é interpretado sintaticamente, mas não é executado.

## Etapas
1. Recebe o caminho de um arquivo ou pasta.
2. Localiza arquivos `.py`.
3. Interpreta o código com `ast.parse`.
4. Percorre a estrutura e aplica regras.
5. Registra regra, gravidade, arquivo, linha e recomendação.
6. Exibe os resultados ou gera relatório JSON/Markdown.

## Regras e referências
| Código | Tema | Referência |
|---|---|---|
| G001 | SQL Injection | CWE-89 |
| G002 | Eval Injection | CWE-95 |
| G003 | Injeção de comandos | CWE-78 |
| G004 | Credenciais no código | CWE-798 |
| G005 | Hash fraco | CWE-328 |

## Limitações
As regras são heurísticas e podem gerar falsos positivos e falsos negativos. Por exemplo, G001 identifica consulta montada dinamicamente, mas não confirma se a entrada vem de um usuário malicioso. Uma solução mais completa precisaria rastrear o fluxo dos dados e considerar o contexto da aplicação.
