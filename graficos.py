import matplotlib.pyplot as plt
from metricas import analisar_evolucao_temporal, agrupar_por_tipo


def gerar_dashboard_graficos(projetos):
    """
    Gera e salva duas visualizações gráficas em PNG utilizando Matplotlib:
    1. grafico_evolucao_temporal.png (Gráfico de Linha do faturamento mensal)
    2. grafico_faturamento_tipo.png (Gráfico de Barras por categoria de projeto)
    Complexidade de Tempo: O(n + p log p)
    """
    if not projetos:
        print("Sem dados suficientes para gerar gráficos.")
        return []

    arquivos_gerados = []

    # 1. Gráfico de Linha: Evolução Temporal do Faturamento
    evolucao = analisar_evolucao_temporal(projetos)
    periodos = [item["periodo"] for item in evolucao]
    valores_mensais = [item["faturamento"] for item in evolucao]

    plt.figure(figsize=(8, 4.5))
    plt.plot(periodos, valores_mensais, marker="o", linewidth=2.5, color="#2563EB")
    plt.title("TakeFlow - Evolução Mensal do Faturamento (R$)", fontsize=12, fontweight="bold")
    plt.xlabel("Período (Ano-Mês)")
    plt.ylabel("Faturamento (R$)")
    plt.grid(True, linestyle="--", alpha=0.6)

    for i, val in enumerate(valores_mensais):
        plt.annotate(f"R$ {val:.0f}", (periodos[i], valores_mensais[i]),
                     textcoords="offset points", xytext=(0, 8), ha="center", fontsize=9)

    plt.tight_layout()
    arq_linha = "grafico_evolucao_temporal.png"
    plt.savefig(arq_linha, dpi=150)
    plt.close()
    arquivos_gerados.append(arq_linha)

    # 2. Gráfico de Barras: Faturamento por Tipo de Projeto
    por_tipo = agrupar_por_tipo(projetos)
    tipos = list(por_tipo.keys())
    valores_tipo = list(por_tipo.values())

    plt.figure(figsize=(8, 4.5))
    barras = plt.bar(tipos, valores_tipo, color="#10B981", width=0.55)
    plt.title("TakeFlow - Faturamento por Categoria Audiovisual (R$)", fontsize=12, fontweight="bold")
    plt.xlabel("Tipo de Projeto")
    plt.ylabel("Faturamento Acumulado (R$)")
    plt.grid(axis="y", linestyle="--", alpha=0.6)

    for barra in barras:
        altura = barra.get_height()
        plt.annotate(f"R$ {altura:.0f}",
                     xy=(barra.get_x() + barra.get_width() / 2, altura),
                     xytext=(0, 4), textcoords="offset points",
                     ha="center", va="bottom", fontsize=9)

    plt.tight_layout()
    arq_barras = "grafico_faturamento_tipo.png"
    plt.savefig(arq_barras, dpi=150)
    plt.close()
    arquivos_gerados.append(arq_barras)

    return arquivos_gerados