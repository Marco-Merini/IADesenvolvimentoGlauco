def max_subarray(nums):
    """
    Estratégia principal: O Algoritmo de Kadane! Percorremos o vetor avaliando a contribuição de 
    cada elemento no soma até ali. Se a soma que trago torna-se desfavorável ao incluir o elemento atual 
    (ou seja, o elemento em si é MAIOR que tudo acumulado com ele), eu 'recorto/reseto' e adoto somente o valor dele como novo inicio.
    - Estrutura de dados adequada: Variáveis simples (não necessita de arrays auxiliares ou recursões profundas).
    - Casos especiais: Array contento apenas números negativos — a estrutura de descarte irá forçando obter sempre o "menor dos piores" (o número negativo mais próximo a zero).
    
    Complexidade:
    - Tempo: O(N) - Precisamos iterar todos os números exatamente uma vez para computar a soma sub-linear.
    - Memória: O(1) - Registrado unicamente utilizando as variáveis de `atual` e `maximo`.
    """
    if not nums: return 0
    atual = nums[0]
    maximo = nums[0]

    for n in nums[1:]:
        atual = max(n, atual + n)
        maximo = max(maximo, atual)

    return maximo