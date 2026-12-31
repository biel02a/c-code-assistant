# Assistente de Código C

Reconstrução de portfólio com assistência de IA. O conceito anterior de assistente foi implementado como uma ferramenta didática offline em Python, baseada em exemplos revisáveis de C. Não é um modelo generativo e não usa API, tokens ou execução automática de código.

## Funcionalidades

- Consulta a seis temas de C pelo terminal.
- Explicação e exemplo de código para cada tema.
- Validação de consultas desconhecidas.

## Execução

Requer Python 3.8 ou superior, sem dependências externas.

```bash
python -m src.assistente --listar
python -m src.assistente ponteiros
python -m unittest discover -s tests -v
```

## Temas

| Digite | O exemplo mostra |
| --- | --- |
| `vetores` | Um vetor de inteiros percorrido com `for` |
| `funcoes` | Uma soma separada em função |
| `ponteiros` | Uma variável alterada pelo endereço |
| `memoria` | `malloc`, verificação do retorno e `free` |
| `estruturas` | Uma `struct` com dois campos |
| `recursao` | O fatorial e seu caso base |

Digite o tema sem acento, como na tabela. Maiúsculas e minúsculas não fazem diferença.

## Estrutura

- `src/assistente.py`: catálogo de temas e interface de terminal.
- `tests/test_assistente.py`: testes automatizados.

## Limitações

A consulta é por tópico exato; não interpreta linguagem natural. A integração com IA generativa não foi reconstruída. Os exemplos são educacionais.

## Validação

Três testes passaram em Linux: tópicos cadastrados, normalização da consulta e rejeição de tópico desconhecido. Os seis exemplos de C também compilaram com GCC (`-std=c11 -Wall -Wextra -Werror`) e rodaram sem erros.
