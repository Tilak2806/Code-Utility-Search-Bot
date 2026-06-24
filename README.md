# Code Utility Search Bot

A Flask-based semantic search system that automatically synchronizes MongoDB documents with Pinecone vector database using Sentence Transformers embeddings.

## Features

- Real-time MongoDB monitoring
- Automatic vector embedding generation
- Pinecone synchronization
- Semantic search API
- Flask REST endpoints

## Tech Stack

- Python
- Flask
- MongoDB
- Pinecone
- Sentence Transformers

## Project Architecture

MongoDB
↓
Change Stream
↓
Sentence Transformer
↓
Pinecone
↓
Semantic Search API

## Installation

```bash
pip install -r requirements.txt