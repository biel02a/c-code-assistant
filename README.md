# Assistente de Código C

Reconstrução de portfólio com assistência de IA. O conceito anterior de assistente foi implementado como uma ferramenta didática offline em Python, baseada em exemplos revisáveis de C. Não é um modelo generativo e não usa API, tokens ou execução automática de código.

## Funcionalidades

- Consulta a seis tópicos: vetores, funções, ponteiros, memória dinâmica, estruturas e recursão.
- Explicação e exemplo de código para cada tema.
- Validação de consultas desconhecidas.

## Execução

Requer Python 3.8 ou superior, sem dependências externas.

```bash
python -m src.assistente --listar
python -m src.assistente ponteiros
python -m unittest discover -s tests -v
```

## Limitações

A consulta é por tópico exato; não interpreta linguagem natural. A integração com IA generativa não foi reconstruída. Os exemplos são educacionais.

## Validação

Três testes passaram em Linux: tópicos cadastrados, normalização da consulta e rejeição de tópico desconhecido.
