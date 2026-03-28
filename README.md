# Relatório de Desenvolvimento - Estruturas de Dados I
**Aluno:** Marco Leone Merini

## 1. Ferramenta de IA Escolhida
**Nome da ferramenta:** Gemini (Pro)
**Como foi acessada:** Acesso via integração transparente na IDE como assistente principal e também via interface Web para perguntas e depuração paralela.
**Por que foi escolhida:** Porque apresenta excelentes capacidades de explicação profunda para algoritmos engolados em problemas clássicos (LeetCode) e forte aderência nas otimizações da linguagem Python (foco no projeto), gerando comentários de complexidade sem "hallucinations" sintáticos.
**Referenciais:** Não houve leitura de tutoriais de uso da IA em si por já dominar a interface base de prompt, contudo o uso como suporte da IDE auxiliou bastante para reescrever as Docstrings, gerar Boilerplate dos Unittests velozmente, e inspecionar tempo e espaço da memória. 

## 2. Desafios de Programação (12 Problemas)
*(Todos os problemas escolhidos cobrem as Estruturas propostas visando algoritmos que de fato exijam esses módulos de comportamento. A maioria está na camada de Fácil-Médio em sites como LeetCode).*

### Arrays (5 Problemas)
1. **Best Time to Buy and Sell Stock (Fácil)** - [Link](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)
   * Adequação: Ideal para abordar Arrays unidimensionais, manipulando o estado do lucro numa travessia linear rastreada.
2. **Contains Duplicate (Fácil)** - [Link](https://leetcode.com/problems/contains-duplicate/)
   * Adequação: Conversão rápida aproveitando Arrays para derivar sets (Tabelas de Espalhamento / Hashsets subjacentes).
3. **Maximum Subarray | Algoritmo de Kadane (Médio)** - [Link](https://leetcode.com/problems/maximum-subarray/)
   * Adequação: Força um processamento profundo com array, acumulando o crescimento da casa contínua. 
4. **Product of Array Except Self (Médio)** - [Link](https://leetcode.com/problems/product-of-array-except-self/)
   * Adequação: Calcula pre-fixados e sufixados no Array resultando em O(N) sem usar a operação matemática de divisão.
5. **Two Sum (Fácil)** - [Link](https://leetcode.com/problems/two-sum/)
   * Adequação: Problema mestre que comprova como Arrays em O(N^2) ficam otimizados ao usarmos uma tabela auxiliar O(N).

### Listas Encadeadas (Linked Lists) (4 Problemas)
6. **Linked List Cycle (Fácil)** - [Link](https://leetcode.com/problems/linked-list-cycle/)
   * Adequação: Treina a navegação rítmica na estrutura com o ciclo Tartaruga e Lebre pra achar o rastro O(1) Memory.
7. **Reorder List (Médio)** - [Link](https://leetcode.com/problems/reorder-list/)
   * Adequação: Utiliza 3 etapas vitais de ponteiros na mesma questão: Encontrar o meio, Reverter elos "next" e Mesclar de forma alternada.
8. **Remove Nth Node From End of List (Médio)** - [Link](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)
   * Adequação: Utilização engenhosa dos links num sentido que força a travessia com distância atrasada entre dois viajantes.
9. **Reverse Linked List (Fácil)** - [Link](https://leetcode.com/problems/reverse-linked-list/)
   * Adequação: Questão mecânica onde a espinha dorsal de encadeamento é 100% invertida por variáveis transitórias sem perdas.

### Pilhas (Stacks) (3 Problemas)
10. **Daily Temperatures (Médio)** - [Link](https://leetcode.com/problems/daily-temperatures/)
    * Adequação: Pilha Monotônica! Suspensão de processamento enquanto novos dados da vida real (temps mais altas) não despontam.
11. **Min Stack (Médio)** - [Link](https://leetcode.com/problems/min-stack/)
    * Adequação: Entendimento e extensão sistêmica de uma Pilha LIFO pura para espelhar um comportamento mínimo sincrônico. 
12. **Valid Parentheses (Fácil)** - [Link](https://leetcode.com/problems/valid-parentheses/)
    * Adequação: A regra áurea (o último que entra é o primeiro com quem lido agora), provando a perfeição na natureza das Pilhas para pares.

---

## 3. Como usei a IA nesta atividade

A IA atuou diretamente no brainstorming arquitetural, em apontamentos e na fabricação dos Casos Testes. Abaixo os mapeamentos (Prompts).

**Prompt 1** - *"Qual a técnica certa em Python para o problema 'Move Zeroes' in-place? Como fazer sem criar lista auxiliar no tempo mais rápido possível na memória?"*
- **Por que perguntou:** Pra saber se havia um hack de python melhor do que simplesmente fazer remove() e append() em loop (o que é problemático na perfomance).
- **A IA respondeu:** Explicou profundamente o design "Two Pointers" e devolveu o script trocando referências sequenciais pela reatribuição `a, b = b, a`. 
- **O que foi aceito:** Toda a lógica de comutação in-place que era N=1 de complexidade com sucesso.
- **Correções necessárias:** Nenhuma correção de estrutura sintática, o caso foi entregue 100% adequado.

**Prompt 2** - *"Escreva uma classe usando python unittest para a função valid_parentheses contendo pelo menos cinco testes. Tente focar casos-base e strings quebradas ao limite como ( { ou chaves a mais "*
- **Por que perguntou:** Acelerar e unificar o rigor de qualidade cobrindo casos de *stack underflow* em que o código costuma falhar se construído as pressas.
- **A IA respondeu:** Respondeu o esqueleto TestCase do Unit test já contendo `test_nested`, `test_incomplete` e chamando `.assertTrue`.
- **O que foi aceito:** O boilerplate gerado com os 5 *corner-cases* prontos do parênteses.
- **Correções necessárias:** Ajustar do import inferido do Leetcode direto pelo nome do arquivo gerado local que é `valid_parentheses.py`.

**Prompt 3** - *"Sobre as listas encadeadas, o 'has_cycle' só funciona se eu utilizar a técnica do Floyd Hare and Tortoise? Tem como fazer verificando o Set, certo? O que impacta?"*
- **Por que prentugou:** Para escolher inteligentemente o que preencher na Estratégia dos comentários (Se a estrutura em Set ou a Lógica crua em memória).
- **A IA respondeu:** Afirmou que usar o Set é possível. A Complexidade cai bem no entendimento, entretanto a Complexidade de Memória escalaria para O(N) devido o tamanho da Hash pra cada instância, vs O(1) do Floyd.
- **O que foi aceito:** O direcionamento da resposta pra que eu optasse unicamente pelos ponteiros Fast/Slow no relatório e script final.
- **Correções necessárias:** Nenhuma.

**Prompt 4** - *"Ajusta esse código pra mim por favor: [Código do Kadane]. Quando os números são todos negativos, ex: [-3, -5, -2, -1], meu lucro fica em '0' ignorando os sinais prejudiciais."*
- **Por que perguntou:** A variável do meu for-loop, ao se equiparar com `0` ao instanciar, quebrava o array não deixando processar que `-1` é o menor-pior cenário de fato.
- **A IA respondeu:** Avisou que, no algorítmo padrão, colocar o sum "0" cria teto fantasma. Alterou instruindo amarrar em `nums[0]`.
- **O que foi aceito:** Iniciar os controladores exatamente no index(0) e rodar o iterador a partir de `nums[1:]` (Slice).
- **Correções necessárias:** Tive que escrever manualmente dentro da documentação depois do remendo essa periculosidade, pois a IA focou em só consertar o cód..

**Prompt 5** - *"Por favor, preencha para todas as funções dos arquivos da pasta Stacks a Docstring apontando 1) O design, 2) Estruturas, 3) Edge Cases, 4) Notações de Tempo e Variáveis Espaciais (Big-O)".*
- **Por que perguntou:** Para delegar o trabalho "massante" e robotizado depois da aprovação e confecção pessoal da escrita do código núcleo. 
- **A IA respondeu:** Retornou todos os resumos longos técnicos para as cabeçalhos dos metódos de validação de temperaturas diárias, entre outros. 
- **O que foi aceito:** As formatações estruturais em Markdown que foram geradas pra encaixar no formato final de documentação do arquivo.
- **Correções necessárias:** A IA foi muito reduntante na área dos pilares de Min Stack, sendo bastante superficial quanto a criação interna em si, me forçando a ir cortando sentenças pra deixar coesivo pra revisão de aula e "direto ao ponto".

### Ponto de Reflexão: Erros e Decisões
Sendo o "Copiloto", a IA errou sutilmente na parte que inventava "getters" na modelagem dos Testes de Listas Encadeadas (inventando funções como `head.getValue()` que não pertenciam a `utils.py`), precisando ser severamente contida. A complexidade do raciocínio se demonstrou incrivelmente válida para extrair "por-quês" das alocações que passavam batido na cabeça. Foi superficial tentar entregar resoluções diretas de problema ignorando os meus setups antigos base. Por conta disso precisou partir **da minha gerência** a decisão de forçar separar os `.py` para testes localizados ao invés de aceitar seus apêndices apressados. Em essencia, uma ferramenta que poupa horas desde que controlada pela régua técnica de projeto correta.