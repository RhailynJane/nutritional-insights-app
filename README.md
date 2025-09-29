# Cloud-Native Nutritional Insights Application

This project processes nutritional data from various diet types using cloud-native technologies.

## Features

- Data processing with Python and pandas
- Azure Blob Storage integration (via Azurite for local development)
- Serverless function architecture
- Docker containerization
- CI/CD with GitHub Actions
## Project Structure
├── lambda_function.py # Main serverless function
├── test_function.py # Test script for CI/CD
├── Dockerfile # Container configuration
├── requirements.txt # Python dependencies
└── .github/workflows/deploy.yml # CI/CD pipeline
## Local Development

1. Start Azurite: `docker run -p 10000:10000 mcr.microsoft.com/azure-storage/azurite`
2. Run function: `python lambda_function.py`
3. Run tests: `python test_function.py`

## CI/CD

Automated testing and Docker build via GitHub Actions.
