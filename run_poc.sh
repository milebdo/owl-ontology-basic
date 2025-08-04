#!/bin/bash

# RDF to Neo4j POC Runner Script

echo "=========================================="
echo "RDF to Neo4j Proof of Concept"
echo "=========================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.7+ first."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is not installed. Please install pip first."
    exit 1
fi

# Install dependencies
echo "📦 Installing Python dependencies..."
pip3 install -r requirements.txt

# Check if Docker is installed
if command -v docker &> /dev/null; then
    echo "🐳 Docker found. Starting Neo4j with Docker Compose..."
    
    # Start Neo4j with docker-compose
    docker-compose up -d
    
    # Wait for Neo4j to be ready
    echo "⏳ Waiting for Neo4j to start..."
    sleep 10
    
    # Check if Neo4j is running
    if curl -s http://localhost:7474 > /dev/null; then
        echo "✅ Neo4j is running at http://localhost:7474"
    else
        echo "⚠️  Neo4j might still be starting. Please wait a moment..."
        sleep 10
    fi
else
    echo "⚠️  Docker not found. Please ensure Neo4j is running manually."
    echo "   You can start Neo4j with: docker run -p 7474:7474 -p 7687:7687 -e NEO4J_AUTH=neo4j/password neo4j:latest"
fi

# Run the POC
echo "🚀 Running RDF to Neo4j POC..."
python3 main.py

echo ""
echo "=========================================="
echo "POC completed!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Open Neo4j Browser at: http://localhost:7474"
echo "2. Login with username: neo4j, password: password"
echo "3. Run Cypher queries to explore the data"
echo ""
echo "Sample queries:"
echo "  MATCH (p:Person) RETURN p"
echo "  MATCH (p1:Person)-[:KNOWS]->(p2:Person) RETURN p1.name, p2.name"
echo ""
echo "To stop Neo4j (if using Docker):"
echo "  docker-compose down" 