import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

class KnowledgeGraph:
    def __init__(self):
        self.grafo = nx.DiGraph()

    def carregar_csv(self, arquivo_csv):
        df = pd.read_csv(arquivo_csv)
        for _, linha in df.iterrows():
            self.adicionar_relacao(linha['origem'], linha['relacao'], linha['destino'])
        print(f"Base carregada. Total de nós: {self.grafo.number_of_nodes()}, Total de relações: {self.grafo.number_of_edges()}")

        if self.grafo.number_of_nodes() < 50:
            raise ValueError(f"O grafo possui menos de 50 nós ({self.grafo.number_of_nodes()}). Verifique o arquivo CSV.")

    def adicionar_no(self, nome, tipo="Entidade"):
        self.grafo.add_node(nome, tipo=tipo)
        print(f"Nó '{nome}' adicionado ao grafo.")

    def remover_no(self, nome):
        if nome in self.grafo:
            self.grafo.remove_node(nome)
            print(f"Nó '{nome}' removido do grafo.")
        else:
            print(f"Nó '{nome}' não encontrado no grafo.")

    def adicionar_relacao(self, origem, relacao, destino):
        self.grafo.add_edge(origem, destino, relacao=relacao)
        print(f"Relação '{relacao}' adicionada entre '{origem}' e '{destino}'.")

    def remover_relacao(self, origem, destino):
        if self.grafo.has_edge(origem, destino):
            self.grafo.remove_edge(origem, destino)
            print(f"Relação entre '{origem}' e '{destino}' removida.")
        else:
            print(f"Relação entre '{origem}' e '{destino}' não encontrada.")


    def consultar_entidade(self, entidade):
        if entidade not in self.grafo:
            print(f"Entidade '{entidade}' não encontrada no grafo.")
            return
        
        print(f"\n---Conexões de: {entidade}---")

        for origem, _, dados in self.grafo.in_edges(entidade, data=True):
            print(f"{origem} --[{dados['relacao']}]-> {entidade}")

        for _, destino, dados in self.grafo.out_edges(entidade, data=True):
            print(f"{entidade} --[{dados['relacao']}]-> {destino}")

    def recomendar_similares(self, obra):
        if obra not in self.grafo:
            print(f"Obra '{obra}' não encontrada no grafo.")
            return

        grafo_nao_dir = self.grafo.to_undirected()
        vizinhos_diretos = set(grafo_nao_dir.neighbors(obra))
        recomendacoes = {}

        for vizinho in vizinhos_diretos:
            for candidato in grafo_nao_dir.neighbors(vizinho):
                if candidato != obra and candidato not in vizinhos_diretos:
                    if self.grafo.in_degree(candidato) > 0:
                        recomendacoes.setdefault(candidato, []).append(vizinho)

        print(f"\n---Recomendações para: {obra}---")
        if not recomendacoes:
            print("Nenhuma recomendação encontrada.")
        for rec, motivos in recomendacoes.items():
            print(f"{rec} (conectado a: {', '.join(motivos)})")


    def caminho_mais_curto(self, origem, destino):
        grafo_nao_dir = self.grafo.to_undirected()
        if origem not in grafo_nao_dir or destino not in grafo_nao_dir:
            print(f"Origem '{origem}' ou destino '{destino}' não encontrados no grafo.")
            return
        try:
            caminho = nx.shortest_path(grafo_nao_dir, source=origem, target=destino)
            print(f"\nCaminho mais curto de '{origem}' para '{destino}' ({len(caminho)-1} saltos):")
            print(" -> ".join(caminho))
        except nx.NetworkXNoPath:
            print(f"Não há caminho entre '{origem}' e '{destino}'.")

    def top_centralidade(self, top_n=5):
        centralidade = nx.degree_centrality(self.grafo)
        ordenados = sorted(centralidade.items(), key=lambda x: x[1], reverse=True)[:top_n]
        print(f"\n---Top {top_n} nós por centralidade---")
        for no, valor in ordenados:
            grau = self.grafo.degree(no)
            print(f" *{no}: {grau} conexões (Centralidade: {valor:.2f})")


    def visualizar_subgrafo(self, centro=None):
        if centro and centro in self.grafo:
            grafo_nao_dir = self.grafo.to_undirected()
            nos_proximos = list(nx.single_source_shortest_path_length(grafo_nao_dir, centro, cutoff=2).keys())
            subgrafo = self.grafo.subgraph(nos_proximos)
            titulo = f"Subgrafo de {centro} ({len(nos_proximos)} nós)"
        else:
            subgrafo = self.grafo
            titulo = f"Knowledge Graph Completo ({self.grafo.number_of_nodes()} nós)"

        plt.figure(figsize=(12, 8))
        pos = nx.spring_layout(subgrafo, k=0.8, seed=42)

        nx.draw(subgrafo, pos, with_labels=True, node_color='skyblue', node_size=1500, font_size=8, font_weight='bold', arrows=True)

        labels_arestas = nx.get_edge_attributes(subgrafo, 'relacao')
        nx.draw_networkx_edge_labels(subgrafo, pos, edge_labels=labels_arestas, font_size=7)

        plt.title(titulo)
        plt.tight_layout()
        plt.show()