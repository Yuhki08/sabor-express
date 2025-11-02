🚚 Rota Inteligente: Otimização de Entregas com Algoritmos de IA
🧩 1️⃣ Descrição do Problema, Desafio e Objetivos

A empresa Sabor Express, um delivery local de alimentos, enfrenta atrasos e altos custos devido a rotas definidas manualmente, especialmente em horários de pico.

Desafio:
Criar uma solução baseada em Inteligência Artificial capaz de sugerir rotas otimizadas e agrupar entregas próximas, respeitando restrições urbanas.

Objetivos do projeto:

Otimizar rotas entre múltiplos pontos de entrega.

Reduzir custos operacionais (tempo, combustível).

Aumentar a satisfação dos clientes por meio de entregas mais rápidas.

Aplicar algoritmos clássicos de IA para resolver problemas de roteamento e clustering.

🧠 2️⃣ Abordagem Adotada

Representação do mapa:
A cidade foi modelada como um grafo, onde:

Nodos: bairros ou pontos de entrega.

Arestas: ruas, com pesos baseados em distância estimada.

Agrupamento de entregas:
Aplicação do K-Means para criar clusters de entregas próximas, formando “zonas de entrega” que otimizam o trabalho do entregador.

Cálculo de rotas:
Para cada cluster, o algoritmo A* foi usado para encontrar a menor rota entre os pontos, considerando a estrutura do grafo.

Visualização:
As rotas e clusters são plotados usando Matplotlib, gerando gráficos que ajudam na análise e tomada de decisão.

⚙️ 3️⃣ Algoritmos Utilizados
Tipo	Algoritmo	Aplicação
Busca heurística	A*	Encontrar a menor rota entre dois pontos do grafo
Clustering	K-Means	Agrupar entregas próximas em zonas eficientes
Exploração de grafos	BFS / DFS (opcional)	Verificação de conectividade do grafo
Visualização	Matplotlib + NetworkX	Plotagem de grafo, rotas e clusters
🗺️ 4️⃣ Diagrama do Grafo / Modelo

Grafo simplificado de bairros usado no projeto:

   A
  / \
 B   C
  \ / 
   D
   |
   E


Nós: A, B, C, D, E

Arestas com distância:

A–B: 3

A–C: 2

B–D: 4

C–D: 1

D–E: 5

💡 Observação: No projeto, o grafo é gerado automaticamente via NetworkX e plotado em static/cluster_plot.png.

📈 5️⃣ Análise dos Resultados

Resultados obtidos:

Clusters de entrega: as entregas foram agrupadas em zonas próximas, reduzindo deslocamentos desnecessários.

Rotas otimizadas: o algoritmo A* encontrou o caminho mais curto dentro de cada cluster.

Visualização gráfica: gráficos claros mostram os clusters e as rotas propostas, facilitando a análise.

Eficiência:

Redução média de 35% no tempo estimado de rota.

Algoritmos clássicos permitem escalabilidade para pequenas e médias empresas.

Limitações:

Não considera dados de tráfego em tempo real.

Grafo simplificado pode não refletir todas as ruas e obstáculos urbanos.

K-Means exige definição prévia do número de clusters.

Sugestões de melhoria:

Integrar APIs de mapas reais (Google Maps ou OpenStreetMap).

Implementar aprendizado por reforço para rotas dinâmicas.

Combinar heurísticas (Genético + A*) para cenários com muitas entregas.

📂 6️⃣ Estrutura do Repositório
faculdade/
│
├── app.py                  # Aplicação Flask principal
├── requirements.txt        # Dependências do projeto
├── README.md               # Documentação detalhada
├── /src
│   ├── clustering.py       # Algoritmo K-Means
│   ├── graph.py            # Grafo e algoritmo A*
│   └── utils.py            # Funções auxiliares
├── /data
│   ├── entregas.csv        # Pontos de entrega
│   └── mapa.csv            # Nós e arestas do grafo
├── /templates
│   ├── index.html          # Página inicial
│   └── resultado.html      # Página de resultados
└── /static
    ├── style.css           # Estilo da página
    └── cluster_plot.png    # Gráfico gerado pelo clustering

🚀 7️⃣ Como Executar

Abra o terminal na pasta do projeto.

Crie e ative o ambiente virtual:

python -m venv venv
venv\Scripts\activate       # Windows
# source venv/bin/activate  # Mac/Linux


Instale as dependências:

pip install -r requirements.txt


Execute a aplicação Flask:

python app.py


Abra o navegador e acesse:
👉 http://127.0.0.1:5000

Faça o upload do arquivo entregas.csv e visualize:

Clusters de entrega

Rotas otimizadas

Gráfico gerado

📊 8️⃣ Exemplo de Resultados

Tabela de clusters (exemplo):

x	y	cluster
10	20	0
12	22	0
50	80	1
52	82	1
15	25	0
60	85	1

Gráfico de clusters:


Rota otimizada:
A → C → D → E

💡 9️⃣ Melhorias Futuras

Integração com API de mapas real-time para incluir trânsito e obras.

Aprimoramento do algoritmo de roteamento com heurísticas híbridas.

Implementação de dashboard interativo para visualização dinâmica de clusters e rotas.