class MinStack:
    """
    Estratégia principal: Manter duas pilhas atuando nos bastidores. A primeira guarda os valores regulares (Pilha Base) e a 
    segunda atua sincronizada salvando e empilhando apenas qual é o 'Mínimo Atual' ao inserirmos esse par. Ao sofrer 'pop', ambas ejetam o topo.
    - Estrutura de dados adequada: Multiplas Pilhas (Stack Base + Stack de Minimos). Permite recuperar o menor valor sem pesquisar todos os elementos, mantendo constante.
    - Casos especiais: O 'top', 'pop', 'getMin' numa pilha vazia daria erro normal. Adicionou-se proteção basilar para esses métodos lidarem com retorno `None` no underflow.
    
    Complexidade:
    - Tempo: O(1) - Todas operações `push`, `pop`, `top` e `getMin` demoram tempo constante para serem computadas nas extremidades.
    - Memória: O(N) - No pior/melhor cenário, são alocados no máximo 2 vetores de N posições (um valor normal, um valor mínimo histórico amarrado nele).
    """
    def __init__(self):
        self.stack = []
        self.min_stack = []

    def push(self, val):
        self.stack.append(val)
        if not self.min_stack or val <= self.min_stack[-1]:
            self.min_stack.append(val)

    def pop(self):
        if not self.stack: return None
        if self.stack[-1] == self.min_stack[-1]:
            self.min_stack.pop()
        return self.stack.pop()

    def top(self):
        if not self.stack: return None
        return self.stack[-1]

    def getMin(self):
        if not self.min_stack: return None
        return self.min_stack[-1]