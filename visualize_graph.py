#!/usr/bin/env python3
"""
Simple Graph Visualization for RDF to Neo4j POC
Shows the graph structure using matplotlib
"""

import matplotlib.pyplot as plt
import networkx as nx
import json

def create_graph_from_json(json_file="sample_data.json"):
    """Create a NetworkX graph from the JSON data"""
    with open(json_file, 'r') as f:
        data = json.load(f)
    
    G = nx.DiGraph()
    
    # Add nodes
    for node in data['nodes']:
        G.add_node(node['id'], **node['properties'])
    
    # Add edges
    for rel in data['relationships']:
        G.add_edge(rel['start'], rel['end'], type=rel['type'])
    
    return G

def visualize_graph(G, title="RDF to Neo4j Graph Structure"):
    """Visualize the graph using matplotlib"""
    plt.figure(figsize=(12, 8))
    
    # Use spring layout for better visualization
    pos = nx.spring_layout(G, k=3, iterations=50)
    
    # Draw nodes
    nx.draw_networkx_nodes(G, pos, 
                          node_color='lightblue',
                          node_size=2000,
                          alpha=0.7)
    
    # Draw edges
    edge_colors = ['red' if G[u][v]['type'] == 'knows' else 'green' 
                   for u, v in G.edges()]
    nx.draw_networkx_edges(G, pos, 
                          edge_color=edge_colors,
                          arrows=True,
                          arrowsize=20,
                          width=2,
                          alpha=0.7)
    
    # Draw labels
    labels = {node: f"{G.nodes[node]['name']}\n({G.nodes[node]['occupation']})" 
              for node in G.nodes()}
    nx.draw_networkx_labels(G, pos, labels, font_size=8, font_weight='bold')
    
    # Draw edge labels
    edge_labels = {(u, v): G[u][v]['type'] for u, v in G.edges()}
    nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=8)
    
    plt.title(title, fontsize=16, fontweight='bold')
    plt.axis('off')
    
    # Add legend
    from matplotlib.patches import Patch
    legend_elements = [
        Patch(facecolor='red', alpha=0.7, label='KNOWS'),
        Patch(facecolor='green', alpha=0.7, label='COLLEAGUE')
    ]
    plt.legend(handles=legend_elements, loc='upper left')
    
    plt.tight_layout()
    plt.savefig('graph_visualization.png', dpi=300, bbox_inches='tight')
    plt.show()

def print_graph_info(G):
    """Print information about the graph"""
    print("="*50)
    print("Graph Information")
    print("="*50)
    print(f"Number of nodes: {G.number_of_nodes()}")
    print(f"Number of edges: {G.number_of_edges()}")
    
    print("\nNodes:")
    for node in G.nodes():
        props = G.nodes[node]
        print(f"  - {node}: {props['name']} ({props['occupation']}, {props['city']})")
    
    print("\nEdges:")
    for u, v in G.edges():
        edge_type = G[u][v]['type']
        print(f"  - {u} -[{edge_type.upper()}]-> {v}")
    
    # Calculate some metrics
    print(f"\nGraph Metrics:")
    print(f"  - Average degree: {sum(dict(G.degree()).values()) / G.number_of_nodes():.2f}")
    print(f"  - Density: {nx.density(G):.3f}")
    
    # Find connected components
    undirected_G = G.to_undirected()
    components = list(nx.connected_components(undirected_G))
    print(f"  - Connected components: {len(components)}")

def main():
    """Main function"""
    print("RDF to Neo4j Graph Visualization")
    print("="*50)
    
    try:
        # Create graph from JSON
        G = create_graph_from_json()
        
        # Print graph information
        print_graph_info(G)
        
        # Visualize the graph
        print("\nGenerating visualization...")
        visualize_graph(G)
        print("✓ Graph visualization saved as 'graph_visualization.png'")
        
    except FileNotFoundError:
        print("❌ sample_data.json not found. Please run the RDF generator first:")
        print("   python rdf_generator.py")
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Install with: pip install matplotlib networkx")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    main() 