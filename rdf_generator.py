#!/usr/bin/env python3
"""
Simple RDF Generator for Neo4j POC
Creates sample RDF data about people and their relationships
"""

from rdflib import Graph, Namespace, Literal, URIRef
from rdflib.namespace import RDF, RDFS, FOAF, XSD
import json

class RDFGenerator:
    def __init__(self):
        self.g = Graph()
        self.ns = Namespace("http://example.org/onto/")
        self.g.bind("ex", self.ns)
        self.g.bind("foaf", FOAF)
        self.g.bind("rdfs", RDFS)
        
    def generate_sample_data(self):
        """Generate sample RDF data about people and their relationships"""
        
        # Create some sample people
        people = [
            {
                "id": "person1",
                "name": "Alice Johnson",
                "age": 30,
                "occupation": "Software Engineer",
                "city": "San Francisco"
            },
            {
                "id": "person2", 
                "name": "Bob Smith",
                "age": 35,
                "occupation": "Data Scientist",
                "city": "New York"
            },
            {
                "id": "person3",
                "name": "Carol Davis",
                "age": 28,
                "occupation": "Product Manager",
                "city": "San Francisco"
            },
            {
                "id": "person4",
                "name": "David Wilson",
                "age": 32,
                "occupation": "Software Engineer",
                "city": "Seattle"
            }
        ]
        
        # Add people to the graph
        for person in people:
            person_uri = self.ns[person["id"]]
            
            # Add person as instance of Person class
            self.g.add((person_uri, RDF.type, self.ns.Person))
            
            # Add properties
            self.g.add((person_uri, FOAF.name, Literal(person["name"])))
            self.g.add((person_uri, self.ns.age, Literal(person["age"], datatype=XSD.integer)))
            self.g.add((person_uri, self.ns.occupation, Literal(person["occupation"])))
            self.g.add((person_uri, self.ns.city, Literal(person["city"])))
        
        # Add relationships
        relationships = [
            ("person1", "person2", "knows"),
            ("person1", "person3", "knows"),
            ("person2", "person3", "knows"),
            ("person2", "person4", "knows"),
            ("person1", "person4", "colleague"),
            ("person3", "person4", "colleague")
        ]
        
        for rel in relationships:
            subject_uri = self.ns[rel[0]]
            object_uri = self.ns[rel[1]]
            relationship_uri = self.ns[rel[2]]
            
            self.g.add((subject_uri, relationship_uri, object_uri))
        
        # Add class definitions
        self.g.add((self.ns.Person, RDF.type, RDFS.Class))
        self.g.add((self.ns.Person, RDFS.label, Literal("Person")))
        
        self.g.add((self.ns.knows, RDF.type, RDF.Property))
        self.g.add((self.ns.knows, RDFS.label, Literal("knows")))
        
        self.g.add((self.ns.colleague, RDF.type, RDF.Property))
        self.g.add((self.ns.colleague, RDFS.label, Literal("colleague")))
        
        return self.g
    
    def save_to_file(self, filename="sample_data.ttl"):
        """Save the RDF graph to a Turtle file"""
        self.g.serialize(destination=filename, format="turtle")
        print(f"RDF data saved to {filename}")
    
    def export_to_json(self, filename="sample_data.json"):
        """Export RDF data in a JSON format suitable for Neo4j"""
        data = {
            "nodes": [],
            "relationships": []
        }
        
        # Extract nodes (people)
        for s, p, o in self.g.triples((None, RDF.type, self.ns.Person)):
            person_data = {"id": str(s).split("/")[-1], "labels": ["Person"], "properties": {}}
            
            # Get person properties (excluding relationships)
            for s2, p2, o2 in self.g.triples((s, None, None)):
                if p2 != RDF.type and str(p2) not in [str(self.ns.knows), str(self.ns.colleague)]:
                    prop_name = str(p2).split("/")[-1]
                    person_data["properties"][prop_name] = str(o2)
            
            data["nodes"].append(person_data)
        
        # Extract relationships
        for s, p, o in self.g.triples((None, None, None)):
            if str(p) in [str(self.ns.knows), str(self.ns.colleague)]:
                rel_data = {
                    "start": str(s).split("/")[-1],
                    "end": str(o).split("/")[-1],
                    "type": str(p).split("/")[-1],
                    "properties": {}
                }
                data["relationships"].append(rel_data)
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        
        print(f"JSON data saved to {filename}")
        return data

if __name__ == "__main__":
    generator = RDFGenerator()
    generator.generate_sample_data()
    generator.save_to_file()
    generator.export_to_json() 