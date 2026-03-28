def max_profit(prices):
    """
    Estratégia principal: Manter registro do menor valor encontrado (menor preço da ação). 
    A cada elemento atual, calculamos qual seria o lucro se fôssemos vender agora (atual - menor preço)
    e atualizamos o lucro máximo. É basicamente explorar todos os mínimos locais.
    - Estrutura de dados adequada: Array/Variáveis simples. Utilizamos variáveis em vez de outras estruturas, pois não precisamos armazenar histórico, apenas o lucro e preço menor (apenas estado).
    - Casos especiais: Array vázio ou muito pequeno (resolvido por early return / inicializar no primeiro elemento), e arrays onde todos os valores descrescem consecutivamente (o lucro nesse caso será 0 - nenhum movimento lucrativo seria feito).
    
    Complexidade:
    - Tempo: O(N) - O array de preços é percorrido somente uma vez.
    - Memória: O(1) - Utilizamos apenas duas variáveis: `menor` e `lucro`.
    """
    if not prices: return 0
    menor = prices[0]
    lucro = 0

    for p in prices:
        if p < menor:
            menor = p
        lucro = max(lucro, p - menor)

    return lucro