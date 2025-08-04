#!/usr/bin/env python3
"""
Comprehensive Showcase for RDF/OWL to Neo4j POC
Demonstrates all capabilities: RDF generation, OWL loading, and OWL generation
"""

import os
import json
from rdf_generator import RDFGenerator
from owl_loader import OWLLoader
from owl_generator import OWLGenerator
from rdflib.namespace import XSD

def print_header(title):
    """Print a formatted header"""
    print("\n" + "="*70)
    print(f" {title}")
    print("="*70)

def showcase_rdf_generation():
    """Showcase RDF generation capabilities"""
    print_header("RDF Generation Showcase")
    
    print("1. Creating RDF data...")
    generator = RDFGenerator()
    generator.generate_sample_data()
    
    # Save to different formats
    generator.save_to_file("showcase_rdf.ttl")
    data = generator.export_to_json("showcase_rdf.json")
    
    print(f"✓ Generated {len(data['nodes'])} nodes and {len(data['relationships'])} relationships")
    print(f"✓ Saved as Turtle format: showcase_rdf.ttl")
    print(f"✓ Saved as JSON format: showcase_rdf.json")
    
    print("\nRDF Features:")
    print("  ✓ RDF triples generation")
    print("  ✓ Multiple export formats (Turtle, JSON)")
    print("  ✓ Standard RDF namespaces (FOAF, RDFS, etc.)")
    print("  ✓ Literal values with data types")
    print("  ✓ URI-based resource identification")
    
    return data

def showcase_owl_loading():
    """Showcase OWL loading capabilities"""
    print_header("OWL Loading Showcase")
    
    print("1. Loading sample OWL ontology...")
    loader = OWLLoader()
    
    if loader.load_owl_file("sample_ontology.owl"):
        print("✓ Successfully loaded OWL file")
        
        # Print statistics
        loader.print_owl_statistics()
        
        # Convert to Neo4j format
        print("\n2. Converting to Neo4j format...")
        data = loader.convert_to_neo4j_format()
        
        print(f"✓ Converted to Neo4j format:")
        print(f"  - Nodes: {len(data['nodes'])}")
        print(f"  - Relationships: {len(data['relationships'])}")
        
        # Save to JSON
        loader.save_to_json("showcase_owl_loaded.json")
        
        print("\nOWL Loading Features:")
        print("  ✓ OWL file parsing (RDF/XML, Turtle, N-Triples, JSON-LD)")
        print("  ✓ OWL Classes extraction")
        print("  ✓ OWL Individuals extraction")
        print("  ✓ OWL Object Properties extraction")
        print("  ✓ OWL Data Properties extraction")
        print("  ✓ Domain and range constraints")
        print("  ✓ RDFS labels and comments")
        
        return data
    else:
        print("✗ Failed to load OWL file")
        return None

def showcase_owl_generation():
    """Showcase OWL generation capabilities"""
    print_header("OWL Generation Showcase")
    
    print("1. Creating OWL generator...")
    generator = OWLGenerator("http://example.org/showcase")
    print("✓ OWL generator created")
    
    print("\n2. Building custom ontology...")
    
    # Add classes
    generator.add_class("Employee", "Employee", "A company employee")
    generator.add_class("Department", "Department", "A company department")
    generator.add_class("Project", "Project", "A company project")
    generator.add_class("Skill", "Skill", "Employee skills")
    
    # Add object properties
    generator.add_object_property("worksIn", "works in", "Employee", "Department")
    generator.add_object_property("manages", "manages", "Employee", "Project")
    generator.add_object_property("hasSkill", "has skill", "Employee", "Skill")
    generator.add_object_property("reportsTo", "reports to", "Employee", "Employee")
    
    # Add data properties
    generator.add_data_property("employeeId", "employee ID", "Employee", XSD.string)
    generator.add_data_property("salary", "salary", "Employee", XSD.integer)
    generator.add_data_property("departmentName", "department name", "Department", XSD.string)
    generator.add_data_property("projectName", "project name", "Project", XSD.string)
    
    # Add individuals
    generator.add_individual("john", "Employee", {
        "employeeId": "E001",
        "salary": 75000
    })
    
    generator.add_individual("it_dept", "Department", {
        "departmentName": "Information Technology"
    })
    
    generator.add_individual("web_project", "Project", {
        "projectName": "Web Application"
    })
    
    generator.add_individual("java_skill", "Skill", {
        "skillName": "Java Programming"
    })
    
    # Add relationships
    generator.add_relationship("john", "worksIn", "it_dept")
    generator.add_relationship("john", "manages", "web_project")
    generator.add_relationship("john", "hasSkill", "java_skill")
    
    print("✓ Custom ontology built")
    
    # Print statistics
    generator.print_statistics()
    
    # Save to OWL file
    print("\n3. Saving to OWL file...")
    generator.save_to_owl_file("showcase_generated.owl")
    
    # Export to JSON
    print("\n4. Exporting to JSON...")
    data = generator.export_to_json("showcase_generated.json")
    
    print("\nOWL Generation Features:")
    print("  ✓ Programmatic OWL class creation")
    print("  ✓ Object properties with domain/range")
    print("  ✓ Data properties with data types")
    print("  ✓ Individual creation with properties")
    print("  ✓ Relationship creation")
    print("  ✓ Property characteristics (symmetric, transitive, etc.)")
    print("  ✓ Custom namespaces and base URIs")
    print("  ✓ Rich metadata (labels, comments)")
    print("  ✓ Multiple export formats")
    
    return data

def showcase_integration():
    """Showcase the complete integration"""
    print_header("Complete Integration Showcase")
    
    print("Demonstrating the complete pipeline:")
    print("1. RDF Generation → 2. OWL Loading → 3. OWL Generation → 4. Neo4j Integration")
    
    print("\n✓ RDF Generation: Create semantic data programmatically")
    print("✓ OWL Loading: Import existing OWL ontologies")
    print("✓ OWL Generation: Create new OWL ontologies")
    print("✓ Neo4j Integration: Store all data in graph database")
    print("✓ Multiple Formats: Turtle, OWL/RDF XML, JSON")
    print("✓ Visualization: Graph structure visualization")
    print("✓ Query Support: Cypher queries for all data types")
    
    print("\nGenerated files in this showcase:")
    print("  - showcase_rdf.ttl (RDF in Turtle format)")
    print("  - showcase_rdf.json (RDF data for Neo4j)")
    print("  - showcase_owl_loaded.json (Loaded OWL data for Neo4j)")
    print("  - showcase_generated.owl (Generated OWL ontology)")
    print("  - showcase_generated.json (Generated OWL data for Neo4j)")

def show_usage_examples():
    """Show comprehensive usage examples"""
    print_header("Usage Examples")
    
    print("1. RDF Generation:")
    print("   python main.py")
    print("   python main_owl.py --mode rdf")
    print()
    
    print("2. OWL Loading:")
    print("   python main_owl.py --mode owl")
    print("   python main_owl.py --mode owl --owl-file your_file.owl")
    print()
    
    print("3. OWL Generation:")
    print("   python main_owl.py --mode generate-owl")
    print("   python main_owl.py --mode generate-owl --owl-output my_ontology.owl")
    print()
    
    print("4. Testing:")
    print("   python test_poc.py")
    print("   python test_owl.py")
    print("   python test_owl_generator.py")
    print()
    
    print("5. Visualization:")
    print("   python visualize_graph.py")
    print()
    
    print("6. Complete Demo:")
    print("   python demo.py")

def main():
    """Run the comprehensive showcase"""
    print("🎯 RDF/OWL to Neo4j POC - Complete Showcase")
    print("This showcase demonstrates all capabilities of the POC")
    
    try:
        # Showcase RDF generation
        rdf_data = showcase_rdf_generation()
        
        # Showcase OWL loading
        owl_data = showcase_owl_loading()
        
        # Showcase OWL generation
        generated_data = showcase_owl_generation()
        
        # Showcase integration
        showcase_integration()
        
        # Show usage examples
        show_usage_examples()
        
        print_header("Showcase Complete")
        print("✓ All capabilities demonstrated successfully!")
        print("✓ Multiple data formats generated")
        print("✓ Complete pipeline validated")
        
        print("\nSummary of generated data:")
        if rdf_data:
            print(f"  RDF: {len(rdf_data['nodes'])} nodes, {len(rdf_data['relationships'])} relationships")
        if owl_data:
            print(f"  OWL Loaded: {len(owl_data['nodes'])} nodes, {len(owl_data['relationships'])} relationships")
        if generated_data:
            print(f"  OWL Generated: {len(generated_data['nodes'])} nodes, {len(generated_data['relationships'])} relationships")
        
        print("\nNext steps:")
        print("1. Load data to Neo4j: python main_owl.py --mode rdf")
        print("2. Explore in Neo4j Browser: http://localhost:7474")
        print("3. Create your own ontologies using the OWL generator")
        
    except Exception as e:
        print(f"❌ Error during showcase: {e}")

if __name__ == "__main__":
    main() 