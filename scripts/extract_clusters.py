import sys
import networkx as nx
import pickle
from modules import get_clusters
import csv
   
[_, graph, output_file] = sys.argv

with open(graph, 'rb') as f:
    graph = pickle.load(f)
lemma = graph.graph['lemma']
clusters, c2n, n2c = get_clusters(graph, is_include_noise = True)
#print(clusters)

output_data = [{'identifier':n, 'cluster':c, 'lemma':lemma} for n, c in n2c.items()]    
# Export data
with open(output_file, 'w') as f:  
    w = csv.DictWriter(f, ['identifier', 'cluster', 'lemma'], delimiter='\t', quoting = csv.QUOTE_NONE)
    w.writeheader()
    w.writerows(output_data)
