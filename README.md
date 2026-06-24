# Code Utility Search Bot

## Overview
A Flask-based semantic search engine that synchronizes MongoDB documents with Pinecone vector database using Sentence Transformers embeddings.

## Features
- Semantic Search
- MongoDB Change Streams
- Pinecone Vector Storage
- Automatic Embedding Generation
- Flask REST APIs

## Tech Stack
Python, Flask, MongoDB, Pinecone, Sentence Transformers

## Architecture

MongoDB
↓
Change Stream
↓
Sentence Transformer
↓
Pinecone
↓
Semantic Search API
