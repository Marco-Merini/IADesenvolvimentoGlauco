def two_sum(nums, target):
    """
    Estratégia principal: Ao invés de usar loops encaixados, lemos o vetor e calculamos qual complemento 
    (Target - numero_da_vez) faltaria para chegarmos ao alvo. Se isso estiver gravado num Hash Map, retornamos rápido!
    - Estrutura de dados adequada: Hash Map (dicionário python), pois ele realiza buscas e inserções simultâneas
      em tempo médio muito eficiente - ao contrário de percorrer listas com `in`.
    - Casos especiais: O array deve possuir pares que matematicamente garantam gerar o alvo final. Arrays com negativos
      não alteram a busca correta pois a chave calculada `target - num` abarca sinal em sua resolução sem atritos.
    
    Complexidade:
    - Tempo: O(N) - Iteramos o conjunto `nums`, e as operações de dicionário operam próximas em custo constante.
    - Memória: O(N) - Criamos um novo índice que retém chave/valor pareados de todos testados para as piores colisões de cache e buscas não encontradas cedo.
    """
    mapa = {}
    for i, num in enumerate(nums):
        complemento = target - num
        if complemento in mapa:
            return [mapa[complemento], i]
        mapa[num] = i