from utils import ListNode

def reorder_list(head):
    """
    Estratégia principal: Dividir o problema em três partes:
    1. Encontrar o meio da lista usando 2 Ponteiros (Rápido e Lento).
    2. Reverter a segunda metade da lista in-place.
    3. Mesclar as duas metades alternando os nós.
    - Estrutura de dados adequada: Linked List utilizando Dois Ponteiros. Operar modificando as referências 'next' 
      nos economiza a conversão da lista em array (O(N) espaço).
    - Casos especiais: Listas com menos de 3 nós voltam instantaneamente sem precisar misturar, prevenindo loops.
    
    Complexidade:
    - Tempo: O(N) - Percorremos a lista completa dividida em fases lineares de N/2.
    - Memória: O(1) - Realizamos a reversão e mesclagem rearranjando os links (in-place) sem criar novos nós.
    """
    if not head or not head.next or not head.next.next:
        return
        
    # 1. Achar o meio
    lento, rapido = head, head.next
    while rapido and rapido.next:
        lento = lento.next
        rapido = rapido.next.next
        
    # 2. Reverter metade final
    segunda = lento.next
    lento.next = None
    prev = None
    while segunda:
        tmp = segunda.next
        segunda.next = prev
        prev = segunda
        segunda = tmp
        
    # 3. Mesclar as metades
    primeira, segunda = head, prev
    while segunda:
        tmp1, tmp2 = primeira.next, segunda.next
        primeira.next = segunda
        segunda.next = tmp1
        primeira = tmp1
        segunda = tmp2
