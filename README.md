# Code Review Agent

An AI-powered tool that automatically reviews GitHub Pull Requests and provides detailed feedback on bugs, code quality, and improvements.

## Features
- Paste any public GitHub PR URL and get an instant code review
- Identifies high, medium, and low severity issues
- Gives an overall code quality score
- Built with Python and FastAPI

## Tech Stack
![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=flat&logo=fastapi&logoColor=white)

## How to Run
1. Clone the repo
2. Install dependencies: `pip install -r requirements.txt`
3. Add your API keys to `.env`
4. Run: `uvicorn main:app --reload`
5. Open `http://127.0.0.1:8000`

## Demo
![Code Review Agent](https://via.placeholder.com/800x400?text=Code+Review+Agent+Demo)