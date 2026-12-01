# TakeFlow

Sistema interno de gerenciamento e análise de projetos audiovisuais desenvolvido em Python.

## Sobre o projeto

A aplicação tem como objetivo permitir o registro e acompanhamento dos projetos desde a fase de estudo e desenvolvimento até sua produção, reunindo informações sobre orçamento, necessidade de financiamento, origem dos recursos e andamento de cada produção.

O sistema foi desenvolvido progressivamente em Python, evoluindo de uma aplicação de terminal para uma plataforma modular com persistência de dados, estruturas de dados avançadas e visualização gráfica.

## Funcionalidades atuais

- Cadastro e persistência de projetos audiovisuais em JSON ('projetos.json')
- Contagem de projetos cadastrados
- Registro de horas trabalhadas por projeto
- Registro do valor recebido por projeto
- Cálculo do faturamento total e do ticket médio por projeto
- Análise temporal com agrupamento por período e cálculo de variação percentual
- Gerenciamento da fila de pós-produção em ordem de chegada (Fila FIFO com 'collections.deque')
- Histórico recente de ações realizadas na sessão (Pilha LIFO)
- Indexação financeira e consulta por valor em ordem crescente (Árvore Binária de Busca)
- Validação de dados inseridos pelo usuário
- Geração de gráficos analíticos em PNG via Matplotlib

## Tecnologias

- Python
- JSON
- Matplotlib
- Git
- GitHub

## Status

Em andamento. (Fase 3)

## Autor

Desenvolvido por **Theo Bansemer**.