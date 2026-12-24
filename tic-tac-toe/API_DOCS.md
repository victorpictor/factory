"""
Tic-Tac-Toe REST API Documentation
==================================

This REST API provides endpoints for playing tic-tac-toe game.

## Installation

1. Create a virtual environment (optional but recommended):
   ```
   python3 -m venv venv
   source venv/bin/activate
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

## Running the API Server

Start the FastAPI server:
```
python -m uvicorn src.servicehost.main:app --host 0.0.0.0 --port 8000
```

The API will be available at http://localhost:8000

## API Endpoints

### POST /games
Create a new tic-tac-toe game.

**Response (201 Created):**
```json
{
  "id": "uuid-string",
  "board": [[null, null, null], [null, null, null], [null, null, null]],
  "current_player": "X",
  "status": "playing",
  "winner": null
}
```

### GET /games/{id}
Get the current state of a game.

**Response (200 OK):**
```json
{
  "id": "uuid-string",
  "board": [[...]], 
  "current_player": "X" or "O",
  "status": "playing",
  "winner": null
}
```

**Error (404 Not Found):**
```json
{
  "detail": "Game with id {id} not found"
}
```

### POST /games/{id}/moves
Make a move in a game.

**Request Body:**
```json
{
  "row": 0,
  "col": 0
}
```

**Response (200 OK):**
```json
{
  "id": "uuid-string",
  "board": [[...]],
  "current_player": "O",
  "status": "playing",
  "winner": null,
  "success": true,
  "message": "Move accepted"
}
```

**Error (400 Bad Request):**
When move is invalid (cell occupied, out of bounds, or game over):
```json
{
  "detail": "Error message"
}
```

**Error (404 Not Found):**
When game doesn't exist.

### GET /games/{id}/moves
Get available moves for a game.

**Response (200 OK):**
```json
[
  {"row": 0, "col": 0},
  {"row": 0, "col": 1},
  ...
]
```

## Testing

Run all tests:
```
python -m pytest tests/
```

Run only API tests:
```
python -m pytest tests/servicehost/
```

Run only core logic tests:
```
python -m pytest tests/core/
```