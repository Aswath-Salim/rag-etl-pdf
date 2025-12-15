# PDF ETL Vector RAG Pipeline

This project demonstrates an end-to-end ETL pipeline that extracts text from PDFs,
cleans and chunks the data, generates embeddings, stores them in a Chroma vector database,
and retrieves relevant context for Retrieval-Augmented Generation (RAG).

## Pipeline
PDF → Extract → Clean → Chunk → Embed → Vector DB → Semantic Retrieval

## Run
pip install -r requirements.txt
python main.py

## Use Case
Contextual document retrieval for LLM-based QA systems.
