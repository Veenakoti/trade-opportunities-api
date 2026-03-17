# Trade Opportunities API

## Project Overview

Trade Opportunities API is a FastAPI-based backend service that analyzes Indian market sectors and provides structured trade opportunity reports in markdown format.

The API accepts a sector name such as pharmaceuticals, technology, or agriculture and returns a structured market analysis report including trends, opportunities, risks, and recommendations.

---

## Features

* FastAPI backend implementation
* Single endpoint for sector analysis
* In-memory session tracking
* Rate limiting using SlowAPI
* Input validation
* AI-powered analysis using Google Gemini
* Fallback report generation if AI fails
* Structured markdown output

---

## Project Structure

trade_api/

app/

auth/

security.py

routes/

analyze.py

services/

market_data.py

ai_analysis.py

utils/

session_store.py

main.py

.env

README.md

---

## Installation

### 1. Create virtual environment

python -m venv venv

### 2. Activate virtual environment

Windows:

venv\Scripts\activate

### 3. Install dependencies

pip install fastapi uvicorn slowapi google-generativeai python-dotenv requests

---

## Environment Setup

Create a `.env` file in project root:

GEMINI_API_KEY=your_gemini_api_key_here

---

## Run Application

python -m uvicorn app.main:app --reload

---

## API Documentation

Open browser:

http://127.0.0.1:8000/docs

---

## Endpoint

GET /analyze/{sector}

Example:

/analyze/pharmaceuticals

---

## Sample Response

{
"session_requests": 1,
"report": "# Pharmaceuticals Sector Analysis

## Current Trends

* India pharma exports increasing globally
* Generic medicine demand rising

## Trade Opportunities

* Export opportunities growing

## Risks

* Policy uncertainty

## Recommendation

* Monitor policy updates and sector demand"
  }

---

## Security Features

* Rate limiting: 5 requests per minute
* Input validation for sector names
* Session tracking in memory

---

## Supported Sectors

* technology
* pharmaceuticals
* agriculture

---

## Notes

If Gemini API is unavailable, fallback markdown analysis is returned automatically.

---

## Tech Stack

* Python
* FastAPI
* SlowAPI
* Google Gemini API

---
