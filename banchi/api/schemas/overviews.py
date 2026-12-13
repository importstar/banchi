from beanie import PydanticObjectId
from pydantic import BaseModel, Field

from .account_books import AccountTypeEnum
from .accounts import CurrencyEnum


class OverviewTotals(BaseModel):
    assets: float = Field(default=0, example=0.0)
    liabilities: float = Field(default=0, example=0.0)
    equity: float = Field(default=0, example=0.0)
    net_worth: float = Field(default=0, example=0.0)


class OverviewPeriod(BaseModel):
    income: float = Field(default=0, example=0.0)
    expense: float = Field(default=0, example=0.0)
    net: float = Field(default=0, example=0.0)
    savings_rate: float | None = Field(default=None, example=0.25)


class OverviewMonth(BaseModel):
    month: int = Field(..., example=1)
    income: float = Field(default=0, example=0.0)
    expense: float = Field(default=0, example=0.0)
    net: float = Field(default=0, example=0.0)
    net_worth: float = Field(default=0, example=0.0)


class OverviewYear(BaseModel):
    year: int = Field(..., example=2026)
    income: float = Field(default=0, example=0.0)
    expense: float = Field(default=0, example=0.0)
    net: float = Field(default=0, example=0.0)


class OverviewTypeBalance(BaseModel):
    type: AccountTypeEnum
    balance: float = Field(default=0, example=0.0)


class OverviewCategory(BaseModel):
    account_book_id: PydanticObjectId
    name: str = Field(..., example="Food")
    amount: float = Field(default=0, example=0.0)


class AccountOverview(BaseModel):
    account_id: PydanticObjectId
    account_name: str
    currency: CurrencyEnum
    year: int = Field(..., example=2026)
    years: list[int] = []

    totals: OverviewTotals
    period: OverviewPeriod
    months: list[OverviewMonth] = []
    yearly: list[OverviewYear] = []
    balances_by_type: list[OverviewTypeBalance] = []
    expense_categories: list[OverviewCategory] = []
    income_categories: list[OverviewCategory] = []
