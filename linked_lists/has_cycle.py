def has_cycle(head):
    """
    Estratégia principal: Utilizar dois ponteiros, um Tartaruga (lento) que anda 1 nó por vez e uma 
    Lebre (rápido) que anda 2 nós por vez (Algoritmo de Floyd ou Floyd's Tortoise and Hare). Se 
    houver um ciclo, a Lebre eventualmente dará "uma volta" e alcançará a Tartaruga.
    - Estrutura de dados adequada: O ideal para identificar ciclos numa Lista Encadeada (Linked List) com O(1) de espaço auxiliar é utilizar navegação de ponteiros, pois isso evita a criação de um Set para guardar nós visitados.
    - Casos especiais: Lista vazia ou lista com apenas 1 elemento (sem apontar para si) causam condição de parada segura pois a Lebre atingirá `None` rapidamente.
    
    Complexidade:
    - Tempo: O(N) - Onde N é o número de nós, no pior caso a Lebre dará uma "volta a mais" no anel antes do encontro.
    - Memória: O(1) - Nenhum espaço a mais é criado em função do tamanho dos dados, registrando apenas 2 referências alocadas.
    """
    lento = head
    rapido = head

    while rapido and rapido.next:
        lento = lento.next
        rapido = rapido.next.next
        if lento == rapido:
            return True

    return False