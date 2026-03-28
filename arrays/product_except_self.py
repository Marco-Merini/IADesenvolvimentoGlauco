def product_except_self(nums):
    """
    Estratégia principal: Calcular produtos prefixados e sufixados em passagens separadas ou simultâneas,
    alocando o resultado multiplicativo no array de resposta sem usar a operação de divisão.
    - Estrutura de dados adequada: Array/Lista auxiliar. Ideal para armazenar resultados cumulativos (prefix e suffix).
    - Casos especiais: Presença de zeros no array. O algoritmo com prefix/suffix contorna o erro de divisão por zero 
      que ocorreria naturalmente na abordagem matemática ingênua.
    
    Complexidade:
    - Tempo: O(N) - São feitas duas passagens lineares sobre o array (uma da esquerda para direita, outra da direita para esquerda).
    - Memória: O(1) auxiliar (ou O(N) incluindo o array de saída) - O problema na plataforma estabelece que o array final não conta como espaço extra.
    """
    res = [1] * len(nums)
    prefix = 1
    for i in range(len(nums)):
        res[i] = prefix
        prefix *= nums[i]
        
    postfix = 1
    for i in range(len(nums) - 1, -1, -1):
        res[i] *= postfix
        postfix *= nums[i]
        
    return res
