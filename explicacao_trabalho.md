# Fundamentação Teórica: Trabalho Prático 1 (8-Puzzle com A*)

Este documento serve como material complementar para sua compreensão sobre o trabalho em si. Ele traduz a "matemática e computação" do projeto em conceitos simples para você dominar do que se trata este software e fundamentar seu domínio sobre o assunto.

---

## 1. O Problema do 8-Puzzle
O **8-Puzzle** é um quebra-cabeça clássico composto por um tabuleiro $3 \times 3$ com 8 peças numeradas (de 1 a 8) e um espaço vazio.
- **Objetivo:** A partir de uma configuração bagunçada qualquer do tabuleiro, você precisa alcançar o estado final ordenado `[1, 2, 3, 4, 5, 6, 7, 8, _]`.
- **Regras:** Você só pode mover uma peça deslizando-a para o espaço vazio (equivalente a mover o próprio espaço vazio para `Cima`, `Baixo`, `Esquerda` ou `Direita`).
- **O Desafio da I.A.:** Embora o tabuleiro seja minúsculo, existem exatos **$9! / 2 = 181.440$** estados ou arranjos solúveis diferentes. Avaliar todas as combinações aleatoriamente é inviável, por isso precisamos de algoritmos de busca num *Espaço de Estados*.

---

## 2. O Mecanismo Central: Algoritmo A* (A-Estrela)
O `A*` é indiscutivelmente o mais famoso algoritmo de busca de caminho (Pathfinding) e grafos. Ele é incrível porque une o melhor de dois mundos matemáticos usando a função de avaliação:

> **$$f(n) = g(n) + h(n)$$**

A beleza do A* reside no equilíbrio entre estas variáveis:
- **`g(n)` (Custo Real):** Representa o que *já gastamos* de energia para chegar no estado atual `n` a partir do início. No nosso jogo, o `g` é exatamente o **Número de Movimentos/Passos dados** na árvore.
- **`h(n)` (A Heurística):** Sendo a "inteligência cega", ela é uma **estimativa ou intuição matemática** de quantos passos `n` faltam até o objetivo. Sem o `h(n)`, o A* vira apenas força-bruta (Busca de Custo Uniforme).

O Segredo: O A* gerencia uma lista pendente (Fronteira ou Priority Queue) processando sempre e exclusivamente o Nó vivo que tem o **menor Custo Esperado `f(n)`**. O código sempre tenta seguir o menor esforço garantido do universo.

---

## 3. O Dilema Matemático: Admissibilidade da Heurística
Para que o A* possa **matematicamente garantir** encontrar absoluta certeza do "Caminho Mais Curto", a sua Heurística `h(n)` **tem obrigatoriamente que ser Admissível**.  

**O que é ser Admissível?**
Uma função é admissível se ela **nunca superestima** o custo real até o destino. Ou seja, ela é otimista. Ela pode dizer "Ah, faltam 3 passos" quando na verdade faltavam 4 ou 10 passos. 
- *Se ela mentir sobre estimar um custo barato:* O pior que acontece é o algoritmo expandir aquele caminho atoa. Ele perde tempo processando, mas corrige a rota e o caminho achado final continuará sendo o Ótimo.
- *Se ela superestimar (Dizer que falta 15 passos quando faltam só 2):* O Algoritmo vai ignorar a opção certa porque foi "assustado" pensando "Nossa, aquilo é muito caro pra mim, vou seguir por esse caminho subótimo de 9 passos!". Aqui perdemos a garantia de caminho ideal, mas ganhamos alta velocidade de resolução na busca (visto na abordagem turbinada "Não Admissível" do projeto).

---

## 4. O Comportamento Prático das 4 Abordagens Adotadas

A base deste trabalho requer a demonstração prática variando as inteligências do A*, uma contra as outras:

### I. Custo Uniforme (A Força Bruta Disfarçada)
- **Fórmula:** $$h(n) = 0$$
- **Acontecimento:** Ao zerar a intuição `h`, o nosso $f(n)$ vira apenas $g(n)$. O algoritmo passa a se chutar para "toda e qualquer direção no universo, de forma igual e em formato de onda concêntrica circular". Ele abre milhares de caixas simultaneamente. Ele sempre encontra o menor caminho, mas trava computadores dependendo da profundidade, enchendo a memória e torrando dezenas de segundos no 8-puzzle. Esgota RAM rapidamente.

### II. Heurística Não Admissível (O Caminho Sujo e Rápido)
- **Fórmula:** $h(n) \times Peso_{absurdo}$ *(Ex: vezes 3 ou 5).*
- **Acontecimento:** Superdimensionando o $h(n)$ do nó, ele passa a ignorar as regras. Ele engole a busca Custo Uniforme. É equivalente a um carro fazendo curvas por cima da calçada. O A* corre pelo tabuleiro apenas querendo resolver a equação no menor tempo sem nem pestanejar avaliando os braços vizinhos menores. Ele encontra a solução muito mais rápido visitando quase zero os vizinhos incorretos (apenas 10 nós visitados no seu código!), mas se a placa é complexa o jogador terá que fazer 45 giros no lugar de 18 giros originais necessários. 

### III. Heurística Admissível Simples: Peças Fora do Lugar (Misplaced Tiles)
- **Fórmula:** Contar literalmente quantos azulejos $v_{n}$ de (1...8) não batem de forma rígida com suas posições $v_{n\_destino}$ desejadas.
- **Acontecimento:** Para levar cada quadrado no seu lugar real da vida é exigido, em rigor de física, pular pelo menos **um (1) passo/quadrante**. Por isso se houverem 5 incorretos precisamos obrigatoriamente de $5$ pulos. É impossível fazer os 5 chegarem aos alvos fazendo APENAS um movimento para consertá-los todos que isso quebra a lógica do espaço. Ao garantir teoricamente que exigem MÍNIMO de `N` passos na matemática, o cálculo de peças fora de lugar NUNCA vai superestimar o percurso necessário do cenário e será matematicamente aprovada como "Admissível". Acelerando moderadamente o Custo Uniforme.

### IV. Heurística Admissível Precisa: Distância de Manhattan (A Maestria)
- **Fórmula:** $\sum (\lvert X_{atual} - X_{alvo} \rvert + \lvert Y_{atual} - Y_{alvo} \rvert)$
- **Acontecimento:** Esse algoritmo avalia cada peça como se ela transitasse sem barreiras na matriz e extrai a distância linear entre as colunas e as fileiras isoladas da origem.
- O bloco de número 7 está na primeira linha, mas precisa estar na última. A distância em Y é estritamente no mínima = 2 pulos, mesmo se não hover obstáculos. Aplicar a Distância Manhattan traz um grau absurdo de informação geométrica extra. Ela é colossalmente super-informada sobre custos futuros sem nunca conseguir dar "Over-Costing" violando a admissibilidade. O A* faz mágica: elimina milhares de ramificações do `Misplaced tiles` da fronteira, rodando rápido, com precisão cirúrgica de menor caminho. É o pico de Otimização atingido neste projeto escolar.
