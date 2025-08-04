#!/usr/bin/env python3
"""
Comprehensive Demo for RDF to Neo4j POC
Shows all features and capabilities of the proof of concept
"""

import os
import json
from rdf_generator import RDFGenerator

def print_header(title):
    """Print a formatted header"""
    print("\n" + "="*60)
    print(f" {title}")
    print("="*60)

def demo_rdf_generation():
    """Demonstrate RDF generation"""
    print_header("RDF Generation Demo")
    
    generator = RDFGenerator()
    generator.generate_sample_data()
    
    # Save to different formats
    generator.save_to_file("demo_data.ttl")
    data = generator.export_to_json("demo_data.json")
    
    print(f"✓ Generated {len(data['nodes'])} nodes and {len(data['relationships'])} relationships")
    print(f"✓ Saved as Turtle format: demo_data.ttl")
    print(f"✓ Saved as JSON format: demo_data.json")
    
    return data

def demo_data_structure():
    """Show the data structure"""
    print_header("Data Structure")
    
    with open("demo_data.json", 'r') as f:
        data = json.load(f)
    
    print("Nodes (People):")
    for node in data['nodes']:
        props = node['properties']
        print(f"  • {props['name']} ({props['age']} years old)")
        print(f"    - Occupation: {props['occupation']}")
        print(f"    - Location: {props['city']}")
        print()
    
    print("Relationships:")
    for rel in data['relationships']:
        print(f"  • {rel['start']} -[{rel['type'].upper()}]-> {rel['end']}")

def demo_rdf_triples():
    """Show RDF triples"""
    print_header("RDF Triples (Sample)")
    
    generator = RDFGenerator()
    generator.generate_sample_data()
    
    print("Sample RDF Triples:")
    print("(Subject, Predicate, Object)")
    print("-" * 50)
    
    # Show some key triples
    triples_shown = 0
    for s, p, o in generator.g:
        if triples_shown < 10:  # Show first 10 triples
            s_short = str(s).split("/")[-1] if "/" in str(s) else str(s)
            p_short = str(p).split("/")[-1] if "/" in str(p) else str(p)
            o_short = str(o).split("/")[-1] if "/" in str(o) else str(o)
            print(f"({s_short}, {p_short}, {o_short})")
            triples_shown += 1
        else:
            break
    
    print(f"... and {len(generator.g) - 10} more triples")

def demo_neo4j_queries():
    """Show sample Neo4j queries"""
    print_header("Sample Neo4j Cypher Queries")
    
    queries = [
        {
            "name": "Find all people",
            "query": "MATCH (p:Person) RETURN p.name, p.occupation, p.city"
        },
        {
            "name": "Find people in San Francisco",
            "query": "MATCH (p:Person) WHERE p.city = 'San Francisco' RETURN p.name, p.occupation"
        },
        {
            "name": "Find who knows whom",
            "query": "MATCH (p1:Person)-[:KNOWS]->(p2:Person) RETURN p1.name as knows, p2.name as known_by"
        },
        {
            "name": "Find colleagues",
            "query": "MATCH (p1:Person)-[:COLLEAGUE]->(p2:Person) RETURN p1.name as colleague1, p2.name as colleague2"
        },
        {
            "name": "Find people who know each other mutually",
            "query": """
            MATCH (p1:Person)-[:KNOWS]->(p2:Person)
            MATCH (p2:Person)-[:KNOWS]->(p1:Person)
            RETURN p1.name as person1, p2.name as person2
            """
        },
        {
            "name": "Find the most connected person",
            "query": """
            MATCH (p:Person)-[r]-(other)
            RETURN p.name, count(r) as connections
            ORDER BY connections DESC
            LIMIT 1
            """
        }
    ]
    
    for i, query_info in enumerate(queries, 1):
        print(f"{i}. {query_info['name']}:")
        print(f"   {query_info['query']}")
        print()

def demo_usage_instructions():
    """Show usage instructions"""
    print_header("Usage Instructions")
    
    print("1. Setup:")
    print("   pip install -r requirements.txt")
    print("   python -m venv venv")
    print("   source venv/bin/activate  # On Windows: venv\\Scripts\\activate")
    print()
    
    print("2. Generate RDF data:")
    print("   python rdf_generator.py")
    print()
    
    print("3. Test the POC (without Neo4j):")
    print("   python test_poc.py")
    print()
    
    print("4. Visualize the graph:")
    print("   python visualize_graph.py")
    print()
    
    print("5. Run with Neo4j:")
    print("   docker-compose up -d  # Start Neo4j")
    print("   python main.py       # Run complete POC")
    print("   # Or use: ./run_poc.sh")
    print()
    
    print("6. Explore in Neo4j Browser:")
    print("   Open: http://localhost:7474")
    print("   Login: neo4j / password")

def demo_features():
    """Show all features"""
    print_header("POC Features")
    
    features = [
        "✓ RDF data generation with rdflib",
        "✓ Multiple export formats (Turtle, JSON)",
        "✓ Neo4j integration with Python driver",
        "✓ Graph visualization with matplotlib/networkx",
        "✓ Sample Cypher queries",
        "✓ Docker Compose setup for Neo4j",
        "✓ Comprehensive test suite",
        "✓ Documentation and examples",
        "✓ Modular architecture",
        "✓ Error handling and logging"
    ]
    
    for feature in features:
        print(f"  {feature}")

def main():
    """Run the comprehensive demo"""
    print("🎯 RDF to Neo4j Proof of Concept - Comprehensive Demo")
    print("This demo showcases all features of the POC")
    
    try:
        # Run all demos
        data = demo_rdf_generation()
        demo_data_structure()
        demo_rdf_triples()
        demo_neo4j_queries()
        demo_features()
        demo_usage_instructions()
        
        print_header("Demo Complete")
        print("✓ All features demonstrated successfully!")
        print("✓ Generated files: demo_data.ttl, demo_data.json")
        print("\nNext steps:")
        print("1. Run: python test_poc.py")
        print("2. Run: python visualize_graph.py")
        print("3. Start Neo4j and run: python main.py")
        
    except Exception as e:
        print(f"❌ Error during demo: {e}")

if __name__ == "__main__":
    main() 