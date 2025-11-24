# Company Knowledge Assistant

An AI-powered document Q&A system built with Chainlit, LangChain, and RAG (Retrieval-Augmented Generation). Upload company documents and get accurate answers with source attribution.

## Features

- 🔍 **Multi-Query Retrieval** - Generates alternative queries for improved search results
- 📊 **Cohere Reranking** - Uses Cohere's reranking model for better relevance
- ⚡ **Redis Caching** - Caches LLM responses for faster repeated queries
- 💬 **Interactive Chat Interface** - Built with Chainlit for real-time conversations
- 📁 **Multiple File Formats** - Supports PDF, DOCX, Markdown, and TXT files
- 🗂️ **PostgreSQL + pgvector** - Efficient vector storage and similarity search
- 📈 **RAGAS Evaluation** - Automated quality metrics for RAG system performance
- 🔬 **LangSmith Integration** - Optional tracing and monitoring for debugging

## Tech Stack

| Component | Technology |
|-----------|-----------|
| **Frontend** | Chainlit |
| **LLM** | OpenAI GPT-4o |
| **Embeddings** | OpenAI text-embedding-3-small |
| **Vector DB** | PostgreSQL + pgvector |
| **Cache** | Redis |
| **Reranking** | Cohere |
| **Framework** | LangChain |
| **Deployment** | Docker + Docker Compose |

## Architecture

```
┌─────────────┐
│   Chainlit  │ ← User Interface
└──────┬──────┘
       │
┌──────▼──────┐
│  RAG System │ ← Multi-query + Reranking
└──────┬──────┘
       │
   ┌───▼───┬─────────┬─────────┐
   │ PG +  │  Redis  │  OpenAI │
   │pgvector│  Cache  │   API   │
   └───────┴─────────┴─────────┘
```

## Prerequisites

- Docker and Docker Compose
- OpenAI API key
- (Optional) Cohere API key for reranking
- (Optional) LangSmith API key for tracing and monitoring

## Quick Start

### 1. Clone the Repository

```bash
git clone <repository-url>
cd company-knowledge-assistant-v2
```

### 2. Configure Environment Variables

Copy the example environment file and add your API keys:

```bash
cp .env.example .env
```

Edit `.env` and set required variables:

```env
# Required
OPENAI_API_KEY=sk-...your-key...
DATABASE_URL=postgresql://postgres:postgres@postgres:5432/postgres

# Optional but recommended
REDIS_URL=redis://redis:6379
COHERE_API_KEY=your-cohere-key

# Optional - LangSmith tracing and monitoring
LANGCHAIN_TRACING_V2=true
LANGCHAIN_API_KEY=your-langsmith-key
LANGCHAIN_PROJECT=company-knowledge-assistant
```

### 3. Add Documents

Place your documents in the `data/` folder:

```bash
mkdir -p data
cp /path/to/your/documents/* data/
```

Supported formats: `.pdf`, `.docx`, `.md`, `.txt`

### 4. Start the Application

```bash
docker-compose up -d
```

This will start:
- PostgreSQL with pgvector extension (port 5432)
- Redis (port 6379)
- Chainlit application (port 8000)

### 5. Access the Interface

Open your browser and navigate to:

```
http://localhost:8000
```

### 6. Ingest Documents

In the chat interface, type:

```
/ingest
```

Wait for the ingestion to complete. You'll see statistics about documents and chunks processed.

### 7. Ask Questions

Simply type your questions in the chat:

```
What is the company's vacation policy?
```

The system will:
1. Retrieve relevant document chunks
2. Rerank results (if Cohere is configured)
3. Generate an answer with source attribution
4. Display context snippets in the side panel

## Available Commands

| Command | Description |
|---------|-------------|
| `/ingest` | Load documents from `data/` folder |
| `/status` | Check ingestion status |
| `/help` | Display help message |

## Local Development (Without Docker)

### 1. Install Dependencies

```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Start PostgreSQL and Redis

You can use Docker for just the databases:

```bash
docker-compose up postgres redis -d
```

Or install locally and ensure they're running.

### 3. Update Environment Variables

For local development, update `.env`:

```env
DATABASE_URL=postgresql://postgres:postgres@localhost:5432/postgres
REDIS_URL=redis://localhost:6379
```

### 4. Run the Application

```bash
chainlit run app/chainlit_app.py --host 0.0.0.0 --port 8000
```

## Configuration

### Chunking Parameters

Edit `app/constants.py`:

```python
CHUNK_SIZE = 500          # Characters per chunk
CHUNK_OVERLAP = 100       # Overlap between chunks
```

### Retrieval Settings

```python
RAG_K = 10                # Number of chunks to retrieve
USE_MULTI_QUERY = True    # Enable multi-query retrieval
RERANK_TOP_N = 8          # Top chunks after reranking
```

### Model Selection

```python
DEFAULT_OPENAI_MODEL = "gpt-4o"           # LLM for answers
EMBEDDING_MODEL = "text-embedding-3-small" # For embeddings
```

## Evaluation

Run RAGAS evaluation to measure system quality:

```bash
python -m app.eval_ragas
```

This evaluates:
- **Faithfulness**: Answer accuracy vs. context
- **Answer Relevancy**: How well answers address questions
- **Context Precision**: Quality of retrieved chunks
- **Context Recall**: Completeness of information

## Project Structure

```
company-knowledge-assistant-v2/
├── app/
│   ├── chainlit_app.py      # Main Chainlit application
│   ├── rag.py               # RAG system implementation
│   ├── ingest.py            # Document ingestion
│   ├── utils.py             # Vector store utilities
│   ├── constants.py         # Configuration constants
│   └── eval_ragas.py        # RAGAS evaluation
├── data/                    # Document storage
├── seed/                    # Test data for evaluation
├── .chainlit/
│   └── config.toml          # Chainlit UI configuration
├── docker-compose.yml       # Docker services
├── Dockerfile               # Application container
├── requirements.txt         # Python dependencies
└── .env                     # Environment variables
```

## Troubleshooting

### Container Issues

```bash
# View logs
docker-compose logs app

# Restart services
docker-compose restart

# Rebuild containers
docker-compose up --build
```

### Database Connection Errors

Ensure PostgreSQL is healthy:

```bash
docker-compose ps
docker-compose logs postgres
```

### Redis Cache Not Working

Check Redis connection:

```bash
docker-compose logs redis
docker exec -it cka-redis redis-cli ping
```

### Ingestion Failures

- Verify documents are in `data/` folder
- Check file formats are supported
- Review application logs for errors

## Performance Tips

1. **Enable Cohere Reranking**: Significantly improves answer quality
2. **Use Redis Caching**: Speeds up repeated queries
3. **Adjust `RAG_K`**: Higher values retrieve more context but slower
4. **Tune Chunk Size**: Balance between context and precision

## API Keys

### OpenAI (Required)
Get your API key from: https://platform.openai.com/api-keys

### Cohere (Optional)
Get your API key from: https://dashboard.cohere.com/api-keys

Improves answer quality by reranking retrieved documents.

### LangSmith (Optional)
Get your API key from: https://smith.langchain.com/settings

**Benefits:**
- **Trace LLM calls**: Monitor every step of the RAG pipeline
- **Debug issues**: See exact prompts, responses, and latencies
- **Track costs**: Monitor OpenAI API usage and spending
- **Evaluate performance**: Compare different configurations
- **Production monitoring**: Alert on errors and performance degradation

**Setup:**
1. Create account at https://smith.langchain.com
2. Create a new project (or use default)
3. Get API key from Settings > API Keys
4. Add to `.env`:
   ```env
   LANGCHAIN_TRACING_V2=true
   LANGCHAIN_API_KEY=lsv2_pt_...
   LANGCHAIN_PROJECT=company-knowledge-assistant
   ```

**View Traces:**
After starting the application, visit https://smith.langchain.com to see:
- Complete trace of each question/answer
- Token usage per LLM call
- Retrieved documents and reranking scores
- Cache hit/miss statistics
- Error tracking and debugging info

