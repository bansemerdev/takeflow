from collections import deque


class FilaProducao:
    """
    Estrutura de Fila (FIFO - First In, First Out) utilizando collections.deque.
    Gerencia a ordem de pós-produção/entrega dos projetos pendentes.
    """

    def __init__(self):
        self.fila = deque()

    def enfileirar(self, projeto):
        """
        Adiciona um projeto ao final da fila de produção.
        Complexidade de Tempo: O(1) | Complexidade de Espaço: O(1)
        """
        self.fila.append(projeto)

    def concluir_proximo(self):
        """
        Remove e retorna o projeto mais antigo da fila (primeiro a entrar).
        Complexidade de Tempo: O(1) | Complexidade de Espaço: O(1)
        """
        if self.esta_vazia():
            return None
        return self.fila.popleft()

    def esta_vazia(self):
        """
        Verifica se não há projetos aguardando na fila.
        Complexidade de Tempo: O(1)
        """
        return len(self.fila) == 0

    def listar_pendentes(self):
        """
        Retorna uma lista com os projetos atualmente na fila.
        Complexidade de Tempo: O(n) | Complexidade de Espaço: O(n)
        """
        return list(self.fila)


class PilhaHistorico:
    """
    Estrutura de Pilha (LIFO - Last In, First Out) utilizando list.
    Armazena o histórico recente de operações realizadas no sistema.
    """

    def __init__(self):
        self.pilha = []

    def registrar_acao(self, descricao):
        """
        Empilha uma nova ação realizada no topo do histórico.
        Complexidade de Tempo: O(1) amortizado | Complexidade de Espaço: O(1)
        """
        self.pilha.append(descricao)

    def desfazer_ultima(self):
        """
        Remove e retorna a última ação registrada no topo da pilha.
        Complexidade de Tempo: O(1) | Complexidade de Espaço: O(1)
        """
        if not self.pilha:
            return None
        return self.pilha.pop()

    def ver_topo(self):
        """
        Consulta a ação mais recente sem removê-la da pilha.
        Complexidade de Tempo: O(1)
        """
        if not self.pilha:
            return None
        return self.pilha[-1]

    def listar_historico(self):
        """
        Retorna as ações do topo para a base (mais recente primeiro).
        Complexidade de Tempo: O(n) | Complexidade de Espaço: O(n)
        """
        return list(reversed(self.pilha))


class NoProjeto:
    """Nó de uma Árvore Binária de Busca indexado pelo valor do projeto."""

    def __init__(self, projeto):
        self.projeto = projeto
        self.esquerda = None
        self.direita = None


class ArvoreProjetos:
    """
    Árvore Binária de Busca (BST) para indexação e consulta rápida de projetos por valor (R$).
    """

    def __init__(self):
        self.raiz = None

    def inserir(self, projeto):
        """
        Insere um projeto na árvore mantendo a propriedade da BST.
        Complexidade de Tempo: O(log n) no caso médio; O(n) no pior caso (árvore degenerada).
        """
        if self.raiz is None:
            self.raiz = NoProjeto(projeto)
        else:
            self._inserir_recursivo(self.raiz, projeto)

    def _inserir_recursivo(self, no_atual, projeto):
        if projeto["valor"] < no_atual.projeto["valor"]:
            if no_atual.esquerda is None:
                no_atual.esquerda = NoProjeto(projeto)
            else:
                self._inserir_recursivo(no_atual.esquerda, projeto)
        else:
            if no_atual.direita is None:
                no_atual.direita = NoProjeto(projeto)
            else:
                self._inserir_recursivo(no_atual.direita, projeto)

    def buscar_por_valor(self, valor):
        """
        Busca um projeto pelo valor exato em R$.
        Complexidade de Tempo: O(log n) no caso médio; O(n) no pior caso.
        """
        return self._buscar_recursivo(self.raiz, valor)

    def _buscar_recursivo(self, no_atual, valor):
        if no_atual is None:
            return None
        if valor == no_atual.projeto["valor"]:
            return no_atual.projeto
        elif valor < no_atual.projeto["valor"]:
            return self._buscar_recursivo(no_atual.esquerda, valor)
        else:
            return self._buscar_recursivo(no_atual.direita, valor)

    def listar_ordenado(self):
        """
        Percurso em-ordem (In-Order: Esquerda -> Raiz -> Direita).
        Retorna todos os projetos ordenados do menor para o maior valor.
        Complexidade de Tempo: O(n) | Complexidade de Espaço: O(n)
        """
        resultado = []
        self._in_order(self.raiz, resultado)
        return resultado

    def _in_order(self, no_atual, resultado):
        if no_atual is not None:
            self._in_order(no_atual.esquerda, resultado)
            resultado.append(no_atual.projeto)
            self._in_order(no_atual.direita, resultado)