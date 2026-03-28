from utils import ListNode

def remove_nth_from_end(head, n):
    """
    Estratégia principal: Utilizar técnica de "Dois Ponteiros (Rápido e Lento)" em uma única passagem pela 
    corrente. Avançamos o ponteiro Rápido `n` passos no decorrer da lista antes. Em seguida avançamos 
    ambos ao mesmo ritmo. Quando o Rápido bater no fim (None), o Lento estará estritamente sobre 
    o nó antecessor do enésimo de trás pra frente!
    - Estrutura de dados adequada: O uso dos ponteiros gêmeos na Linked List previne contagem iterada de nós com listas longas (2 loops). Adotamos também um nó de origem (Dummy node) para estabilizar no caso onde retiramos a 1º peça ("cabeça").
    - Casos especiais: Remover o único elemento disponível; Remover a própria cabeça da lista. Nestes casos o nó Dummy garantirá acesso correto pela cauda preservada ou retorno None genuíno.
    
    Complexidade:
    - Tempo: O(N) - É processado tudo numa só única travessia da lista.
    - Memória: O(1) - Alocamos apenas as estruturas auxiliares Lenta e Rapida sem salvar os valores internamente.
    """
    dummy = ListNode(0, head)
    lento = dummy
    rapido = dummy

    for _ in range(n + 1):
        rapido = rapido.next

    while rapido:
        lento = lento.next
        rapido = rapido.next

    lento.next = lento.next.next
    return dummy.next