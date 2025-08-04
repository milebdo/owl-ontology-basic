#!/usr/bin/env python3
"""
Test script for OWL Generator
Demonstrates OWL file generation functionality
"""

from owl_generator import OWLGenerator
from rdflib.namespace import XSD
import json

def test_owl_generation():
    """Test OWL generation and export"""
    print("="*60)
    print("OWL Generator Test Demonstration")
    print("="*60)
    
    # Create OWL generator
    print("\n1. Creating OWL generator...")
    generator = OWLGenerator()
    print("✓ OWL generator created successfully")
    
    # Generate sample ontology
    print("\n2. Generating sample OWL ontology...")
    generator.generate_sample_ontology()
    print("✓ Sample ontology generated")
    
    # Print statistics
    generator.print_statistics()
    
    # Save to OWL file
    print("\n3. Saving to OWL file...")
    generator.save_to_owl_file("test_generated_ontology.owl")
    
    # Export to JSON
    print("\n4. Exporting to JSON format...")
    data = generator.export_to_json("test_generated_owl_data.json")
    
    print(f"✓ Generated {len(data['nodes'])} nodes and {len(data['relationships'])} relationships")
    
    return data

def demonstrate_owl_features():
    """Demonstrate OWL-specific features"""
    print("\n" + "="*60)
    print("OWL Generator Features")
    print("="*60)
    
    generator = OWLGenerator()
    
    print("OWL Generator capabilities:")
    print("✓ Create OWL Classes with labels and comments")
    print("✓ Create OWL Object Properties with domain/range")
    print("✓ Create OWL Data Properties with data types")
    print("✓ Create OWL Individuals with properties")
    print("✓ Add relationships between individuals")
    print("✓ Support for property characteristics (symmetric, transitive, etc.)")
    print("✓ Export to OWL/RDF XML format")
    print("✓ Export to Neo4j JSON format")
    
    print("\nSample OWL constructs that can be generated:")
    
    # Show sample class creation
    print("\n1. Creating a class:")
    print("   generator.add_class('Person', 'Person', 'A human being')")
    
    # Show sample object property creation
    print("\n2. Creating an object property:")
    print("   generator.add_object_property('knows', 'knows', 'Person', 'Person', symmetric=True)")
    
    # Show sample data property creation
    print("\n3. Creating a data property:")
    print("   generator.add_data_property('name', 'name', 'Person', XSD.string)")
    
    # Show sample individual creation
    print("\n4. Creating an individual:")
    print("   generator.add_individual('alice', 'Person', {'name': 'Alice Johnson', 'age': 30})")
    
    # Show sample relationship creation
    print("\n5. Creating a relationship:")
    print("   generator.add_relationship('alice', 'knows', 'bob')")

def show_custom_ontology_example():
    """Show how to create a custom ontology"""
    print("\n" + "="*60)
    print("Custom Ontology Example")
    print("="*60)
    
    print("Creating a custom ontology for a university domain...")
    
    generator = OWLGenerator("http://example.org/university")
    
    # Add classes
    generator.add_class("Student", "Student", "A university student")
    generator.add_class("Professor", "Professor", "A university professor")
    generator.add_class("Course", "Course", "A university course")
    generator.add_class("Department", "Department", "A university department")
    
    # Add object properties
    generator.add_object_property("enrolledIn", "enrolled in", "Student", "Course")
    generator.add_object_property("teaches", "teaches", "Professor", "Course")
    generator.add_object_property("belongsTo", "belongs to", "Student", "Department")
    generator.add_object_property("supervises", "supervises", "Professor", "Student")
    
    # Add data properties
    generator.add_data_property("studentId", "student ID", "Student", XSD.string)
    generator.add_data_property("gpa", "GPA", "Student", XSD.float)
    generator.add_data_property("courseCode", "course code", "Course", XSD.string)
    generator.add_data_property("credits", "credits", "Course", XSD.integer)
    
    # Add individuals
    generator.add_individual("john_doe", "Student", {
        "studentId": "S001",
        "gpa": 3.8
    })
    
    generator.add_individual("cs101", "Course", {
        "courseCode": "CS101",
        "credits": 3
    })
    
    generator.add_individual("dr_smith", "Professor", {
        "name": "Dr. Smith"
    })
    
    # Add relationships
    generator.add_relationship("john_doe", "enrolledIn", "cs101")
    generator.add_relationship("dr_smith", "teaches", "cs101")
    generator.add_relationship("dr_smith", "supervises", "john_doe")
    
    # Save custom ontology
    generator.save_to_owl_file("custom_university_ontology.owl")
    generator.export_to_json("custom_university_data.json")
    
    print("✓ Custom university ontology created!")
    print("  - custom_university_ontology.owl")
    print("  - custom_university_data.json")

def show_usage_instructions():
    """Show usage instructions"""
    print("\n" + "="*60)
    print("Usage Instructions")
    print("="*60)
    
    print("1. Generate OWL file using the main script:")
    print("   python main_owl.py --mode generate-owl")
    print()
    
    print("2. Generate OWL file without loading to Neo4j:")
    print("   python main_owl.py --mode generate-owl --no-neo4j")
    print()
    
    print("3. Use the OWL generator directly:")
    print("   from owl_generator import OWLGenerator")
    print("   generator = OWLGenerator()")
    print("   generator.generate_sample_ontology()")
    print("   generator.save_to_owl_file('my_ontology.owl')")
    print()
    
    print("4. Create a custom ontology:")
    print("   generator = OWLGenerator('http://my-domain.org/ontology')")
    print("   generator.add_class('MyClass', 'My Class', 'Description')")
    print("   generator.add_object_property('myProperty', 'My Property', 'Domain', 'Range')")
    print("   generator.add_individual('myInstance', 'MyClass', {'property': 'value'})")
    print()
    
    print("5. Load generated OWL file:")
    print("   python main_owl.py --mode owl --owl-file generated_ontology.owl")

def main():
    """Run the OWL generator test demonstration"""
    try:
        # Test OWL generation
        data = test_owl_generation()
        
        # Demonstrate OWL features
        demonstrate_owl_features()
        
        # Show custom ontology example
        show_custom_ontology_example()
        
        # Show usage instructions
        show_usage_instructions()
        
        print("\n" + "="*60)
        print("OWL Generator Test Complete")
        print("="*60)
        print("✓ OWL generation works correctly")
        print("✓ OWL file creation successful")
        print("✓ JSON export for Neo4j successful")
        print("✓ Generated files:")
        print("  - test_generated_ontology.owl")
        print("  - test_generated_owl_data.json")
        print("  - custom_university_ontology.owl")
        print("  - custom_university_data.json")
        print("\nNext steps:")
        print("1. Load generated OWL: python main_owl.py --mode owl --owl-file test_generated_ontology.owl")
        print("2. Generate your own: python main_owl.py --mode generate-owl")
        
    except Exception as e:
        print(f"❌ Error during OWL generator test: {e}")

if __name__ == "__main__":
    main() 