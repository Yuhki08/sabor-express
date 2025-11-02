# Rota Inteligente — Sabor Express

## Objetivo
Desenvolver uma solução que otimiza rotas de entregas para reduzir tempo e distância, usando algoritmos de busca (A*, Dijkstra), representação por grafos e clustering (K-Means/DBSCAN).

## Abordagem
1. Construção do grafo a partir de `data/map_nodes.csv` e `data/map_edges.csv`.
2. Agrupamento das entregas (K-Means) para atribuir zonas a entregadores.
3. Para cada cluster, calcula-se rota ótima ligando origem (restaurante) aos pontos de entrega usando A* com heurística baseada em distância Haversine.
4. Avaliação por métricas: distância total, tempo estimado, custo combustível, tempo de execução e silhouette score.

## Como rodar (exemplo)
1. Criar ambiente:
```bash
python -m venv venv
source venv/bin/activate    # ou venv\Scripts\activate no Windows
pip install -r requirements.txt
