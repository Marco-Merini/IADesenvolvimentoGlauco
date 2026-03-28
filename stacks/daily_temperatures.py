def daily_temperatures(temps):
    """
    Estratégia principal: Utilizar uma Pilha Monotônica (Monotonic Stack) decrescente. Armazenamos na pilha 
    os índices das temperaturas. Se a temperatura do dia atual for maior que a do índice no topo da pilha, 
    achamos um dia mais quente do que os pendentes, logo tiramos (pop) o índice anterior e calculamos a distância entre dias.
    - Estrutura de dados adequada: Pilha (Stack). Permite que os dias que não acharam um pico correspondente sejam suspensos e engatilhados pra verificação no momento que de fato encontremos um pico "universal" superior sem utilizar dois loops (O(n^2)).
    - Casos especiais: Dias continuamente frios ficarão "presos" na pilha para sempre. Porém a array `res` (preenchida com zero) garante que quem sobrou tem como default a resposta real nula sem dar bugs.
    
    Complexidade:
    - Tempo: O(N) - Cada índice é empilhado e desempilhado no máximo uma vez, tornando o tempo linearmente amortizado.
    - Memória: O(N) - A pilha auxiliar guardará até N dias caso estejam em ordem progressivamente fria.
    """
    res = [0] * len(temps)
    pilha = []

    for i, t in enumerate(temps):
        while pilha and t > temps[pilha[-1]]:
            idx = pilha.pop()
            res[idx] = i - idx
        pilha.append(i)

    return res