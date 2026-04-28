# GenAI Mini Pipeline

## Overview

A modular pipeline simulating a Retrieval-Augmented Generation (RAG) system.

## Components

- StreamingFileReader
- TextProcessor (generator-based)
- Chunker (token-based)
- Retriever (keyword scoring)
- AsyncEngine (concurrency + retry + timeout)

## Architecture

File → Processor → Chunker → Retriever → Async Engine

## Run

python pipeline/main.py
