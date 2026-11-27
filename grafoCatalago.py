import pandas as pd
import networkx as nx
import matplotlib.pyplot as plt

class KnowledgeGraph:
    def __init__(self):
        self.grafo = nx.DiGraph()