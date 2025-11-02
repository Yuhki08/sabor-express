# Código de exemplo (Python) — funções principais

## 1) graph.py (construção do grafo com networkx)
# src/graph.py
import csv
import networkx as nx
from math import radians, sin, cos, asin, sqrt

def haversine(lat1, lon1, lat2, lon2):
    # distância em metros
    R = 6371000
    # ... implementação comum ...
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlat = lat2-lat1; dlon = lon2-lon1
    a = sin(dlat/2)**2 + cos(lat1)*cos(lat2)*sin(dlon/2)**2
    c = 2*asin(sqrt(a))
    return R * c

def load_graph(nodes_csv, edges_csv):
    G = nx.DiGraph()
    nodes = {}
    with open(nodes_csv) as f:
        reader = csv.DictReader(f)
        for r in reader:
            nid = int(r['id'])
            lat, lon = float(r['lat']), float(r['lon'])
            nodes[nid] = (lat, lon)
            G.add_node(nid, lat=lat, lon=lon, name=r.get('name',''))
    with open(edges_csv) as f:
        reader = csv.DictReader(f)
        for r in reader:
            u,v = int(r['from_id']), int(r['to_id'])
            dist = float(r.get('dist_m') or haversine(*nodes[u],*nodes[v]))
            t = float(r.get('est_time_s') or (dist/500*3600))  # ex: média 30 km/h
            G.add_edge(u,v,dist_m=dist,est_time_s=t)
    return G