# Compliance Document Analyzer

An ML-powered document classification and entity extraction system for financial documents and regulatory filings, built with FastAPI and NLP technologies.

## Features

- **Document Classification**: Automated categorization of financial documents using machine learning
- **Entity Extraction**: NLP-based extraction of key entities (amounts, dates, parties, regulations)
- **Real-Time Predictions**: FastAPI endpoints serving predictions with <100ms response time
- **High Accuracy**: 92% accuracy on document classification tasks
- **Automated Retraining**: Continuous learning pipeline to improve model performance
- **Compliance Analysis**: Identify regulatory requirements and compliance gaps
- **Batch Processing**: Support for bulk document analysis

## Tech Stack

**Backend & API:**
- FastAPI for high-performance REST APIs
- Python 3.10+
- Pydantic for data validation

**Machine Learning:**
- scikit-learn for classification models
- spaCy for NLP and entity extraction
- NLTK for text preprocessing
- transformers (BERT) for advanced NLP tasks

**Database:**
- PostgreSQL for structured data
- SQLAlchemy ORM
- Alembic for migrations

**Infrastructure:**
- Docker for containerization
- AWS EC2 for deployment
- AWS S3 for document storage
- Prometheus & Grafana for monitoring

## Architecture

```
┌──────────────┐      ┌──────────────┐      ┌─────────────┐
│   Document   │─────▶│   FastAPI    │─────▶│ PostgreSQL  │
│   Upload     │      │   Backend    │      │  Database   │
└──────────────┘      └──────────────┘      └─────────────┘
                            │
                            ▼
                     ┌──────────────┐      ┌─────────────┐
                     │  ML Pipeline │─────▶│   Model     │
                     │ (scikit-learn│      │  Registry   │
                     │   + spaCy)   │      └─────────────┘
                     └──────────────┘
                            │
                            ▼
                     ┌──────────────┐
                     │   AWS S3     │
                     │  (Documents) │
                     └──────────────┘
```

## Document Types Supported

- SEC Filings (10-K, 10-Q, 8-K)
- Financial Statements
- Loan Agreements
- Compliance Reports
- Regulatory Notices
- KYC Documents
- Risk Assessments

## Key Features

### NLP Entity Extraction
Extracts critical information from documents:
- Monetary amounts and currencies
- Dates and deadlines
- Party names (individuals, organizations)
- Regulatory references (Dodd-Frank, GDPR, etc.)
- Compliance requirements
- Risk indicators

### Classification Model
Multi-class document classifier with:
- TF-IDF vectorization
- Random Forest ensemble
- 92% accuracy on test set
- F1-score: 0.89
- Support for 15+ document categories

### Automated Retraining
- Continuous data collection from predictions
- Weekly model retraining pipeline
- A/B testing for model versions
- Performance monitoring and alerting

## Getting Started

### Prerequisites
- Python 3.10+
- PostgreSQL 14+
- Docker & Docker Compose
- 4GB RAM minimum

### Installation

1. Clone the repository:
```bash
git clone https://github.com/vamsimakke87/compliance-document-analyzer.git
cd compliance-document-analyzer
```

2. Create virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
python -m spacy download en_core_web_lg
```

4. Set up database:
```bash
alembic upgrade head
```

5. Train initial model:
```bash
python scripts/train_model.py
```

6. Run the application:
```bash
uvicorn app.main:app --reload
```

The API will be available at http://localhost:8000

## API Documentation

Interactive API documentation available at:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### Key Endpoints

```bash
# Classify document
POST /api/v1/documents/classify
Content-Type: multipart/form-data

# Extract entities
POST /api/v1/documents/extract
Content-Type: multipart/form-data

# Batch processing
POST /api/v1/documents/batch
Content-Type: application/json

# Get classification history
GET /api/v1/documents/history

# Model metrics
GET /api/v1/models/metrics
```

### Example Request

```python
import requests

url = "http://localhost:8000/api/v1/documents/classify"
files = {"file": open("document.pdf", "rb")}

response = requests.post(url, files=files)
result = response.json()

print(f"Document Type: {result['classification']}")
print(f"Confidence: {result['confidence']:.2%}")
print(f"Entities: {result['entities']}")
```

## Model Performance

| Metric | Value |
|--------|-------|
| Accuracy | 92% |
| Precision | 0.91 |
| Recall | 0.90 |
| F1-Score | 0.89 |
| Inference Time | <100ms |

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app tests/

# Run specific test file
pytest tests/test_classification.py
```

## Deployment

### Docker Deployment

```bash
docker build -t compliance-analyzer .
docker run -p 8000:8000 compliance-analyzer
```

### AWS EC2 Deployment

1. Launch EC2 instance (t3.medium or larger)
2. Install Docker and dependencies
3. Pull and run container
4. Configure security groups for port 8000
5. Set up SSL with Let's Encrypt

## Performance Optimization

- Redis caching for frequent predictions
- Model quantization for faster inference
- Batch prediction support
- Async document processing with Celery
- Database query optimization

## Security

- API key authentication
- Rate limiting (100 requests/minute)
- Input validation and sanitization
- File type verification
- Malware scanning for uploads
- Audit logging

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## License

MIT License

## Author

Vamsi Makke - [LinkedIn](https://www.linkedin.com/in/vamsi-makke/) | [GitHub](https://github.com/vamsimakke87)

## Acknowledgments

- spaCy for NLP capabilities
- FastAPI for high-performance API framework
- scikit-learn for ML algorithms
