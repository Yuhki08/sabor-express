# src/routing.py
import heapq
from math import radians, sin, cos, asin, sqrt

def haversine_m(lat1, lon1, lat2, lon2):
    R=6371000
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlat = lat2-lat1; dlon = lon2-lon1
    a = sin(dlat/2)**2 + cos(lat1)*cos(lat2)*sin(dlon/2)**2
    c = 2*asin(sqrt(a))
    return R*c

def a_star(graph, start, goal):
    # graph uses nodes with lat/lon attributes; edges have 'dist_m'
    def heuristic(u,v):
        return haversine_m(graph.nodes[u]['lat'], graph.nodes[u]['lon'],
                           graph.nodes[v]['lat'], graph.nodes[v]['lon'])

    open_set = [(0, start)]
    came_from = {}
    gscore = {start: 0}
    fscore = {start: heuristic(start, goal)}
    while open_set:
        _, current = heapq.heappop(open_set)
        if current == goal:
            # reconstruct path
            path = [current]
            while current in came_from:
                current = came_from[current]; path.append(current)
            return list(reversed(path)), gscore[goal]
        for nbr in graph.neighbors(current):
            tentative = gscore[current] + graph[current][nbr].get('dist_m',1)
            if tentative < gscore.get(nbr, float('inf')):
                came_from[nbr] = current
                gscore[nbr] = tentative
                fscore[nbr] = tentative + heuristic(nbr, goal)
                heapq.heappush(open_set, (fscore[nbr], nbr))
    return None, float('inf')
