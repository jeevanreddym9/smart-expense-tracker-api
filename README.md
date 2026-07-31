# Smart Expense Tracker API

A simple REST API for managing personal expenses, built with Python and FastAPI.

The API allows users to add, view, filter, total, and delete expenses. Data is stored in memory, so no database setup is required.

## Features

- Add a new expense
- View all expenses
- Filter expenses by category
- Calculate total expenses
- Calculate total expenses by category
- Delete an expense
- Input validation
- Duplicate expense ID detection
- Appropriate HTTP status codes
- Automated test suite
- Interactive Swagger/OpenAPI documentation

## Tech Stack

- Python 3.11+
- FastAPI
- Uvicorn
- Pydantic
- Pytest
- HTTPX

## Project Structure

```text
smart-expense-tracker-api/
├── README.md
├── AI_NOTES.md
├── requirements.txt
├── src/
│   ├── __init__.py
│   └── main.py
└── tests/
    ├── __init__.py
    └── test_expenses.py
```

## Installation

### 1. Clone the repository

```bash
git clone <https://github.com/jeevanreddym9/smart-expense-tracker-api.git>
cd smart-expense-tracker-api
```

### 2. Create a virtual environment

#### Windows

```bash
python -m venv .venv
```

Activate the virtual environment:

```bash
.venv\Scripts\activate
```

#### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

## Running the Server

Start the development server with:

```bash
uvicorn src.main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically provides interactive Swagger/OpenAPI documentation.

Open the following URL in a browser after starting the server:

```text
http://127.0.0.1:8000/docs
```

The OpenAPI specification is also available at:

```text
http://127.0.0.1:8000/openapi.json
```

## Running Tests

Make sure the virtual environment is activated, then run:

```bash
pytest
```

The test suite covers:

- Adding an expense
- Retrieving all expenses
- Filtering expenses by category
- Calculating the overall total
- Calculating totals by category
- Deleting an expense
- Handling nonexistent expenses
- Preventing duplicate expense IDs
- Rejecting invalid expense amounts

All tests should pass successfully.

## API Endpoints

### 1. Add an Expense

**POST** `/expenses`

Creates a new expense.

#### Request

```json
{
  "id": 1,
  "title": "Lunch",
  "amount": 250.50,
  "category": "Food",
  "date": "2026-07-31"
}
```

#### Response

```json
{
  "id": 1,
  "title": "Lunch",
  "amount": "250.5",
  "category": "Food",
  "date": "2026-07-31"
}
```

Returns:

```text
201 Created
```

If an expense with the same ID already exists, the API returns:

```text
409 Conflict
```

---

### 2. View All Expenses

**GET** `/expenses`

Returns all currently stored expenses.

#### Example response

```json
[
  {
    "id": 1,
    "title": "Lunch",
    "amount": "250.5",
    "category": "Food",
    "date": "2026-07-31"
  },
  {
    "id": 2,
    "title": "Bus Ticket",
    "amount": "50",
    "category": "Transport",
    "date": "2026-07-31"
  }
]
```

Returns:

```text
200 OK
```

---

### 3. Filter Expenses by Category

**GET** `/expenses?category={category}`

Returns only expenses belonging to the requested category.

#### Example

```text
GET /expenses?category=Food
```

The category comparison is case-insensitive.

For example, `Food`, `food`, and `FOOD` will match the same category.

Returns:

```text
200 OK
```

---

### 4. Calculate Total Expenses

**GET** `/expenses/total`

Calculates the total amount of all currently stored expenses.

#### Example response

```json
{
  "total": "700.5"
}
```

Returns:

```text
200 OK
```

---

### 5. Calculate Total Expenses by Category

**GET** `/expenses/total?category={category}`

Calculates the total amount for expenses belonging to a specific category.

#### Example

```text
GET /expenses/total?category=Food
```

#### Example response

```json
{
  "category": "Food",
  "total": "650.5"
}
```

The category comparison is case-insensitive.

Returns:

```text
200 OK
```

---

### 6. Delete an Expense

**DELETE** `/expenses/{expense_id}`

Deletes an expense using its ID.

#### Example

```text
DELETE /expenses/1
```

#### Successful response

```json
{
  "message": "Expense deleted successfully",
  "id": 1
}
```

Returns:

```text
200 OK
```

If the specified expense does not exist, the API returns:

```text
404 Not Found
```

## Validation

Expense data is validated using Pydantic.

The following validation rules are implemented:

| Field | Validation |
|---|---|
| `id` | Must be greater than 0 |
| `title` | Cannot be empty |
| `amount` | Must be greater than 0 |
| `category` | Cannot be empty |
| `date` | Must be a valid date |

Invalid request data results in:

```text
422 Unprocessable Entity
```

The API also prevents duplicate expense IDs and returns:

```text
409 Conflict
```

for duplicate IDs.

## Error Handling

The API uses the following HTTP status codes:

| Status Code | Meaning |
|---|---|
| `200` | Request completed successfully |
| `201` | Expense successfully created |
| `404` | Expense not found |
| `409` | Duplicate expense ID |
| `422` | Invalid request data |

## Data Storage

The application uses an in-memory Python list to store expenses.

This was intentionally chosen because the assignment allows in-memory storage and does not require a database.

### Important limitation

Data is not persistent.

When the application is restarted, previously stored expenses are cleared.

For a production application, persistent storage such as SQLite or PostgreSQL could be introduced.

## Design Decisions

### FastAPI

FastAPI was selected because it provides a lightweight way to build REST APIs and includes automatic request validation and OpenAPI documentation.

The application also benefits from FastAPI's interactive Swagger UI for manual API testing.

### Pydantic Validation

Pydantic models are used to validate incoming expense data.

This ensures that invalid values such as negative amounts or empty titles are rejected before being processed.

### In-Memory Storage

An in-memory list was used instead of a database because persistent storage is not required for this assignment.

This keeps the implementation small and easy to run without additional infrastructure.

### Decimal for Monetary Values

`Decimal` is used for expense amounts to provide appropriate decimal arithmetic for monetary calculations.

## Testing

Automated tests are implemented using Pytest and FastAPI's `TestClient`.

The test suite covers both normal operations and error cases, including:

- Creating expenses
- Retrieving expenses
- Filtering by category
- Calculating overall totals
- Calculating category totals
- Deleting expenses
- Deleting nonexistent expenses
- Duplicate expense IDs
- Invalid expense amounts

Run the tests with:

```bash
pytest
```

## Limitations

This project intentionally focuses on the requirements of the assignment.

Current limitations include:

- Data is lost when the application restarts
- No database persistence
- No authentication or authorization
- No user accounts
- No pagination
- No advanced search
- No production deployment configuration

These features are outside the scope of the current implementation.

## Future Improvements

Possible future improvements include:

- Persistent database storage
- User authentication
- Advanced expense search
- Monthly expense summaries
- Pagination
- Docker support
- Logging
- Cloud deployment

## License

This project was created as part of the Diligent Software Engineering Apprenticeship 2026 assignment.
