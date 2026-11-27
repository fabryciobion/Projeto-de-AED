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