#!/usr/bin/env python3
"""
Neo4j Loader for RDF Data
Loads RDF data into Neo4j as nodes and relationships
"""

from neo4j import GraphDatabase
import json
import logging

class Neo4jLoader:
    def __init__(self, uri="bolt://localhost:7687", user="neo4j", password="password"):
        self.driver = GraphDatabase.driver(uri, auth=(user, password))
        self.logger = self._setup_logging()
    
    def _setup_logging(self):
        """Setup logging configuration"""
        logging.basicConfig(level=logging.INFO)
        return logging.getLogger(__name__)
    
    def close(self):
        """Close the database connection"""
        self.driver.close()
    
    def clear_database(self):
        """Clear all data from the database"""
        with self.driver.session() as session:
            session.run("MATCH (n) DETACH DELETE n")
            self.logger.info("Database cleared")
    
    def load_from_json(self, json_file="sample_data.json"):
        """Load data from JSON file into Neo4j"""
        try:
            with open(json_file, 'r') as f:
                data = json.load(f)
            
            with self.driver.session() as session:
                # Create nodes
                for node in data["nodes"]:
                    self._create_node(session, node)
                
                # Create relationships
                for rel in data["relationships"]:
                    self._create_relationship(session, rel)
                
            self.logger.info(f"Successfully loaded {len(data['nodes'])} nodes and {len(data['relationships'])} relationships")
            
        except FileNotFoundError:
            self.logger.error(f"File {json_file} not found")
        except Exception as e:
            self.logger.error(f"Error loading data: {e}")
    
    def _create_node(self, session, node_data):
        """Create a node in Neo4j"""
        query = (
            f"CREATE (n:{':'.join(node_data['labels'])} {{"
            f"id: $id"
        )
        
        params = {"id": node_data["id"]}
        
        # Add properties
        for key, value in node_data["properties"].items():
            query += f", {key}: ${key}"
            params[key] = value
        
        query += "})"
        
        session.run(query, params)
        self.logger.debug(f"Created node: {node_data['id']}")
    
    def _create_relationship(self, session, rel_data):
        """Create a relationship in Neo4j"""
        query = (
            f"MATCH (a {{id: $start_id}}), (b {{id: $end_id}}) "
            f"CREATE (a)-[r:{rel_data['type'].upper()}]->(b)"
        )
        
        params = {
            "start_id": rel_data["start"],
            "end_id": rel_data["end"]
        }
        
        session.run(query, params)
        self.logger.debug(f"Created relationship: {rel_data['start']} -[{rel_data['type']}]-> {rel_data['end']}")
    
    def query_data(self, query):
        """Execute a Cypher query and return results"""
        with self.driver.session() as session:
            result = session.run(query)
            return [record.data() for record in result]
    
    def get_statistics(self):
        """Get database statistics"""
        stats = {}
        
        # Count nodes by label
        node_query = "MATCH (n) RETURN labels(n) as labels, count(n) as count"
        node_results = self.query_data(node_query)
        stats["nodes"] = node_results
        
        # Count relationships by type
        rel_query = "MATCH ()-[r]->() RETURN type(r) as type, count(r) as count"
        rel_results = self.query_data(rel_query)
        stats["relationships"] = rel_results
        
        return stats
    
    def run_sample_queries(self):
        """Run some sample queries to demonstrate the data"""
        queries = [
            {
                "name": "All People",
                "query": "MATCH (p:Person) RETURN p.name as name, p.occupation as occupation, p.city as city"
            },
            {
                "name": "People in San Francisco",
                "query": "MATCH (p:Person) WHERE p.city = 'San Francisco' RETURN p.name as name, p.occupation as occupation"
            },
            {
                "name": "Knowledge Network",
                "query": "MATCH (p1:Person)-[:KNOWS]->(p2:Person) RETURN p1.name as knows, p2.name as known_by"
            },
            {
                "name": "Colleagues",
                "query": "MATCH (p1:Person)-[:COLLEAGUE]->(p2:Person) RETURN p1.name as colleague1, p2.name as colleague2"
            },
            {
                "name": "People who know each other",
                "query": """
                MATCH (p1:Person)-[:KNOWS]->(p2:Person)
                MATCH (p2:Person)-[:KNOWS]->(p1:Person)
                RETURN p1.name as person1, p2.name as person2
                """
            }
        ]
        
        print("\n" + "="*50)
        print("SAMPLE QUERIES RESULTS")
        print("="*50)
        
        for query_info in queries:
            print(f"\n{query_info['name']}:")
            print("-" * 30)
            results = self.query_data(query_info['query'])
            for result in results:
                print(result)

if __name__ == "__main__":
    # Example usage
    loader = Neo4jLoader()
    
    try:
        # Clear existing data
        loader.clear_database()
        
        # Load data from JSON
        loader.load_from_json()
        
        # Get statistics
        stats = loader.get_statistics()
        print("\nDatabase Statistics:")
        print(f"Nodes: {stats['nodes']}")
        print(f"Relationships: {stats['relationships']}")
        
        # Run sample queries
        loader.run_sample_queries()
        
    finally:
        loader.close() 