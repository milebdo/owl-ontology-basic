#!/usr/bin/env python3
"""
Enhanced Main script for RDF/OWL to Neo4j POC
Supports RDF generation, OWL file loading, and OWL generation
"""

import os
import sys
import argparse
from rdf_generator import RDFGenerator
from owl_loader import OWLLoader
from owl_generator import OWLGenerator
from neo4j_loader import Neo4jLoader

def main():
    parser = argparse.ArgumentParser(description='RDF/OWL to Neo4j POC')
    parser.add_argument('--mode', choices=['rdf', 'owl', 'generate-owl'], default='rdf',
                       help='Mode: rdf (generate RDF), owl (load OWL file), or generate-owl (create OWL file)')
    parser.add_argument('--owl-file', type=str, default='sample_ontology.owl',
                       help='OWL file to load (default: sample_ontology.owl)')
    parser.add_argument('--output', type=str, default='data.json',
                       help='Output JSON file (default: data.json)')
    parser.add_argument('--owl-output', type=str, default='generated_ontology.owl',
                       help='Output OWL file for generate-owl mode (default: generated_ontology.owl)')
    parser.add_argument('--no-neo4j', action='store_true',
                       help='Skip Neo4j loading (just generate files)')
    
    args = parser.parse_args()
    
    print("="*60)
    print("RDF/OWL to Neo4j Proof of Concept")
    print("="*60)
    
    if args.mode == 'rdf':
        process_rdf_mode(args)
    elif args.mode == 'owl':
        process_owl_mode(args)
    elif args.mode == 'generate-owl':
        process_generate_owl_mode(args)
    
    if not args.no_neo4j:
        load_to_neo4j(args.output)

def process_rdf_mode(args):
    """Process RDF generation mode"""
    print("\n1. Generating RDF data...")
    generator = RDFGenerator()
    generator.generate_sample_data()
    generator.save_to_file("sample_data.ttl")
    data = generator.export_to_json(args.output)
    
    print(f"   ✓ Generated {len(data['nodes'])} nodes and {len(data['relationships'])} relationships")
    print(f"   ✓ Saved as Turtle format: sample_data.ttl")
    print(f"   ✓ Saved as JSON format: {args.output}")

def process_owl_mode(args):
    """Process OWL loading mode"""
    print(f"\n1. Loading OWL file: {args.owl_file}")
    
    if not os.path.exists(args.owl_file):
        print(f"   ✗ OWL file not found: {args.owl_file}")
        print("   Creating sample OWL file...")
        create_sample_owl_file(args.owl_file)
    
    loader = OWLLoader()
    if loader.load_owl_file(args.owl_file):
        loader.print_owl_statistics()
        data = loader.save_to_json(args.output)
        print(f"   ✓ Loaded OWL file successfully")
        print(f"   ✓ Converted to JSON format: {args.output}")
    else:
        print(f"   ✗ Failed to load OWL file: {args.owl_file}")
        sys.exit(1)

def process_generate_owl_mode(args):
    """Process OWL generation mode"""
    print("\n1. Generating OWL ontology...")
    
    generator = OWLGenerator()
    generator.generate_sample_ontology()
    
    # Print statistics
    generator.print_statistics()
    
    # Save to OWL file
    generator.save_to_owl_file(args.owl_output)
    
    # Export to JSON for Neo4j
    data = generator.export_to_json(args.output)
    
    print(f"   ✓ Generated OWL ontology successfully")
    print(f"   ✓ Saved as OWL file: {args.owl_output}")
    print(f"   ✓ Saved as JSON format: {args.output}")

def create_sample_owl_file(filename):
    """Create a sample OWL file if it doesn't exist"""
    sample_content = """<?xml version="1.0"?>
<rdf:RDF xmlns="http://example.org/ontology#"
     xml:base="http://example.org/ontology"
     xmlns:owl="http://www.w3.org/2002/07/owl#"
     xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#"
     xmlns:rdfs="http://www.w3.org/2000/01/rdf-schema#">
    
    <owl:Class rdf:about="#Person">
        <rdfs:label>Person</rdfs:label>
    </owl:Class>
    
    <owl:ObjectProperty rdf:about="#knows">
        <rdfs:label>knows</rdfs:label>
    </owl:ObjectProperty>
    
    <Person rdf:about="#alice">
        <rdfs:label>Alice Johnson</rdfs:label>
        <knows rdf:resource="#bob"/>
    </Person>
    
    <Person rdf:about="#bob">
        <rdfs:label>Bob Smith</rdfs:label>
    </Person>
    
</rdf:RDF>"""
    
    with open(filename, 'w') as f:
        f.write(sample_content)
    print(f"   ✓ Created sample OWL file: {filename}")

def load_to_neo4j(json_file):
    """Load data into Neo4j"""
    print("\n2. Loading data into Neo4j...")
    
    # Get Neo4j connection details from environment or use defaults
    neo4j_uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
    neo4j_user = os.getenv("NEO4J_USER", "neo4j")
    neo4j_password = os.getenv("NEO4J_PASSWORD", "password")
    
    try:
        loader = Neo4jLoader(uri=neo4j_uri, user=neo4j_user, password=neo4j_password)
        
        # Test connection
        try:
            loader.driver.verify_connectivity()
            print("   ✓ Successfully connected to Neo4j")
        except Exception as e:
            print(f"   ✗ Failed to connect to Neo4j: {e}")
            print("\n   Please ensure Neo4j is running and accessible.")
            print("   You can start Neo4j with: docker-compose up -d")
            return
        
        # Clear existing data and load new data
        loader.clear_database()
        loader.load_from_json(json_file)
        
        # Get and display statistics
        stats = loader.get_statistics()
        print(f"   ✓ Loaded data successfully")
        print(f"   ✓ Database contains {sum([s['count'] for s in stats['nodes']])} nodes and {sum([s['count'] for s in stats['relationships']])} relationships")
        
        # Step 3: Run sample queries
        print("\n3. Running sample queries...")
        loader.run_sample_queries()
        
        loader.close()
        
    except Exception as e:
        print(f"   ✗ Error: {e}")
        return
    
    print("\n" + "="*60)
    print("POC completed successfully!")
    print("="*60)
    print(f"\nGenerated files:")
    print(f"  - {json_file} (JSON format for Neo4j)")
    print("\nYou can now explore the data in Neo4j Browser at http://localhost:7474")

if __name__ == "__main__":
    main() 