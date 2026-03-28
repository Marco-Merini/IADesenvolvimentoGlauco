def contains_duplicate(nums):
    """
    Estratégia principal: Converter o array em um Set (conjunto), visto que Set remove duplicatas automaticamente 
    durante sua construção inicial. Comparamos o tamanho do vetor original com o novo conjunto e caso sejam 
    diferentes, concluímos que removemos duplicadas (logo, contém duplicatas).
    - Estrutura de dados adequada: Set (Hash Set). O set nos permite pesquisar elementos ou preenchê-los de
      maneira constante (O(1)), garantindo os unicos.
    - Casos especiais: O array base estando vazio, possuindo zero ou apenas 1 elemento, não existirá colisão.
    
    Complexidade:
    - Tempo: O(N) - Transformar um `list` num `set` executa em Python num tempo linear pois insere N itens na tabela Hash.
    - Memória: O(N) - O novo set, preenchido, precisará suportar até N elementos distintos na memória, utilizando cópia de espaço O(N).
    """
    return len(nums) != len(set(nums))