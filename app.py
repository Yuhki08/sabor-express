from flask import Flask, render_template, request
import os
from src.clustering import cluster_orders
from src.optimizer import assign_and_route

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/gerar", methods=["POST"])
def gerar():
    # Lê o número de clusters do formulário
    k = int(request.form.get("k", 3))

    # Garante pastas
    os.makedirs("outputs", exist_ok=True)
    os.makedirs("data", exist_ok=True)

    # Caminhos dos arquivos
    orders_csv = "data/orders.csv"
    map_nodes = "data/map_nodes.csv"
    map_edges = "data/map_edges.csv"

    # 1️⃣ Gera clusters
    cluster_orders(orders_csv, k=k, out_path="outputs/clusters.png")

    # 2️⃣ Gera rotas
    assign_and_route(map_nodes, map_edges, orders_csv, k, "outputs/routes")

    # Renderiza resultados
    return render_template(
        "result.html",
        k=k,
        cluster_img="outputs/clusters.png",
        route_img="outputs/routes_routes.png"
    )

if __name__ == "__main__":
    app.run(debug=True)
