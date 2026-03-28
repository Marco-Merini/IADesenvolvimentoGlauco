from utils import ListNode

def reverse_list(head):
    """
    Estratégia principal: Iterar sobre a lista mudando o sentido das "setas" (próximo elemento). 
    Salvamos o nó seguinte (`prox`), apontamos o nó atual para o anterior (`prev`) e avançamos os ponteiros.
    - Estrutura de dados adequada: O uso exclusivo de ponteiros permite manipulação direta da Linked List "in-place", sem precisarmos copiar todos os nós numa pilha para reverter.
    - Casos especiais: Lista completamente vazia ou com 1 só elemento serão ignorados ou resolvidos no primeiro ciclo do while e retornarão o `prev` correspondente sem levantar exceções nulas.
    
    Complexidade:
    - Tempo: O(N) - Visitamos estritamente cada nó da encadeada apenas uma vez.
    - Memória: O(1) - Mantemos unicamente os ponteiros prev, atual e prox simultaneamente na memória.
    """
    prev = None
    atual = head

    while atual:
        prox = atual.next
        atual.next = prev
        prev = atual
        atual = prox

    return prev