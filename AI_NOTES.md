# AI Usage Notes

## Overview

I used ChatGPT as an AI development assistant while building the Smart Expense Tracker API. I used it for guidance on project structure, implementation ideas, code generation, testing, debugging, and documentation.

I remained responsible for reviewing the generated code, running it locally, testing the API, and making changes when the observed behavior differed from the expected behavior.

## 1. AI-Generated vs. Developer-Written Work

### AI-assisted/generated

ChatGPT was used to assist with:

- Designing the initial project structure.
- Selecting Python and FastAPI for the implementation.
- Designing the REST API endpoints.
- Generating the initial FastAPI application structure.
- Suggesting Pydantic validation rules.
- Implementing the in-memory expense storage logic.
- Generating the initial automated test suite using Pytest.
- Identifying edge cases to test, including:
  - Duplicate expense IDs
  - Deleting a nonexistent expense
  - Invalid expense amounts
  - Category filtering
- Drafting the README documentation.
- Explaining implementation and testing decisions.

### Developer actions and validation

I personally:

- Created and configured the local Python virtual environment.
- Installed and verified the project dependencies.
- Created the project directories and files.
- Ran the FastAPI application locally.
- Tested the API endpoints through the Swagger UI.
- Added sample expenses and verified the returned results.
- Tested category filtering.
- Tested overall and category-specific totals.
- Tested successful and unsuccessful deletion requests.
- Ran the automated test suite locally.
- Reviewed and fixed a test failure caused by the way FastAPI serialized Decimal values in JSON.
- Verified that the complete test suite passed after the correction.
- Reviewed the generated implementation and documentation for correctness.

## 2. What I Validated or Changed

I did not assume that AI-generated code was correct without testing it.

### Manual API validation

After implementing the API, I tested the following through the interactive Swagger documentation:

- Creating an expense
- Retrieving all expenses
- Filtering expenses by category
- Calculating the overall expense total
- Calculating the total for a specific category
- Deleting an expense
- Attempting to create a duplicate expense ID

The API behavior matched the expected requirements.

### Automated testing

I ran the Pytest suite locally.

The initial test run produced one failure because the API serialized the Decimal amount as a JSON string, while the test expected a numeric value.

The failing assertion was adjusted to match the actual JSON representation after verifying that the API behavior was correct.

After the correction, all 9 tests passed.

## 3. AI Suggestions I Did Not Use

I intentionally kept the implementation within the scope of the assignment instead of adding unnecessary complexity.

### Database

A database such as PostgreSQL or SQLite was not introduced because the assignment explicitly allows in-memory storage and does not require persistent storage.

Using a database would have added configuration and setup complexity without being necessary for the requested functionality.

### Authentication

Authentication and user accounts were not added because they were outside the assignment requirements.

### Docker

Docker was considered as an optional enhancement but was not implemented because only one optional bonus was required and FastAPI's automatic OpenAPI/Swagger documentation provided a simpler bonus opportunity.

### Over-engineering

I avoided adding unnecessary layers, frameworks, or abstractions because the assignment is intended to be completed in approximately four hours and the required functionality can be implemented clearly with a small FastAPI application.

## 4. Reason for Using AI

AI was used as a productivity and learning tool rather than as a substitute for validation.

The main benefits were:

- Faster initial implementation
- Guidance on FastAPI patterns
- Suggestions for useful test cases
- Help identifying and resolving the test failure
- Assistance with documentation

All generated code was run locally and checked against the assignment requirements before being considered part of the final submission.