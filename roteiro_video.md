# Roteiro para o Vídeo de Apresentação (Trabalho Prático 1)

Este roteiro contém tudo o que você precisa falar e mostrar na tela durante o seu vídeo (com base nos 5 itens exigidos no PDF). Utilize-o como guia enquanto compartilha a tela mostrando os trechos de código do projeto.

---

### Introdução (0:00 - 0:30)
*Mostre a tela do terminal ou do editor de código inicial.*
**Fala:** "Olá, professora. Eu sou [Seu Nome], e este é o vídeo de apresentação do Trabalho Prático 1 de Sistemas Inteligentes. A proposta foi implementar o algoritmo A* para solucionar o 8-Puzzle utilizando quatro abordagens de heurística. O código foi desenvolvido em Python estruturado em módulos."

---

### Item 1: Funções Principais e Relação com A* (0:30 - 2:00)
*Abra o arquivo `puzzle8.py` e depois o `search.py`.*
**Fala:** 
- "Nossa implementação principal está dividida para separar a lógica do jogo da lógica de busca. No arquivo `puzzle8.py`, escolhemos representar os estados do tabuleiro como simples Tuplas de 9 números inteiros."
- "A função `get_successors()` é o mecanismo de transição. Ela localiza a posição vazia (0) e retorna uma lista de movimentos gerando os novos estados válidos do tabuleiro, limitados aos limites de 3x3 do puzzle."
- "No arquivo `search.py` temos nossa classe `Node` base para a busca. O algoritmo faz uso dos custos `g` (deslocamento) e `h` (heurística fornecida por parâmetro) para estruturar o custo total `f = g + h` da Prioridade do A*."

---

### Item 2: Gerenciamento da Fronteira (2:00 - 3:30)
*Destaque o código do `while frontier:` no arquivo `search.py`, especialmente as verificações de `if`.*
**Fala:** 
- "Para gerenciar a fronteira, o `heapq` do Python mantém nossa estrutura ordenada pelo menor custo de forma eficiente via Priority Queue. No entanto, o `heapq` raiz tem complexidade pesada para atualizar nós existentes."
- "Quais verificações são feitas antes de adicionar? *(Destaque as três)*: 
  1) Primeira verificação: se o estado sucessor já existe na nossa lista de fechados/adicionados (`explored` configurado via set em Python), evitamos adicioná-lo totalmente para não reabrir ciclos e poupar memória.
  2) Nós usamos um Dicionário auxiliar `frontier_dict` que mapeia estados para a fronteira em complexidade O(1). 
  3) Quando geramos um passo para um nó que já está agendado na fronteira, verificamos se o nosso novo caminho `g` tem um custo *menor*. Só então inserimos ele no `heapq`."

---

### Item 3: Descrição e Comparação das Heurísticas (3:30 - 5:30)
*Abra o arquivo `heuristics.py`.*
**Fala:** 
- "Para as heurísticas, seguimos 4 abordagens isoladas. Uma de Custo Uniforme cega (`h=0`), e as outras três focadas nas exigências:"
- **Admissível Simples (`h3_misplaced_tiles`)**: "A precisão dela é modesta, com faixa de valores apenas de 0 a 8. Ela avalia as posições incorretas. Ela ajuda a evitar ramificações bizarras, mas é limitada, pois duas peças distantes e vizinhas marcam o mesmo 'erro' de 1 unidade."
- **Admissível Precisa (`h4_manhattan_distance`)**: "Super precisa. Em um de nossos casos médios, achamos solução em um caso subindo para duas dúzias de 'h'. Ela avalia distâncias verticais e horizontais isoladas (geometria do quarteirão). A faixa de valores é densa e altamente proporcional ao esforço restante real, sendo imensamente melhor para poda do A*."
- **Não Admissível (`h2_non_admissible`)**: "Nesta implementação multiplicamos a distância de Manhattan por um peso (ex: 3), superestimando o custo. Ela virou uma *Busca Gulosa (Greedy)*. Disparou mais rápido sacrificando completamente a garantia de um caminho ótimo (que ocorre em testes difíceis)."

*(Importante: Durante o vídeo, diga que testou nos casos pre-setados fáceis e difíceis, rodando os scripts).*

---

### Item 4: Análise de Desempenho e Tabelas Comparativas (5:30 - 8:30)
*Rode o terminal com `python main.py` nas configurações fácil e mostre os logs da saída, se apoiando nos gráficos/dados.*
**Fala:** 
- *(Antes de gravar, reserve 3 configurações de `initial_state` na main.py: um já no lugar quase [Facil], o nosso caso de tamanho 9 [Médio], e um caso de mistura severa de inversões [Difícil]).*
- "No caso do Custo Uniforme (Abordagens 1 e 2), ele foi testado em níveis Fáceis e Médios, atingindo 385 nós no caso médio, se espalhando como água (busca em largura)."
- "O contraste chocante que vemos em tela é o salto com a função Admissível de Misplaced caindo para 29 nós e a de Manhattan processando de forma formidável visitando parcos 12 Nós, podando inteiramente caminhos inviáveis no caso Médio com o mesmo resultado de `Tamanho Caminho = 9`."
- "A abordagem admissível 2, hipertrofiada com multiplicadores, no caso Difícil termina o rastreamento em microssegundos mas gera soluções maiores em profundidade, subótimas."
*(Use os outputs textuais gerados para montar essa tabela e apresentar no vídeo)*.

---

### Item 5: Problemas, Limitações e Decisões (8:30 - 9:30)
*Enquanto finaliza o vídeo e responde à última diretriz do trabalho.*
**Fala:**
- "A limitação central de projeto está no uso clássico do `heapq`. Porque o algoritmo é ávido, se as heurísticas forem fracas, nós poderíamos esgotar a memória com os caminhos não encontrados, especialmente no `Custo Uniforme` do cenário Difícil (ramificação do tabuleiro é faturial)." 
- "A técnica de *Lazy Deletion* com dicionários para checagem rápida no Python foi o que nós adotamos vs criar uma classe especializada em C++ pesada, mantendo o código conciso, e os objetivos foram perfeitamente alcançados batendo os pre-requisitos de `Tamanho` de caminhos consistentes em segundos. Além disso, salvamos os estados em memória serializados de listas abertas em`.json` conforme demandado".

*"Obrigado pela avaliação!"*

---

> [!TIP]
> **Dica de Gravação**
> Abra o OBS Studio, Github Codespaces, Replit ou Zoom, deixe lado-a-lado ou em duas abas: o script rodando de um lado `python3 main.py` (você pode editar ele pra rodar o Fácil, Médio depois do outro durante a gravação), e do outro lado vá puxando os arquivos Python em ordem conforme passa os minutos para manter a plateia acompanhando o raciocínio.
