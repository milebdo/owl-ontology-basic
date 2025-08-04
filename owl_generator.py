#!/usr/bin/env python3
"""
OWL Generator for RDF to Neo4j POC
Creates OWL ontologies programmatically and saves them as .owl files
"""

from rdflib import Graph, Namespace, Literal, URIRef
from rdflib.namespace import RDF, RDFS, OWL, XSD, FOAF
import json

class OWLGenerator:
    def __init__(self, base_uri="http://example.org/ontology"):
        self.g = Graph()
        self.base_uri = base_uri
        self.ns = Namespace(f"{base_uri}#")
        
        # Bind namespaces
        self.g.bind("", self.ns)
        self.g.bind("owl", OWL)
        self.g.bind("rdf", RDF)
        self.g.bind("rdfs", RDFS)
        self.g.bind("xsd", XSD)
        self.g.bind("foaf", FOAF)
        
        # Create ontology
        self.ontology_uri = URIRef(base_uri)
        self.g.add((self.ontology_uri, RDF.type, OWL.Ontology))
        
    def add_class(self, class_name, label=None, comment=None, superclass=None):
        """Add an OWL class to the ontology"""
        class_uri = self.ns[class_name]
        
        # Add class definition
        self.g.add((class_uri, RDF.type, OWL.Class))
        
        # Add label if provided
        if label:
            self.g.add((class_uri, RDFS.label, Literal(label)))
        
        # Add comment if provided
        if comment:
            self.g.add((class_uri, RDFS.comment, Literal(comment)))
        
        # Add superclass if provided
        if superclass:
            superclass_uri = self.ns[superclass]
            self.g.add((class_uri, RDFS.subClassOf, superclass_uri))
        
        return class_uri
    
    def add_object_property(self, property_name, label=None, domain=None, range=None, 
                           functional=False, inverse_functional=False, transitive=False, symmetric=False):
        """Add an OWL object property to the ontology"""
        property_uri = self.ns[property_name]
        
        # Add property definition
        self.g.add((property_uri, RDF.type, OWL.ObjectProperty))
        
        # Add label if provided
        if label:
            self.g.add((property_uri, RDFS.label, Literal(label)))
        
        # Add domain if provided
        if domain:
            domain_uri = self.ns[domain]
            self.g.add((property_uri, RDFS.domain, domain_uri))
        
        # Add range if provided
        if range:
            range_uri = self.ns[range]
            self.g.add((property_uri, RDFS.range, range_uri))
        
        # Add property characteristics
        if functional:
            self.g.add((property_uri, RDF.type, OWL.FunctionalProperty))
        if inverse_functional:
            self.g.add((property_uri, RDF.type, OWL.InverseFunctionalProperty))
        if transitive:
            self.g.add((property_uri, RDF.type, OWL.TransitiveProperty))
        if symmetric:
            self.g.add((property_uri, RDF.type, OWL.SymmetricProperty))
        
        return property_uri
    
    def add_data_property(self, property_name, label=None, domain=None, range_type=XSD.string):
        """Add an OWL data property to the ontology"""
        property_uri = self.ns[property_name]
        
        # Add property definition
        self.g.add((property_uri, RDF.type, OWL.DatatypeProperty))
        
        # Add label if provided
        if label:
            self.g.add((property_uri, RDFS.label, Literal(label)))
        
        # Add domain if provided
        if domain:
            domain_uri = self.ns[domain]
            self.g.add((property_uri, RDFS.domain, domain_uri))
        
        # Add range
        self.g.add((property_uri, RDFS.range, range_type))
        
        return property_uri
    
    def add_individual(self, individual_name, class_name, properties=None):
        """Add an OWL individual to the ontology"""
        individual_uri = self.ns[individual_name]
        class_uri = self.ns[class_name]
        
        # Add individual as instance of class
        self.g.add((individual_uri, RDF.type, class_uri))
        
        # Add properties if provided
        if properties:
            for prop_name, value in properties.items():
                if isinstance(value, (int, float)):
                    # Data property with literal value
                    prop_uri = self.ns[prop_name]
                    self.g.add((individual_uri, prop_uri, Literal(value)))
                elif isinstance(value, str) and value.startswith('#'):
                    # Object property with URI reference
                    prop_uri = self.ns[prop_name]
                    target_uri = self.ns[value[1:]]  # Remove # from value
                    self.g.add((individual_uri, prop_uri, target_uri))
                else:
                    # Data property with string value
                    prop_uri = self.ns[prop_name]
                    self.g.add((individual_uri, prop_uri, Literal(value)))
        
        return individual_uri
    
    def add_relationship(self, subject_name, property_name, object_name):
        """Add a relationship between two individuals"""
        subject_uri = self.ns[subject_name]
        property_uri = self.ns[property_name]
        object_uri = self.ns[object_name]
        
        self.g.add((subject_uri, property_uri, object_uri))
    
    def generate_sample_ontology(self):
        """Generate a sample OWL ontology"""
        
        # Add classes
        self.add_class("Person", "Person", "A human being")
        self.add_class("Organization", "Organization", "An organization or company")
        self.add_class("Project", "Project", "A project or initiative")
        self.add_class("Skill", "Skill", "A skill or competency")
        
        # Add object properties
        self.add_object_property("worksFor", "works for", "Person", "Organization")
        self.add_object_property("knows", "knows", "Person", "Person", symmetric=True)
        self.add_object_property("manages", "manages", "Person", "Project")
        self.add_object_property("hasSkill", "has skill", "Person", "Skill")
        self.add_object_property("colleague", "colleague", "Person", "Person", symmetric=True)
        
        # Add data properties
        self.add_data_property("name", "name", "Person", XSD.string)
        self.add_data_property("age", "age", "Person", XSD.integer)
        self.add_data_property("occupation", "occupation", "Person", XSD.string)
        self.add_data_property("city", "city", "Person", XSD.string)
        self.add_data_property("organizationName", "organization name", "Organization", XSD.string)
        self.add_data_property("projectName", "project name", "Project", XSD.string)
        self.add_data_property("skillName", "skill name", "Skill", XSD.string)
        
        # Add individuals
        # People
        self.add_individual("alice", "Person", {
            "name": "Alice Johnson",
            "age": 30,
            "occupation": "Software Engineer",
            "city": "San Francisco"
        })
        
        self.add_individual("bob", "Person", {
            "name": "Bob Smith",
            "age": 35,
            "occupation": "Data Scientist",
            "city": "New York"
        })
        
        self.add_individual("carol", "Person", {
            "name": "Carol Davis",
            "age": 28,
            "occupation": "Product Manager",
            "city": "San Francisco"
        })
        
        self.add_individual("david", "Person", {
            "name": "David Wilson",
            "age": 32,
            "occupation": "Software Engineer",
            "city": "Seattle"
        })
        
        # Organizations
        self.add_individual("acme_corp", "Organization", {
            "organizationName": "Acme Corporation"
        })
        
        self.add_individual("tech_inc", "Organization", {
            "organizationName": "Tech Innovations Inc"
        })
        
        # Projects
        self.add_individual("project_alpha", "Project", {
            "projectName": "Project Alpha"
        })
        
        self.add_individual("project_beta", "Project", {
            "projectName": "Project Beta"
        })
        
        # Skills
        self.add_individual("python_skill", "Skill", {
            "skillName": "Python Programming"
        })
        
        self.add_individual("ml_skill", "Skill", {
            "skillName": "Machine Learning"
        })
        
        # Add relationships
        # Work relationships
        self.add_relationship("alice", "worksFor", "acme_corp")
        self.add_relationship("carol", "worksFor", "acme_corp")
        self.add_relationship("bob", "worksFor", "tech_inc")
        self.add_relationship("david", "worksFor", "tech_inc")
        
        # Knowledge relationships
        self.add_relationship("alice", "knows", "bob")
        self.add_relationship("alice", "knows", "carol")
        self.add_relationship("bob", "knows", "carol")
        self.add_relationship("bob", "knows", "david")
        self.add_relationship("carol", "knows", "david")
        
        # Project management
        self.add_relationship("alice", "manages", "project_alpha")
        self.add_relationship("bob", "manages", "project_beta")
        
        # Skills
        self.add_relationship("alice", "hasSkill", "python_skill")
        self.add_relationship("bob", "hasSkill", "ml_skill")
        self.add_relationship("david", "hasSkill", "python_skill")
        
        # Colleague relationships
        self.add_relationship("alice", "colleague", "david")
        self.add_relationship("carol", "colleague", "david")
        
        return self.g
    
    def save_to_owl_file(self, filename="generated_ontology.owl"):
        """Save the ontology to an OWL file"""
        self.g.serialize(destination=filename, format="xml")
        print(f"OWL ontology saved to {filename}")
        print(f"Total triples: {len(self.g)}")
    
    def export_to_json(self, filename="generated_owl_data.json"):
        """Export the OWL data to Neo4j-compatible JSON format"""
        from owl_loader import OWLLoader
        
        # Create a temporary OWL loader to convert the generated graph
        loader = OWLLoader()
        loader.g = self.g  # Use our generated graph
        
        # Convert and save
        data = loader.save_to_json(filename)
        return data
    
    def print_statistics(self):
        """Print statistics about the generated ontology"""
        print("="*50)
        print("Generated OWL Ontology Statistics")
        print("="*50)
        print(f"Total triples: {len(self.g)}")
        
        # Count different types of triples
        classes = len(list(self.g.triples((None, RDF.type, OWL.Class))))
        individuals = len(list(self.g.triples((None, RDF.type, None)))) - classes
        object_properties = len(list(self.g.triples((None, RDF.type, OWL.ObjectProperty))))
        data_properties = len(list(self.g.triples((None, RDF.type, OWL.DatatypeProperty))))
        
        print(f"Classes: {classes}")
        print(f"Individuals: {individuals}")
        print(f"Object Properties: {object_properties}")
        print(f"Data Properties: {data_properties}")
        
        # Show some examples
        print("\nClasses found:")
        for s, p, o in self.g.triples((None, RDF.type, OWL.Class)):
            label = list(self.g.objects(s, RDFS.label))
            label_str = label[0] if label else str(s).split("#")[-1]
            print(f"  - {label_str}")
        
        print("\nIndividuals found:")
        count = 0
        for s, p, o in self.g.triples((None, RDF.type, None)):
            if o != OWL.Class and o != OWL.ObjectProperty and o != OWL.DatatypeProperty:
                if count < 5:  # Show first 5
                    name = list(self.g.objects(s, self.ns.name))
                    name_str = name[0] if name else str(s).split("#")[-1]
                    print(f"  - {name_str} (type: {str(o).split('#')[-1]})")
                    count += 1
                else:
                    break
        
        if individuals > 5:
            print(f"  ... and {individuals - 5} more")

def main():
    """Example usage of the OWL generator"""
    print("OWL Generator for RDF to Neo4j POC")
    print("="*50)
    
    # Create generator
    generator = OWLGenerator()
    
    # Generate sample ontology
    print("Generating sample OWL ontology...")
    generator.generate_sample_ontology()
    
    # Print statistics
    generator.print_statistics()
    
    # Save to OWL file
    generator.save_to_owl_file("generated_ontology.owl")
    
    # Export to JSON for Neo4j
    data = generator.export_to_json("generated_owl_data.json")
    
    print(f"\nGenerated files:")
    print(f"  - generated_ontology.owl (OWL file)")
    print(f"  - generated_owl_data.json (Neo4j format)")
    print(f"\nYou can now:")
    print(f"  1. Load the OWL file: python main_owl.py --mode owl --owl-file generated_ontology.owl")
    print(f"  2. Load the JSON directly: python main_owl.py --mode owl --owl-file generated_owl_data.json")

if __name__ == "__main__":
    main() 