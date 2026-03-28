def is_valid(s):
    """
    Estratégia principal: Sempre que abrimos um bracket '(', '{', '[' jogamos ele na Pilha. E se for 
    um delimitador de fechamento, tentamos dar pop() na Pilha. A string tem sintaxe correta caso um bracket de 
    fechamento coincida direitinho ao par correspondente do bracket de abertura ejetado no momento (no topo).
    - Estrutura de dados adequada: Pilha (LIFO). Devido à natureza aninhada dos suportes matemáticos onde 'o último que abriu é o primeiro que deve fechar', o uso exclusivo de Pilha e dicionário de correspondências mapeia esse comportamento em exatidão.
    - Casos especiais: Fechamentos a mais (string inicia com fechamento: stack underflow); Aberturas a mais (terminamos a averiguação com itens sobrando no stack).
    
    Complexidade:
    - Tempo: O(N) - Varremos a string inteira adicionando/removendo na pilha em O(1) pra cada caractéres.
    - Memória: O(N) - Se a string só possuir '(', todos aberturas habitarão a memória sem fechar, atingindo alocação estrita ao tamanho da string.
    """
    pilha = []
    mapa = {')': '(', '}': '{', ']': '['}

    for c in s:
        if c in mapa:
            if not pilha or pilha.pop() != mapa[c]:
                return False
        else:
            pilha.append(c)

    return not pilha