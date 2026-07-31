from datetime import date
from decimal import Decimal
from typing import Optional

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field


app = FastAPI(
    title="Smart Expense Tracker API",
    description="REST API for managing personal expenses",
    version="1.0.0",
)


class Expense(BaseModel):
    id: int = Field(gt=0)
    title: str = Field(min_length=1)
    amount: Decimal = Field(gt=0)
    category: str = Field(min_length=1)
    date: date


class ExpenseCreate(BaseModel):
    id: int = Field(gt=0)
    title: str = Field(min_length=1)
    amount: Decimal = Field(gt=0)
    category: str = Field(min_length=1)
    date: date


expenses: list[Expense] = []


@app.post("/expenses", response_model=Expense, status_code=201)
def add_expense(expense: ExpenseCreate):
    for existing_expense in expenses:
        if existing_expense.id == expense.id:
            raise HTTPException(
                status_code=409,
                detail="Expense with this ID already exists",
            )

    new_expense = Expense(**expense.model_dump())
    expenses.append(new_expense)

    return new_expense


@app.get("/expenses", response_model=list[Expense])
def get_expenses(
    category: Optional[str] = Query(default=None)
):
    if category is None:
        return expenses

    return [
        expense
        for expense in expenses
        if expense.category.lower() == category.lower()
    ]


@app.get("/expenses/total")
def get_total_expenses(
    category: Optional[str] = Query(default=None)
):
    if category is not None:
        matching_expenses = [
            expense
            for expense in expenses
            if expense.category.lower() == category.lower()
        ]

        total = sum(
            (expense.amount for expense in matching_expenses),
            Decimal("0"),
        )

        return {
            "category": category,
            "total": total,
        }

    total = sum(
        (expense.amount for expense in expenses),
        Decimal("0"),
    )

    return {
        "total": total,
    }


@app.delete("/expenses/{expense_id}")
def delete_expense(expense_id: int):
    for index, expense in enumerate(expenses):
        if expense.id == expense_id:
            expenses.pop(index)

            return {
                "message": "Expense deleted successfully",
                "id": expense_id,
            }

    raise HTTPException(
        status_code=404,
        detail="Expense not found",
    )