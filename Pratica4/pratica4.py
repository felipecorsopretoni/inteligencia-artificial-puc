# ─── c) Representação do grafo em dicionário ──────────────
grafo = {
    "A": ["B", "D", "C"],
    "B": ["D"],
    "C": ["E", "D"],
    "D": ["G", "E", "B"],
    "E": ["F"],
    "F": ["H"],
    "G": ["H"],
    "H": [],
}

# ─── d) Busca em Largura (BFS) ────────────────────────────
# Fila FIFO: pop(0) retira sempre o primeiro elemento
def busca_largura(grafo, origem, destino):
    fila          = [origem]
    visitados     = []
    predecessores = {origem: None}

    while fila:
        atual = fila.pop(0)         # retira da frente → FIFO

        if atual == destino:
            break

        if atual not in visitados:
            visitados.append(atual)

        for vizinho in grafo[atual]:
            if vizinho not in visitados and vizinho not in fila:
                fila.append(vizinho)
                predecessores[vizinho] = atual

    # Reconstrói o caminho de trás pra frente
    caminho = []
    no = destino
    while no is not None:
        caminho.append(no)
        no = predecessores.get(no)
    caminho.reverse()
    return caminho


# ─── d) Busca em Profundidade (DFS) ───────────────────────
# Pilha LIFO: pop() retira sempre o último elemento
def busca_profundidade(grafo, origem, destino):
    pilha         = [origem]
    visitados     = []
    predecessores = {origem: None}

    while pilha:
        atual = pilha.pop()         # retira do fim → LIFO

        if atual == destino:
            break

        if atual in visitados:
            continue
        visitados.append(atual)

        for vizinho in grafo[atual]:
            if vizinho not in visitados:
                pilha.append(vizinho)
                if vizinho not in predecessores:
                    predecessores[vizinho] = atual

    # Reconstrói o caminho de trás pra frente
    caminho = []
    no = destino
    while no is not None:
        caminho.append(no)
        no = predecessores.get(no)
    caminho.reverse()
    return caminho


# ─── Execução ─────────────────────────────────────────────
caminho_bfs = busca_largura(grafo,"A","H")
caminho_dfs = busca_profundidade(grafo,"A","H")

# ─── e) Comparação e explicação ───────────────────────────
print("=" * 50)
print("        COMPARAÇÃO BFS vs DFS")
print("=" * 50)
print(f"  BFS: {' → '.join(caminho_bfs):<30} {len(caminho_bfs)-1} saltos")
print(f"  DFS: {' → '.join(caminho_dfs):<30} {len(caminho_dfs)-1} saltos")
print("=" * 50)


print("""
  BFS: usa fila (pop(0)) → explora nível por nível → menor caminho → A → D → G → H (3 saltos)
  DFS: usa pilha (pop()) → mergulha fundo primeiro → A → C → E → F → H (4 saltos)

  Diferença: só o pop(0) vs pop() já muda toda a estratégia de busca.
""")