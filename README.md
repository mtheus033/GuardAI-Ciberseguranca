# GuardAI — Analisador Educacional de Segurança de Código

O GuardAI é uma ferramenta educacional em Python que analisa arquivos `.py` sem executá-los e procura padrões que podem indicar falhas de segurança.

**Escopo:** esta versão usa regras de análise estática. Não é um agente de IA conectado a um modelo e não substitui ferramentas profissionais nem revisão humana.

## O que verifica?
- Possíveis consultas vulneráveis a SQL Injection.
- Uso de `eval()` e `exec()`.
- Execução de processos com `shell=True`.
- Possíveis senhas, tokens e chaves gravados no código.
- Uso de MD5 ou SHA-1.
- Relatórios no terminal, Markdown ou JSON.

## Requisitos
- Python 3.10 ou superior.
- Nenhuma biblioteca externa.

## Como executar
Abra o terminal na pasta principal do projeto.

```bash
python --version
python -m guardai scan exemplos/codigo_vulneravel.py
python -m guardai scan exemplos
python -m guardai scan exemplos --format markdown --output relatorio.md
python -m guardai scan exemplos --format json --output relatorio.json
```

## Executar os testes
```bash
python -m unittest discover -s testes -v
```

## Regras
| Código | Gravidade | Verificação |
|---|---|---|
| G001 | ALTA | Consultas SQL montadas dinamicamente |
| G002 | MÉDIA | Uso de `eval()` ou `exec()` |
| G003 | ALTA | Execução com `shell=True` |
| G004 | ALTA | Possíveis credenciais gravadas no código |
| G005 | MÉDIA | Uso de MD5 ou SHA-1 |

As regras são heurísticas: podem gerar falsos positivos e falsos negativos. A ausência de alertas não garante que o código esteja seguro.

## Estrutura
```text
GuardAI-Ciberseguranca/
├── guardai/       # Código principal
├── exemplos/      # Exemplos vulneráveis e mais seguros
├── testes/        # Testes automatizados
├── docs/          # Documentação técnica
├── README.md
├── LICENSE
└── .gitignore
```

## Uso responsável
O programa não executa o código analisado nem acessa a rede. Use-o somente em projetos próprios ou com autorização. Não publique credenciais reais.

## Melhorias futuras
- Regras configuráveis.
- Análise mais completa do fluxo de dados.
- Exportação SARIF.
- Integração opcional com IA para explicar os alertas.

## Referências
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- CWE-89 SQL Injection: https://cwe.mitre.org/data/definitions/89.html
- CWE-95 Eval Injection: https://cwe.mitre.org/data/definitions/95.html
- CWE-78 Command Injection: https://cwe.mitre.org/data/definitions/78.html
- CWE-798 Credenciais embutidas: https://cwe.mitre.org/data/definitions/798.html

Licença: MIT. Consulte `LICENSE`.
