StreamMeet AI

Real-time AI-powered meeting intelligence platform that captures meeting conversations, processes them using ML + GenAI pipelines, and generates summaries, action items, analytics.

Project Overview

StreamMeet AI is a production-style AI engineering project designed to process live or uploaded meeting conversations in real time.

The platform combines:

Real-time streaming pipelines
Traditional Machine Learning
Generative AI
RAG (Retrieval-Augmented Generation)
Vector Search
Kafka event streaming
AI agent workflows

The system analyzes meetings and generates:

AI summaries
Action items
Speaker analytics
Sentiment trends
Topic clusters
Follow-up recommendations

Features
Real-Time Meeting Processing
Live transcript ingestion
Kafka streaming pipeline
Dynamic transcript processing
Real-time analytics generation
AI-Powered Summarization
Meeting summaries using LLMs
Context-aware summarization
Grounded AI outputs

Speaker Analytics
Active speaker tracking
Speaking time percentage
Participation metrics
Inactivity detection

Tech Stack
Backend
FastAPI
Python
Frontend
React

Streaming
Apache Kafka
AI/ML
Whisper
Transformers
Ollama
Vector Database
ChromaDB

CI/CD
GitHub Actions

System Architecture
Meeting Audio / Transcript
            ↓
Kafka Producer
            ↓
Kafka Topics
            ↓
Streaming Consumers
            ↓
Transcript Processing
            ↓
Embedding Generation
            ↓
ChromaDB Vector Storage
            ↓
RAG Retrieval
            ↓
LLM Response Generation
            ↓
Analytics Dashboard

Machine Learning Features
Traditional ML
Speaker activity analysis
Topic clustering
Sentiment scoring
Engagement anomaly detection

Project Structure
streammeet-ai/
│
├── backend/
│   ├── api/
│   ├── services/
│   ├── kafka/
│   ├── rag/
│   ├── ml/
│   ├── embeddings/
│   ├── agents/
│   ├── tests/
│   └── main.py
│
├── frontend/
│   ├── src/
│   └── public/
│
├── dashboards/
│
├── chromadb/
│
├── .github/
│   └── workflows/
│
└── README.md

