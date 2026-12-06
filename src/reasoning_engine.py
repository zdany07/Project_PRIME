import json
import networkx as nx

class POICA_Engine:
    def __init__(self, knowledge_file):
        self.graph = nx.DiGraph()
        self.load_knowledge(knowledge_file)

    def load_knowledge(self, filepath):
        """Loads the interdisciplinary knowledge graph."""
        with open(filepath, 'r') as f:
            data = json.load(f)
        
        for node in data['nodes']:
            self.graph.add_node(node['id'], type=node['type'])
            
        for edge in data['edges']:
            self.graph.add_edge(edge['source'], edge['target'], weight=edge['weight'])
        
        print(f"✅ Knowledge Graph Loaded: {len(self.graph.nodes)} biological concepts mapped.")

    def simulate_pathway(self, start_node, end_node, input_intensity):
        """
        Simulates the flow of impact from an environmental input to a biological outcome.
        This is the 'Reasoning' step: traversing the graph to calculate impact.
        """
        if start_node not in self.graph or end_node not in self.graph or not nx.has_path(self.graph, start_node, end_node):
            return 0, [f"No pathway from {start_node} to {end_node}"]
        
        # simple reasoning logic: Multiplicative impact along the path
        path = nx.shortest_path(self.graph, source=start_node, target=end_node)
        current_impact = input_intensity
        
        trace_log = [f"Input: {start_node} ({input_intensity})"]

        for i in range(len(path) - 1):
            u, v = path[i], path[i+1]
            weight = self.graph[u][v]['weight']
            current_impact *= weight
            trace_log.append(f" -> affects {v} (factor: {weight}) -> Level: {current_impact:.2f}")
            
        return current_impact, trace_log