# Automated API Test Framework

## Overview
This repository contains a reusable API automation suite built with **Python** and **Pytest**. It is designed to validate Auth flows and CRUD operations across various RESTful endpoints.

### Key Highlights (from Resume)
* **Architected a reusable automation suite** for 20+ RESTful endpoints, validating auth flows and CRUD operations.
* **Integrated suite into GitHub Actions** for CI/CD automation, achieving 90%+ test coverage.
* **Implemented data-driven testing** with JSON fixtures for zero-code environment switching.

## Tech Stack
* **Language:** Python 3.10+
* **Testing Framework:** Pytest
* **HTTP Client:** Requests
* **CI/CD:** GitHub Actions
* **Reporting:** Pytest-HTML / Allure

## Framework Architecture
* `config/` - Contains JSON fixtures for environment switching (QA, Staging, Prod).
* `src/` - API clients, payload generators, and reusable endpoint methods.
* `tests/` - Pytest test cases validating Auth and CRUD.
* `.github/workflows/` - CI/CD pipeline configuration.

## Getting Started

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run tests:
   ```bash
   pytest
   ```
3. Run tests against a specific environment (Zero-code switching):
   ```bash
   pytest --env=qa
   ```
