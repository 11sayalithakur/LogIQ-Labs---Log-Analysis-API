# LogIQ Labs - Log Analysis API

## Setup
1. Create virtual environment: `python -m venv .venv`
2. Activate: `.venv\Scripts\activate` (Windows)
3. Install dependencies: `pip install -r requirements.txt`
4. Run: `python run.py`
5. Python version: 3.12.4

## API Documentation
Access: http://localhost:8000/docs

## Endpoints
- `GET /api/logs/` - Get all logs with filtering
- `GET /api/logs/stats` - Get statistics
- `GET /api/logs/{log_id}` - Get specific log

## Assumptions
1. Log files are in `./logs/` directory
2. Log format: `Timestamp\tLevel\tComponent\tMessage`
3. Timestamp format: `YYYY-MM-DD HH:MM:SS`
4. Log ID: `filename:line_number`
5. Tab-separated values using `\t`