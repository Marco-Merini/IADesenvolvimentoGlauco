# 📘 Relatório de Desenvolvimento – Estruturas de Dados I

**Aluno:** Marco Leone Merini

## 1. Ferramenta de IA Escolhida

- **Nome da ferramenta:** Gemini (Pro)
- **Como foi acessada:** A ferramenta foi utilizada por meio de integração com a IDE e também pela interface web para consultas adicionais.
- **Por que foi escolhida:** Foi escolhida por apresentar boa capacidade de explicação de algoritmos, geração de código em Python, criação de testes e análise de complexidade (tempo e memória).
- **Como foi utilizada na atividade:** A IA foi utilizada para:
  - Sugerir soluções e otimizações de algoritmos
  - Explicar conceitos de estruturas de dados
  - Gerar testes unitários
  - Revisar código e identificar possíveis melhorias

---

## 2. Desafios de Programação (12 Problemas)

Os problemas foram selecionados para revisar Arrays, Listas Encadeadas e Pilhas, conforme solicitado na atividade. A maioria possui nível fácil ou médio.

### 🔹 Arrays (5 Problemas)

**1. Best Time to Buy and Sell Stock (Fácil)**
- **Link:** https://leetcode.com/problems/best-time-to-buy-and-sell-stock/
- **Plataforma:** LeetCode
- **Estrutura:** Array
- **Resumo da solução:** Percorre o array armazenando o menor preço já visto e calcula o maior lucro possível.
- **Justificativa:** Arrays permitem percorrer dados sequenciais de forma eficiente.
- **Complexidade:** Tempo O(N) | Memória O(1)

**2. Contains Duplicate (Fácil)**
- **Link:** https://leetcode.com/problems/contains-duplicate/
- **Plataforma:** LeetCode
- **Estrutura:** Array + HashSet
- **Resumo da solução:** Verifica duplicatas usando um conjunto para armazenamento dos elementos já vistos.
- **Justificativa:** HashSet permite busca rápida e evita comparações desnecessárias.
- **Complexidade:** Tempo O(N) | Memória O(N)

**3. Maximum Subarray (Kadane) (Médio)**
- **Link:** https://leetcode.com/problems/maximum-subarray/
- **Plataforma:** LeetCode
- **Estrutura:** Array
- **Resumo da solução:** Utiliza o algoritmo de Kadane para manter a soma máxima local e global.
- **Justificativa:** O problema exige processamento sequencial do array.
- **Complexidade:** Tempo O(N) | Memória O(1)

**4. Product of Array Except Self (Médio)**
- **Link:** https://leetcode.com/problems/product-of-array-except-self/
- **Plataforma:** LeetCode
- **Estrutura:** Array
- **Resumo da solução:** Usa prefixos e sufixos para calcular o resultado sem divisão.
- **Justificativa:** Arrays permitem armazenar resultados parciais de forma eficiente.
- **Complexidade:** Tempo O(N) | Memória O(1) extra

**5. Two Sum (Fácil)**
- **Link:** https://leetcode.com/problems/two-sum/
- **Plataforma:** LeetCode
- **Estrutura:** Array + HashMap
- **Resumo da solução:** Utiliza mapa para encontrar o complemento do valor alvo em O(N).
- **Justificativa:** Reduz complexidade de O(N²) para O(N).
- **Complexidade:** Tempo O(N) | Memória O(N)

---

### 🔹 Listas Encadeadas (4 Problemas)

**6. Linked List Cycle (Fácil)**
- **Link:** https://leetcode.com/problems/linked-list-cycle/
- **Plataforma:** LeetCode
- **Estrutura:** Linked List
- **Resumo da solução:** Utiliza dois ponteiros (rápido e lento) para detectar ciclo.
- **Justificativa:** Abordagem eficiente em memória para listas encadeadas.
- **Complexidade:** Tempo O(N) | Memória O(1)

**7. Reorder List (Médio)**
- **Link:** https://leetcode.com/problems/reorder-list/
- **Plataforma:** LeetCode
- **Estrutura:** Linked List
- **Resumo da solução:** Encontra o meio, inverte a segunda metade e intercala os nós.
- **Justificativa:** Manipulação direta de ponteiros é ideal para listas encadeadas.
- **Complexidade:** Tempo O(N) | Memória O(1)

**8. Remove Nth Node From End (Médio)**
- **Link:** https://leetcode.com/problems/remove-nth-node-from-end-of-list/
- **Plataforma:** LeetCode
- **Estrutura:** Linked List
- **Resumo da solução:** Utiliza dois ponteiros com deslocamento fixo.
- **Justificativa:** Permite resolver em uma única passagem.
- **Complexidade:** Tempo O(N) | Memória O(1)

**9. Reverse Linked List (Fácil)**
- **Link:** https://leetcode.com/problems/reverse-linked-list/
- **Plataforma:** LeetCode
- **Estrutura:** Linked List
- **Resumo da solução:** Inverte os ponteiros da lista iterativamente.
- **Justificativa:** Problema clássico de manipulação estrutural.
- **Complexidade:** Tempo O(N) | Memória O(1)

---

### 🔹 Pilhas (3 Problemas)

**10. Daily Temperatures (Médio)**
- **Link:** https://leetcode.com/problems/daily-temperatures/
- **Plataforma:** LeetCode
- **Estrutura:** Stack
- **Resumo da solução:** Usa pilha monotônica para armazenar índices ainda não resolvidos.
- **Justificativa:** Pilha permite acesso ao último elemento relevante.
- **Complexidade:** Tempo O(N) | Memória O(N)

**11. Min Stack (Médio)**
- **Link:** https://leetcode.com/problems/min-stack/
- **Plataforma:** LeetCode
- **Estrutura:** Stack
- **Resumo da solução:** Mantém estrutura auxiliar para acessar o menor valor em O(1).
- **Justificativa:** Estende o comportamento da pilha tradicional.
- **Complexidade:** Tempo O(1) | Memória O(N)

**12. Valid Parentheses (Fácil)**
- **Link:** https://leetcode.com/problems/valid-parentheses/
- **Plataforma:** LeetCode
- **Estrutura:** Stack
- **Resumo da solução:** Empilha aberturas e valida fechamentos correspondentes.
- **Justificativa:** Pilhas são ideais para validação de estruturas balanceadas.
- **Complexidade:** Tempo O(N) | Memória O(N)

---

## 3. Como usei IA nesta atividade

A IA foi utilizada como apoio no desenvolvimento, principalmente para explicação de conceitos, revisão de código e geração de testes.

**Prompt 1**
- **Pergunta:** Técnica eficiente para resolver “Move Zeroes” in-place.
- **Motivo:** Otimizar performance.
- **Resposta:** Sugeriu o uso de dois ponteiros.
- **Aceito:** Sim, a lógica completa.
- **Correção:** Nenhuma estrutura precisou ser ajustada.

**Prompt 2**
- **Pergunta:** Gerar testes para `valid_parentheses`.
- **Motivo:** Acelerar criação de testes com edge cases (underflow).
- **Resposta:** Classe unittest pronta.
- **Aceito:** Estrutura geral aprovada.
- **Correção:** Ajuste apenas da importação do arquivo.

**Prompt 3**
- **Pergunta:** Como detectar ciclo em lista utilizando Set vs algorítmo de Floyd.
- **Motivo:** Escolher a melhor abordagem matemática.
- **Resposta:** Explicou o trade-off detalhado.
- **Aceito:** Escolhida a de Floyd devido ao O(1) de memória local.
- **Correção:** Nenhuma.

**Prompt 4**
- **Pergunta:** Erro no Kadane com array só de números negativos.
- **Motivo:** Encontrei um bug na implementação que zerava a soma.
- **Resposta:** Sugeriu corrigir inicialização.
- **Aceito:** O uso do atrelamento `nums[0]`.
- **Correção:** Precisei documentar manualmente os perigos dessa falha.

**Prompt 5**
- **Pergunta:** Gerar docstrings completas para a pasta Stacks.
- **Motivo:** Acelerar a documentação textual.
- **Resposta:** Forneceu as docstrings completas (conceito, estrutura, complexidade).
- **Aceito:** Estrutura geral de Markdown.
- **Correção:** Reduzi algumas das redundâncias do texto.

---

## 4. Reflexão sobre o uso da IA

A IA foi utilizada como ferramenta de apoio e aumentou significativamente a produtividade. No entanto, apresentou alguns problemas, como geração de código incompatível com o projeto original e respostas genéricas em alguns casos específicos do roteiro.

Foi necessário validar rigorosamente todas as respostas e adaptar as soluções e arquiteturas (como os unittests separados) conforme o contexto real do projeto, contendo as eventuais "alucinações" do Copiloto.

**Conclusão:**  
A IA não substitui o conhecimento técnico e a engenharia base, mas atua como uma ferramenta incrivelmente eficiente e veloz quando utilizada de forma crítica e devidamente supervisionada.