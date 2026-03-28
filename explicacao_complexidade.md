# Complexidade do Algoritmo Two Sum

O código analisado implementa a solução otimizada para o clássico problema "Two Sum" (Soma de Dois) utilizando um Hash Map (neste caso, o dicionário `mapa` em Python).

## Código de Referência: `arrays/two_sum.py`
```python
def two_sum(nums, target):
    mapa = {}
    for i, num in enumerate(nums):
        complemento = target - num
        if complemento in mapa:
            return [mapa[complemento], i]
        mapa[num] = i
```

---

## ⏱ Complexidade de Tempo: O(n)
A complexidade de tempo (tempo de execução) é **O(n)**, linear, onde `n` é a quantidade de elementos na lista `nums`.

**Motivo:**
1. O algoritmo percorre a lista de números apenas uma vez através do laço `for i, num in enumerate(nums):`.
2. Em cada iteração do laço, as seguintes operações são realizadas:
   * **Cálculo de subtração:** `complemento = target - num` apresenta complexidade **O(1)**.
   * **Busca no hash map:** A verificação `if complemento in mapa:` (busca em um dicionário em Python) possui tempo de execução médio constante de **O(1)**.
   * **Inserção no hash map:** Adicionar um par chave-valor `mapa[num] = i` possui tempo de execução médio contante de **O(1)**.
3. Como todas as operações dentro do laço demoram tempo constante O(1) e o laço executa no máximo `n` vezes, o tempo máximo total gasto cresce proporcionalmente a `n`.

---

## 💾 Complexidade de Espaço: O(n)
A complexidade de espaço (uso extra de memória) também é **O(n)**, linear, onde `n` é a quantidade de elementos na lista `nums`.

**Motivo:**
1. O algoritmo faz uso de uma estrutura de dados de apoio para guardar os números que já foram visitados: o dicionário `mapa`.
2. No pior dos casos (por exemplo, se o par que soma o alvo `target` forem os dois últimos elementos da lista, ou se a solução sequer existir), o dicionário armazenará praticamente todos os `n` elementos originais da lista.
3. Portanto, a alocação de memória do dicionário crescerá linearmente conforme a coleção de entrada aumenta em tamanho.
