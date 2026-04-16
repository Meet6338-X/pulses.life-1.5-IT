# Pulses Life

A production-ready medical AI assistant using advanced multimodal models for text and image analysis.

## Features

- Multimodal chat (text + images)
- FastAPI backend with error handling
- React frontend with premium UI
- Docker deployment
- Comprehensive logging
- Input validation and security

## Setup

1. Clone the repository
2. Copy `.env.example` to `.env` and configure
3. Install backend dependencies: `pip install -r requirements.txt`
4. Install frontend dependencies: `cd frontend && npm install`
5. Run with `start.bat` (development) or `docker-compose up` (production)

## API

- `POST /chat`: Send text and optional image
- `GET /health`: Health check

## Security

- Input validation
- Rate limiting (implement as needed)
- CORS configured
- No secrets in code

## Deployment

Use the provided Dockerfile for containerized deployment.

## License

[Add license]