# 🏗️ Architeq.ai Core Engine

![Build Status](https://img.shields.io/badge/build-passing-brightgreen)
![Python Version](https://img.shields.io/badge/python-3.9%2B-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-0.103.1-009688)
![Celery](https://img.shields.io/badge/Celery-Distributed_Task_Queue-37814A)

**Architeq.ai** is an event-driven, autonomous AI agent designed to tackle enterprise technical debt. It listens to GitHub webhooks, clones repositories, builds an Abstract Syntax Tree (AST) context graph, and leverages LLMs (Claude 3.5 Sonnet) to perform complex, multi-file refactoring autonomously.

## 🚀 Architecture Overview

This project implements a scalable, microservice-based architecture:

1. **API Gateway (FastAPI):** Receives and validates cryptographic webhook signatures from GitHub.
2. **Message Broker (Redis):** Handles asynchronous task queuing to prevent API blocking during heavy operations.
3. **Worker Nodes (Celery):** Background workers that process the RAG (Retrieval-Augmented Generation) pipeline, parse AST, and communicate with the Anthropic API.
4. **Engine:** The core business logic for codebase mapping and patch generation.

## 🛠️ Tech Stack

* **Backend:** Python, FastAPI
* **Background Tasks:** Celery, Redis
* **AI Integration:** Anthropic API (Claude 3.5 Sonnet)
* **Infrastructure:** Docker, Docker Compose
* **Security:** HMAC SHA-256 for Webhook validation

## 🚦 Quick Start (Local Development)

The application is fully containerized. You don't need to install Python dependencies locally.

1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/architeq-core.git](https://github.com/YOUR_USERNAME/architeq-core.git)
   cd architeq-core