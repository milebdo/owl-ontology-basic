#!/usr/bin/env python3
"""
Test script for OWL to Neo4j POC
Demonstrates OWL file loading and conversion
"""

from owl_loader import OWLLoader
import json

def test_owl_loading():
    """Test OWL file loading and conversion"""
    print("="*60)
    print("OWL to Neo4j POC - Test Demonstration")
    print("="*60)
    
    # Test with sample ontology
    print("\n1. Loading sample OWL ontology...")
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
        
        # Show node types
        node_types = {}
        for node in data['nodes']:
            for label in node['labels']:
                node_types[label] = node_types.get(label, 0) + 1
        
        print("\nNode types:")
        for node_type, count in node_types.items():
            print(f"  - {node_type}: {count}")
        
        # Show relationship types
        rel_types = {}
        for rel in data['relationships']:
            rel_type = rel['type']
            rel_types[rel_type] = rel_types.get(rel_type, 0) + 1
        
        print("\nRelationship types:")
        for rel_type, count in rel_types.items():
            print(f"  - {rel_type}: {count}")
        
        # Save to JSON
        print("\n3. Saving to JSON...")
        loader.save_to_json("owl_data.json")
        
        # Show sample data
        print("\n4. Sample data:")
        print("Classes:")
        for node in data['nodes']:
            if 'Class' in node['labels']:
                print(f"  - {node['id']}")
        
        print("\nIndividuals:")
        for node in data['nodes']:
            if 'Individual' in node['labels']:
                props = node['properties']
                name = props.get('label', props.get('name', node['id']))
                print(f"  - {name} (type: {node['labels'][1]})")
        
        print("\nRelationships:")
        for rel in data['relationships'][:5]:  # Show first 5
            print(f"  - {rel['start']} -[{rel['type']}]-> {rel['end']}")
        
        if len(data['relationships']) > 5:
            print(f"  ... and {len(data['relationships']) - 5} more")
        
        return data
    else:
        print("✗ Failed to load OWL file")
        return None

def demonstrate_owl_features():
    """Demonstrate OWL-specific features"""
    print("\n" + "="*60)
    print("OWL Features Demonstration")
    print("="*60)
    
    loader = OWLLoader()
    loader.load_owl_file("sample_ontology.owl")
    
    print("OWL-specific features supported:")
    print("✓ OWL Classes (converted to Neo4j nodes)")
    print("✓ OWL Individuals (converted to Neo4j nodes)")
    print("✓ OWL Object Properties (converted to Neo4j relationships)")
    print("✓ OWL Data Properties (converted to Neo4j node properties)")
    print("✓ OWL Ontology structure preservation")
    print("✓ RDFS labels and comments")
    print("✓ Domain and range constraints")
    
    print("\nSample OWL constructs found:")
    
    # Show classes
    classes = loader.extract_classes()
    if classes:
        print(f"Classes: {len(classes)}")
        for cls in classes:
            print(f"  - {cls['id']}")
    
    # Show object properties
    obj_props = loader.extract_object_properties()
    if obj_props:
        print(f"Object Properties: {len(obj_props)}")
        for prop in obj_props:
            print(f"  - {prop['type']}")
    
    # Show data properties
    data_props = loader.extract_data_properties()
    if data_props:
        print(f"Data Properties: {len(data_props)}")
        for prop in data_props:
            print(f"  - {prop['id']}")

def show_usage_instructions():
    """Show usage instructions"""
    print("\n" + "="*60)
    print("Usage Instructions")
    print("="*60)
    
    print("1. Load your own OWL file:")
    print("   python main_owl.py --mode owl --owl-file your_ontology.owl")
    print()
    
    print("2. Generate JSON without loading to Neo4j:")
    print("   python main_owl.py --mode owl --no-neo4j")
    print()
    
    print("3. Use the OWL loader directly:")
    print("   from owl_loader import OWLLoader")
    print("   loader = OWLLoader()")
    print("   loader.load_owl_file('your_file.owl')")
    print("   data = loader.save_to_json('output.json')")
    print()
    
    print("4. Supported OWL file formats:")
    print("   - RDF/XML (.owl, .rdf)")
    print("   - Turtle (.ttl)")
    print("   - N-Triples (.nt)")
    print("   - JSON-LD (.jsonld)")

def main():
    """Run the OWL test demonstration"""
    try:
        # Test OWL loading
        data = test_owl_loading()
        
        if data:
            # Demonstrate OWL features
            demonstrate_owl_features()
            
            # Show usage instructions
            show_usage_instructions()
            
            print("\n" + "="*60)
            print("OWL Test Complete")
            print("="*60)
            print("✓ OWL file loading works correctly")
            print("✓ Conversion to Neo4j format successful")
            print("✓ Generated file: owl_data.json")
            print("\nNext steps:")
            print("1. Load to Neo4j: python main_owl.py --mode owl")
            print("2. Use your own OWL file: python main_owl.py --mode owl --owl-file your_file.owl")
        
    except Exception as e:
        print(f"❌ Error during OWL test: {e}")

if __name__ == "__main__":
    main() 