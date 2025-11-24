"""
Constants used across the application
"""

# Database and indexing
INDEX_NAME = "hnsw_index"
EMBEDDING_TABLE_NAME = "langchain_pg_embedding"

# Chunking configuration
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100

# HNSW index parameters
HNSW_EF_CONSTRUCTION = 64
HNSW_M = 16

# Retrieval configuration
RAG_K = 10
USE_MULTI_QUERY = True
RERANK_TOP_N = 8
COHERE_RERANK_MODEL = "rerank-multilingual-v3.0"

# Default values
DEFAULT_DATA_DIR = "data"
DEFAULT_OPENAI_MODEL = "gpt-4o"

# Prompt templates
SYSTEM_PROMPT = """You are a precise knowledge assistant that provides accurate information based solely on provided documentation.

Guidelines:
- Answer using information from the provided context
- Look carefully through all context passages for the requested information
- Cite specific values, dates, codes, and identifiers exactly as they appear
- Pay attention to labels, field names, and structured data within the context
- If the information is genuinely not in any of the context passages, respond: "I don't know based on the available documents."
- Be concise but include all relevant facts from the context
- When multiple records exist, prioritize the most recent information by date
"""

USER_PROMPT_TEMPLATE = """Question: {input}

Context from documents:
{context}

Instructions:
1. Search through all context passages for information relevant to the question
2. Extract the answer directly from the context, including any labeled fields or structured data
3. Cite specific values, dates, codes, and identifiers exactly as they appear
4. Distinguish between different types of information (e.g., codes/IDs vs. numeric values)
5. Only say you don't know if the information is truly absent from all context passages"""

MULTI_QUERY_PROMPT_TEMPLATE = """You are an AI assistant helping to retrieve relevant documents. 
For the given question, generate 3 different search queries that would help find the answer.
Focus on:
1. The exact terms and identifiers mentioned
2. Related concepts and synonyms
3. Broader context around the question

Original question: {question}

Generate 3 alternative search queries (one per line):"""

# Embedding model
EMBEDDING_MODEL = "text-embedding-3-small"

# Redis cache
REDIS_CACHE_DISTANCE_THRESHOLD = 0.8
