#!/usr/bin/env python3
"""
Main script for RDF to Neo4j POC
Orchestrates the entire process from RDF generation to Neo4j loading
"""

import os
import sys
from rdf_generator import RDFGenerator
from neo4j_loader import Neo4jLoader

def main():
    print("="*60)
    print("RDF to Neo4j Proof of Concept")
    print("="*60)
    
    # Step 1: Generate RDF data
    print("\n1. Generating RDF data...")
    generator = RDFGenerator()
    generator.generate_sample_data()
    generator.save_to_file("sample_data.ttl")
    data = generator.export_to_json("sample_data.json")
    
    print(f"   ✓ Generated {len(data['nodes'])} nodes and {len(data['relationships'])} relationships")
    
    # Step 2: Load data into Neo4j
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
            print("   You can start Neo4j with: docker run -p 7474:7474 -p 7687:7687 neo4j:latest")
            return
        
        # Clear existing data and load new data
        loader.clear_database()
        loader.load_from_json("sample_data.json")
        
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
    print("\nGenerated files:")
    print("  - sample_data.ttl (RDF in Turtle format)")
    print("  - sample_data.json (JSON format for Neo4j)")
    print("\nYou can now explore the data in Neo4j Browser at http://localhost:7474")

if __name__ == "__main__":
    main() 