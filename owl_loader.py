#!/usr/bin/env python3
"""
OWL Loader for RDF to Neo4j POC
Loads OWL files and converts them to Neo4j-compatible format
"""

from rdflib import Graph, Namespace
from rdflib.namespace import RDF, RDFS, OWL, XSD
import json
import logging

class OWLLoader:
    def __init__(self):
        self.g = Graph()
        self.logger = self._setup_logging()
        
    def _setup_logging(self):
        """Setup logging configuration"""
        logging.basicConfig(level=logging.INFO)
        return logging.getLogger(__name__)
    
    def load_owl_file(self, owl_file_path):
        """Load an OWL file and parse it"""
        try:
            # Try to parse the file - rdflib can handle various formats
            self.g.parse(owl_file_path)
            self.logger.info(f"Successfully loaded OWL file: {owl_file_path}")
            self.logger.info(f"Total triples: {len(self.g)}")
            return True
        except Exception as e:
            self.logger.error(f"Error loading OWL file {owl_file_path}: {e}")
            return False
    
    def extract_classes(self):
        """Extract OWL classes from the graph"""
        classes = []
        
        # Find all OWL classes
        for s, p, o in self.g.triples((None, RDF.type, OWL.Class)):
            class_info = {
                "uri": str(s),
                "id": str(s).split("/")[-1] if "/" in str(s) else str(s),
                "type": "Class",
                "properties": {}
            }
            
            # Get class properties
            for s2, p2, o2 in self.g.triples((s, None, None)):
                if p2 != RDF.type:
                    prop_name = str(p2).split("/")[-1] if "/" in str(p2) else str(p2)
                    class_info["properties"][prop_name] = str(o2)
            
            classes.append(class_info)
        
        return classes
    
    def extract_individuals(self):
        """Extract OWL individuals (instances) from the graph"""
        individuals = []
        
        # Find all individuals (instances of classes)
        for s, p, o in self.g.triples((None, RDF.type, None)):
            if o != OWL.Class and o != RDFS.Class:  # Skip class definitions
                individual_info = {
                    "uri": str(s),
                    "id": str(s).split("/")[-1] if "/" in str(s) else str(s),
                    "type": str(o).split("/")[-1] if "/" in str(o) else str(o),
                    "properties": {}
                }
                
                # Get individual properties
                for s2, p2, o2 in self.g.triples((s, None, None)):
                    if p2 != RDF.type:
                        prop_name = str(p2).split("/")[-1] if "/" in str(p2) else str(p2)
                        individual_info["properties"][prop_name] = str(o2)
                
                individuals.append(individual_info)
        
        return individuals
    
    def extract_object_properties(self):
        """Extract OWL object properties (relationships)"""
        relationships = []
        
        # Find all object properties
        for s, p, o in self.g.triples((None, RDF.type, OWL.ObjectProperty)):
            # Find instances of this property
            for s2, p2, o2 in self.g.triples((None, s, None)):
                rel_info = {
                    "start": str(s2).split("/")[-1] if "/" in str(s2) else str(s2),
                    "end": str(o2).split("/")[-1] if "/" in str(o2) else str(o2),
                    "type": str(s).split("/")[-1] if "/" in str(s) else str(s),
                    "properties": {}
                }
                relationships.append(rel_info)
        
        return relationships
    
    def extract_data_properties(self):
        """Extract OWL data properties"""
        data_properties = []
        
        for s, p, o in self.g.triples((None, RDF.type, OWL.DatatypeProperty)):
            prop_info = {
                "uri": str(s),
                "id": str(s).split("/")[-1] if "/" in str(s) else str(s),
                "type": "DatatypeProperty",
                "properties": {}
            }
            
            # Get property characteristics
            for s2, p2, o2 in self.g.triples((s, None, None)):
                if p2 != RDF.type:
                    prop_name = str(p2).split("/")[-1] if "/" in str(p2) else str(p2)
                    prop_info["properties"][prop_name] = str(o2)
            
            data_properties.append(prop_info)
        
        return data_properties
    
    def convert_to_neo4j_format(self):
        """Convert OWL data to Neo4j-compatible JSON format"""
        data = {
            "nodes": [],
            "relationships": []
        }
        
        # Add classes as nodes
        classes = self.extract_classes()
        for cls in classes:
            node_data = {
                "id": cls["id"],
                "labels": ["Class", cls["type"]],
                "properties": cls["properties"]
            }
            data["nodes"].append(node_data)
        
        # Add individuals as nodes
        individuals = self.extract_individuals()
        for ind in individuals:
            node_data = {
                "id": ind["id"],
                "labels": ["Individual", ind["type"]],
                "properties": ind["properties"]
            }
            data["nodes"].append(node_data)
        
        # Add data properties as nodes
        data_properties = self.extract_data_properties()
        for prop in data_properties:
            node_data = {
                "id": prop["id"],
                "labels": ["DatatypeProperty", prop["type"]],
                "properties": prop["properties"]
            }
            data["nodes"].append(node_data)
        
        # Add relationships
        relationships = self.extract_object_properties()
        data["relationships"].extend(relationships)
        
        return data
    
    def save_to_json(self, filename="owl_data.json"):
        """Save the converted data to JSON file"""
        data = self.convert_to_neo4j_format()
        
        with open(filename, 'w') as f:
            json.dump(data, f, indent=2)
        
        self.logger.info(f"OWL data converted and saved to {filename}")
        self.logger.info(f"Generated {len(data['nodes'])} nodes and {len(data['relationships'])} relationships")
        
        return data
    
    def print_owl_statistics(self):
        """Print statistics about the OWL data"""
        print("="*50)
        print("OWL File Statistics")
        print("="*50)
        print(f"Total triples: {len(self.g)}")
        
        classes = self.extract_classes()
        individuals = self.extract_individuals()
        data_properties = self.extract_data_properties()
        relationships = self.extract_object_properties()
        
        print(f"Classes: {len(classes)}")
        print(f"Individuals: {len(individuals)}")
        print(f"Data Properties: {len(data_properties)}")
        print(f"Object Properties (relationships): {len(relationships)}")
        
        if classes:
            print("\nClasses found:")
            for cls in classes[:5]:  # Show first 5
                print(f"  - {cls['id']}")
            if len(classes) > 5:
                print(f"  ... and {len(classes) - 5} more")
        
        if individuals:
            print("\nIndividuals found:")
            for ind in individuals[:5]:  # Show first 5
                print(f"  - {ind['id']} (type: {ind['type']})")
            if len(individuals) > 5:
                print(f"  ... and {len(individuals) - 5} more")

def main():
    """Example usage"""
    loader = OWLLoader()
    
    # Example: Load an OWL file
    # loader.load_owl_file("example.owl")
    # loader.print_owl_statistics()
    # loader.save_to_json()
    
    print("OWL Loader for RDF to Neo4j POC")
    print("Usage:")
    print("  loader = OWLLoader()")
    print("  loader.load_owl_file('your_file.owl')")
    print("  loader.save_to_json('output.json')")

if __name__ == "__main__":
    main() 