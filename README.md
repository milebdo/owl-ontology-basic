# RDF/OWL to Neo4j Proof of Concept

This project demonstrates how to generate RDF (Resource Description Framework) data, create OWL (Web Ontology Language) ontologies, and load OWL files into Neo4j graph database. It provides a complete pipeline from RDF/OWL processing to Neo4j storage with sample queries.

## Features

- **RDF Generation**: Creates sample RDF data about people and their relationships
- **OWL Generation**: Programmatically creates OWL ontologies and saves them as .owl files
- **OWL File Support**: Loads and processes OWL ontology files
- **Neo4j Integration**: Loads RDF/OWL data into Neo4j as nodes and relationships
- **Sample Queries**: Demonstrates various Cypher queries on the loaded data
- **Multiple Formats**: Exports data in both Turtle (TTL) and JSON formats
- **Graph Visualization**: Visual representation of the data structure

## Project Structure

```
.
├── rdf_generator.py      # RDF data generator
├── owl_generator.py      # OWL ontology generator
├── owl_loader.py         # OWL file loader and converter
├── neo4j_loader.py       # Neo4j data loader
├── main.py              # Main orchestration script (RDF mode)
├── main_owl.py          # Enhanced main script (RDF + OWL modes)
├── test_poc.py          # Test script for RDF functionality
├── test_owl.py          # Test script for OWL functionality
├── test_owl_generator.py # Test script for OWL generator
├── visualize_graph.py   # Graph visualization
├── demo.py              # Comprehensive demonstration
├── sample_ontology.owl  # Sample OWL ontology file
├── requirements.txt     # Python dependencies
├── docker-compose.yml   # Neo4j setup
├── run_poc.sh          # Automated runner script
└── README.md           # This file
```

## Prerequisites

1. **Python 3.7+**
2. **Neo4j Database** (local or remote)
3. **Docker** (optional, for running Neo4j locally)

## Installation

1. **Clone or download the project files**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Start Neo4j** (choose one option):

   **Option A: Using Docker (Recommended)**
   ```bash
   docker-compose up -d
   ```

   **Option B: Using Neo4j Desktop**
   - Download and install Neo4j Desktop
   - Create a new project and database
   - Note the connection details

## Configuration

The application uses the following default Neo4j connection settings:
- **URI**: `bolt://localhost:7687`
- **Username**: `neo4j`
- **Password**: `password`

You can override these using environment variables:
```bash
export NEO4J_URI="bolt://your-neo4j-host:7687"
export NEO4J_USER="your-username"
export NEO4J_PASSWORD="your-password"
```

## Usage

### RDF Mode (Default)

**Quick Start with RDF generation**:
```bash
python main.py
```

**Or use the enhanced script**:
```bash
python main_owl.py --mode rdf
```

### OWL Generation Mode

**Generate OWL ontology**:
```bash
python main_owl.py --mode generate-owl
```

**Generate OWL without loading to Neo4j**:
```bash
python main_owl.py --mode generate-owl --no-neo4j
```

**Custom OWL output file**:
```bash
python main_owl.py --mode generate-owl --owl-output my_ontology.owl
```

### OWL Loading Mode

**Load OWL file**:
```bash
python main_owl.py --mode owl --owl-file your_ontology.owl
```

**Load sample OWL file**:
```bash
python main_owl.py --mode owl
```

**Generate JSON without loading to Neo4j**:
```bash
python main_owl.py --mode owl --no-neo4j
```

### Individual Components

**Generate RDF data only**:
```bash
python rdf_generator.py
```

**Generate OWL ontology only**:
```bash
python owl_generator.py
```

**Test OWL functionality**:
```bash
python test_owl.py
```

**Test OWL generator**:
```bash
python test_owl_generator.py
```

**Visualize the graph**:
```bash
python visualize_graph.py
```

**Run comprehensive demo**:
```bash
python demo.py
```

## OWL Generation

The POC includes a powerful OWL generator that can create ontologies programmatically:

### Basic Usage

```python
from owl_generator import OWLGenerator

# Create generator
generator = OWLGenerator("http://example.org/my-ontology")

# Add classes
generator.add_class("Person", "Person", "A human being")
generator.add_class("Organization", "Organization", "A company")

# Add object properties
generator.add_object_property("worksFor", "works for", "Person", "Organization")

# Add data properties
generator.add_data_property("name", "name", "Person", XSD.string)

# Add individuals
generator.add_individual("alice", "Person", {
    "name": "Alice Johnson",
    "age": 30
})

# Add relationships
generator.add_relationship("alice", "worksFor", "acme_corp")

# Save to file
generator.save_to_owl_file("my_ontology.owl")
```

### OWL Generator Features

✅ **OWL Classes** with labels, comments, and inheritance  
✅ **OWL Object Properties** with domain/range constraints  
✅ **OWL Data Properties** with data types  
✅ **OWL Individuals** with properties  
✅ **Property Characteristics** (symmetric, transitive, functional, etc.)  
✅ **Multiple Export Formats** (OWL/RDF XML, JSON for Neo4j)  
✅ **Custom Namespaces** and base URIs  
✅ **Rich Metadata** (labels, comments, domain/range)  

## OWL File Support

The POC supports various OWL file formats:

- **RDF/XML** (.owl, .rdf)
- **Turtle** (.ttl)
- **N-Triples** (.nt)
- **JSON-LD** (.jsonld)

### OWL Features Supported

✅ **OWL Classes** → Neo4j nodes with "Class" label  
✅ **OWL Individuals** → Neo4j nodes with "Individual" label  
✅ **OWL Object Properties** → Neo4j relationships  
✅ **OWL Data Properties** → Neo4j node properties  
✅ **RDFS Labels and Comments** → Preserved as properties  
✅ **Domain and Range Constraints** → Stored as properties  
✅ **Ontology Structure** → Preserved in graph structure  

### Sample OWL Ontology

The project includes `sample_ontology.owl` with:
- **Classes**: Person, Organization, Project
- **Object Properties**: worksFor, knows, manages
- **Data Properties**: name, age, occupation, organizationName
- **Individuals**: 4 people, 2 organizations, 2 projects
- **Relationships**: Work assignments, knowledge network, project management

## Sample Data

### RDF Mode
The POC generates data about 4 people with the following structure:

**People (Nodes)**
- **Alice Johnson** (30, Software Engineer, San Francisco)
- **Bob Smith** (35, Data Scientist, New York)
- **Carol Davis** (28, Product Manager, San Francisco)
- **David Wilson** (32, Software Engineer, Seattle)

**Relationships**
- **KNOWS**: Alice knows Bob and Carol, Bob knows Carol and David
- **COLLEAGUE**: Alice and David are colleagues, Carol and David are colleagues

### OWL Mode
The sample ontology includes:
- **Classes**: Person, Organization, Project
- **Individuals**: People, companies, and projects
- **Relationships**: Work assignments, social connections, project management

### Generated OWL Mode
The OWL generator creates a rich ontology with:
- **Classes**: Person, Organization, Project, Skill
- **Object Properties**: worksFor, knows, manages, hasSkill, colleague
- **Data Properties**: name, age, occupation, city, organizationName, projectName, skillName
- **Individuals**: 8 people, organizations, projects, and skills
- **Relationships**: Work, knowledge, management, skills, and colleague relationships

## Sample Queries

The application runs several sample Cypher queries:

1. **All People**: Lists all people with their details
2. **People in San Francisco**: Filters people by city
3. **Knowledge Network**: Shows who knows whom
4. **Colleagues**: Shows colleague relationships
5. **Mutual Knowledge**: Shows people who know each other

### OWL-specific Queries

```cypher
// Find all classes
MATCH (c:Class) RETURN c

// Find all individuals
MATCH (i:Individual) RETURN i

// Find object properties
MATCH (p:Individual {type: 'owl#ObjectProperty'}) RETURN p

// Find people and their organizations
MATCH (p:Individual {type: 'ontology#Person'})-[:ontology#worksFor]->(o:Individual {type: 'ontology#Organization'})
RETURN p.name, o.organizationName
```

## Generated Files

After running the application, you'll find:

- `sample_data.ttl`: RDF data in Turtle format (RDF mode)
- `sample_data.json`: JSON format for Neo4j (RDF mode)
- `owl_data.json`: JSON format for Neo4j (OWL mode)
- `generated_ontology.owl`: Generated OWL file (OWL generation mode)
- `graph_visualization.png`: Visual representation of the graph

## Neo4j Browser

After loading the data, you can explore it in Neo4j Browser at:
```
http://localhost:7474
```

Use these sample Cypher queries in the browser:

```cypher
// View all nodes
MATCH (n) RETURN n

// Find people
MATCH (p:Person) RETURN p

// Show relationships
MATCH ()-[r]->() RETURN r

// Find OWL classes
MATCH (c:Class) RETURN c
```

## Customization

### Adding More Data Types

To add more types of data, modify the `RDFGenerator` class:

1. Add new classes to the RDF graph
2. Create instances with properties
3. Define relationships between instances

### Working with OWL Files

To use your own OWL file:

1. Place your `.owl` file in the project directory
2. Run: `python main_owl.py --mode owl --owl-file your_file.owl`
3. The system will automatically convert it to Neo4j format

### Creating Custom OWL Ontologies

To create your own OWL ontology:

1. Use the OWL generator programmatically
2. Run: `python main_owl.py --mode generate-owl`
3. Customize the `generate_sample_ontology()` method

### Extending Queries

Add new queries to the `Neo4jLoader.run_sample_queries()` method or create your own query methods.

## Troubleshooting

### Connection Issues
- Ensure Neo4j is running and accessible
- Check connection details (URI, username, password)
- Verify firewall settings if using remote Neo4j

### OWL File Issues
- Ensure the OWL file is well-formed
- Check that the file format is supported
- Verify that the file contains valid OWL constructs

### OWL Generation Issues
- Check that all required imports are available
- Verify that the base URI is valid
- Ensure that class and property names are valid

### Import Errors
- Check that all required Python packages are installed
- Ensure Neo4j has sufficient memory for the data
- Verify JSON file format is correct

## Dependencies

- **rdflib**: RDF/OWL processing and manipulation
- **neo4j**: Neo4j Python driver
- **pandas**: Data manipulation (optional)
- **numpy**: Numerical operations (optional)
- **matplotlib**: Graph visualization
- **networkx**: Graph analysis and visualization

## License

This is a proof of concept project. Feel free to modify and extend it for your needs.

## Contributing

Feel free to submit issues, feature requests, or pull requests to improve this POC. 