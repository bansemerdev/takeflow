def classificar_projeto(valor, limite_medio=500, limite_alto=1000):
    """
    Classifica um projeto com base no valor recebido.
    Complexidade de Tempo: O(1) | Complexidade de Espaço: O(1)
    """
    if valor >= limite_alto:
        return "Projeto de alto valor"
    elif valor >= limite_medio:
        return "Projeto de médio valor"
    else:
        return "Projeto de baixo valor"


def calcular_faturamento(projetos):
    """
    Calcula o faturamento total acumulado.
    Complexidade de Tempo: O(n) | Complexidade de Espaço: O(1)
    """
    return sum(p["valor"] for p in projetos)


def calcular_total_horas(projetos):
    """
    Calcula o total de horas trabalhadas em todos os projetos.
    Complexidade de Tempo: O(n) | Complexidade de Espaço: O(1)
    """
    return sum(p["horas"] for p in projetos)


def calcular_valor_medio(projetos):
    """
    Calcula o ticket médio por projeto.
    Complexidade de Tempo: O(n) | Complexidade de Espaço: O(1)
    """
    if not projetos:
        return 0.0
    return calcular_faturamento(projetos) / len(projetos)


def somar_horas_avulsas(*horas):
    """
    Soma qualquer quantidade de horas passadas como argumentos posicionais variáveis (*args).
    Complexidade de Tempo: O(k), onde k é a quantidade de argumentos | Espaço: O(1)
    """
    return sum(horas)


def gerar_painel_indicadores(faturamento, total_horas, valor_medio, **metadados):
    """
    Consolida os indicadores de desempenho e aceita metadados arbitrários (**kwargs).
    Complexidade de Tempo: O(m), onde m é o número de metadados | Espaço: O(m)
    """
    return {
        "faturamento_total": faturamento,
        "total_horas": total_horas,
        "valor_medio_projeto": valor_medio,
        "metadados": metadados
    }


def analisar_evolucao_temporal(projetos):
    """
    Agrupa o faturamento por período (AAAA-MM), ordena cronologicamente e calcula
    a variação percentual entre períodos consecutivos.
    Complexidade de Tempo: O(n + p log p), onde n é o total de projetos e p é o total de períodos únicos.
    Complexidade de Espaço: O(p)
    """
    faturamento_por_periodo = {}
    for p in projetos:
        periodo = p["periodo"]
        faturamento_por_periodo[periodo] = faturamento_por_periodo.get(periodo, 0.0) + p["valor"]

    periodos_ordenados = sorted(faturamento_por_periodo.keys())
    relatorio_temporal = []
    valor_anterior = None

    for periodo in periodos_ordenados:
        valor_atual = faturamento_por_periodo[periodo]
        if valor_anterior is None or valor_anterior == 0:
            variacao_pct = None
        else:
            variacao_pct = ((valor_atual - valor_anterior) / valor_anterior) * 100

        relatorio_temporal.append({
            "periodo": periodo,
            "faturamento": valor_atual,
            "variacao_percentual": variacao_pct
        })
        valor_anterior = valor_atual

    return relatorio_temporal


def agrupar_por_tipo(projetos):
    """
    Agrupa o faturamento total por categoria/tipo de projeto audiovisual.
    Complexidade de Tempo: O(n) | Complexidade de Espaço: O(t), onde t é o número de tipos distintos.
    """
    totais_tipo = {}
    for p in projetos:
        tipo = p["tipo"]
        totais_tipo[tipo] = totais_tipo.get(tipo, 0.0) + p["valor"]
    return totais_tipo