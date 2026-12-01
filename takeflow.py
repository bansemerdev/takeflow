# TakeFlow - Sistema de Gestão Audiovisual (Fase 3: Dashboard e Estruturas Avançadas)
from dados import carregar_projetos, salvar_projetos
from metricas import (
    classificar_projeto,
    calcular_faturamento,
    calcular_total_horas,
    calcular_valor_medio,
    somar_horas_avulsas,
    gerar_painel_indicadores,
    analisar_evolucao_temporal
)
from estruturas import FilaProducao, PilhaHistorico, ArvoreProjetos
from graficos import gerar_dashboard_graficos


def inicializar_estruturas(projetos):
    """Popula a Fila (FIFO) e a Árvore Binária de Busca (BST) a partir dos dados persistidos."""
    fila = FilaProducao()
    arvore = ArvoreProjetos()
    for p in projetos:
        arvore.inserir(p)
        if p.get("status") == "Em Fila":
            fila.enfileirar(p)
    return fila, arvore


def cadastrar_novo_projeto(projetos, fila, pilha, arvore):
    """Coleta dados via CLI, atualiza as estruturas, persiste em JSON e registra no histórico."""
    print("\n--- CADASTRO DE NOVO PROJETO ---")

    while True:
        nome = input("Nome do projeto: ").strip()
        if nome:
            break
        print("O nome do projeto não pode ficar vazio.")

    tipos_validos = ["curta", "longa-metragem", "documentário", "videoclipe", "série", "outro"]
    while True:
        tipo = input(f"Tipo ({', '.join(tipos_validos)}): ").strip().lower()
        if tipo in tipos_validos:
            break
        print("Tipo inválido. Escolha uma das opções listadas.")

    while True:
        try:
            horas = float(input("Horas trabalhadas: "))
            if horas > 0:
                break
            print("As horas devem ser maiores que zero.")
        except ValueError:
            print("Entrada inválida. Digite um número.")

    while True:
        try:
            valor = float(input("Valor recebido (R$): "))
            if valor > 0:
                break
            print("O valor deve ser maior que zero.")
        except ValueError:
            print("Entrada inválida. Digite um número.")

    while True:
        periodo = input("Período de referência (AAAA-MM, ex: 2026-12): ").strip()
        if len(periodo) == 7 and periodo[4] == "-" and periodo[:4].isdigit() and periodo[5:].isdigit():
            break
        print("Formato inválido. Use AAAA-MM (exemplo: 2026-12).")

    novo_projeto = {
        "nome": nome,
        "tipo": tipo,
        "horas": horas,
        "valor": valor,
        "periodo": periodo,
        "status": "Em Fila"
    }

    projetos.append(novo_projeto)
    fila.enfileirar(novo_projeto)
    arvore.inserir(novo_projeto)
    salvar_projetos(projetos)

    classificacao = classificar_projeto(valor)
    pilha.registrar_acao(f"Cadastro: '{nome}' (R$ {valor:.2f} | {periodo})")

    print(f"\n[OK] Projeto '{nome}' cadastrado ({classificacao}), salvo em JSON e enviado para a fila!")


def exibir_dashboard(projetos):
    """Exibe os KPIs consolidados e a evolução temporal com variação percentual."""
    if not projetos:
        print("\nNenhum projeto cadastrado.")
        return

    faturamento = calcular_faturamento(projetos)
    total_horas = calcular_total_horas(projetos)
    valor_medio = calcular_valor_medio(projetos)

    painel = gerar_painel_indicadores(
        faturamento,
        total_horas,
        valor_medio,
        produtora="TakeFlow Studios",
        responsavel="Theo",
        ambiente="Dashboard CLI + JSON"
    )

    print("\n" + "=" * 55)
    print("           DASHBOARD DE MÉTRICAS - TAKEFLOW")
    print("=" * 55)
    print(f"Total de Projetos: {len(projetos)}")
    print(f"Faturamento Acumulado: R$ {painel['faturamento_total']:.2f}")
    print(f"Total de Horas Trabalhadas: {painel['total_horas']:.1f}h")
    print(f"Ticket Médio por Projeto: R$ {painel['valor_medio_projeto']:.2f}")

    horas_conferidas = somar_horas_avulsas(*(p["horas"] for p in projetos))
    print(f"Conferência de Horas (*args): {horas_conferidas:.1f}h")

    print("\n--- Análise Temporal (Agrupamento & Variação %) ---")
    evolucao = analisar_evolucao_temporal(projetos)
    for item in evolucao:
        var = item["variacao_percentual"]
        var_str = "Base inicial" if var is None else f"{var:+.2f}%"
        print(f"Período {item['periodo']}: R$ {item['faturamento']:.2f}  |  Variação: {var_str}")


def gerenciar_fila_producao(projetos, fila, pilha):
    """Exibe a Fila (FIFO) e permite concluir o próximo projeto na ordem de chegada."""
    print("\n--- FILA DE PÓS-PRODUÇÃO (FIFO - collections.deque) ---")
    pendentes = fila.listar_pendentes()
    if not pendentes:
        print("A fila de produção está vazia no momento.")
        return

    for idx, p in enumerate(pendentes, start=1):
        print(f"{idx}. {p['nome']} ({p['tipo']} - {p['periodo']}) [Aguardando]")

    opcao = input("\nDeseja concluir o 1º projeto da fila agora? (s/n): ").strip().lower()
    if opcao == "s":
        concluido = fila.concluir_proximo()
        if concluido:
            concluido["status"] = "Concluído"
            salvar_projetos(projetos)
            pilha.registrar_acao(f"Concluído da fila: '{concluido['nome']}'")
            print(f"[OK] Projeto '{concluido['nome']}' finalizado e atualizado no JSON!")


def consultar_arvore_financeira(arvore):
    """Utiliza a Árvore Binária de Busca (BST) para listar projetos ordenados ou buscar por valor."""
    print("\n--- INDEXAÇÃO FINANCEIRA (ÁRVORE BINÁRIA DE BUSCA - BST) ---")
    ordenados = arvore.listar_ordenado()
    if not ordenados:
        print("Árvore vazia.")
        return

    print("Listagem em ordem crescente de valor (Percurso In-Order):")
    for p in ordenados:
        print(f" - R$ {p['valor']:8.2f} | {p['nome']} ({p['periodo']})")

    busca = input("\nDeseja buscar um projeto por valor exato (R$)? (Digite o valor ou Enter para voltar): ").strip()
    if busca:
        try:
            valor_alvo = float(busca)
            encontrado = arvore.buscar_por_valor(valor_alvo)
            if encontrado:
                print(f"[Encontrado em O(log n)] {encontrado['nome']} - Tipo: {encontrado['tipo']} - Período: {encontrado['periodo']}")
            else:
                print(f"Nenhum projeto com valor exato de R$ {valor_alvo:.2f}.")
        except ValueError:
            print("Valor inválido.")


def exibir_pilha_historico(pilha):
    """Exibe o histórico de ações recentes empilhadas (LIFO)."""
    print("\n--- HISTÓRICO DE OPERAÇÕES (PILHA LIFO) ---")
    acoes = pilha.listar_historico()
    if not acoes:
        print("Nenhuma operação registrada nesta sessão.")
        return

    for idx, acao in enumerate(acoes, start=1):
        marcador = " <- TOPO (Mais recente)" if idx == 1 else ""
        print(f"{idx}. {acao}{marcador}")


def main():
    projetos = carregar_projetos()
    fila, arvore = inicializar_estruturas(projetos)
    pilha = PilhaHistorico()
    pilha.registrar_acao(f"Sistema iniciado ({len(projetos)} projetos carregados do JSON)")

    while True:
        print("\n" + "=" * 55)
        print("        TAKEFLOW - MENU PRINCIPAL (FASE 3)")
        print("=" * 55)
        print("1. Exibir Dashboard de KPIs e Análise Temporal")
        print("2. Cadastrar Novo Projeto (Persistência JSON)")
        print("3. Gerenciar Fila de Produção (Fila FIFO - deque)")
        print("4. Consultar Ranking e Busca por Valor (Árvore Binária)")
        print("5. Ver Histórico de Ações Recentes (Pilha LIFO)")
        print("6. Gerar Gráficos do Dashboard (Matplotlib .png)")
        print("0. Sair")

        escolha = input("\nEscolha uma opção: ").strip()

        if escolha == "1":
            exibir_dashboard(projetos)
        elif escolha == "2":
            cadastrar_novo_projeto(projetos, fila, pilha, arvore)
        elif escolha == "3":
            gerenciar_fila_producao(projetos, fila, pilha)
        elif escolha == "4":
            consultar_arvore_financeira(arvore)
        elif escolha == "5":
            exibir_pilha_historico(pilha)
        elif escolha == "6":
            arquivos = gerar_dashboard_graficos(projetos)
            if arquivos:
                pilha.registrar_acao("Gráficos PNG gerados via Matplotlib")
                print("\n[OK] Visualizações geradas com sucesso na pasta do projeto:")
                for arq in arquivos:
                    print(f" - {arq}")
        elif escolha == "0":
            print("\nEncerrando TakeFlow. Dados salvos com segurança!")
            break
        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    main()