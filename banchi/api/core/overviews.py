"""Accounting overview of one account, computed directly from its transactions.

Balances follow the same sign rule as the account book balance code: for
credit-normal books (income, equity, liability, credit card) money leaving the
book raises its balance; for every other type money arriving raises it.
"""

import collections
import datetime

from banchi.api import models, schemas

CREDIT_NORMAL_TYPES = {"income", "equity", "liability", "credit card"}
ASSET_TYPES = {"asset", "bank", "cash", "stock", "multual fund", "trading"}
LIABILITY_TYPES = {"liability", "credit card"}


def _dbref_id(field):
    return {"$getField": {"field": {"$literal": "$id"}, "input": f"${field}"}}


async def _get_monthly_flows(account_book_ids):
    """Sum transaction values by (from book, to book, year, month)."""
    pipeline = [
        {
            "$match": {
                "status": "active",
                "$or": [
                    {"from_account_book.$id": {"$in": account_book_ids}},
                    {"to_account_book.$id": {"$in": account_book_ids}},
                ],
            }
        },
        {
            "$group": {
                "_id": {
                    "from": _dbref_id("from_account_book"),
                    "to": _dbref_id("to_account_book"),
                    "year": {"$year": "$date"},
                    "month": {"$month": "$date"},
                },
                "total": {"$sum": "$value"},
            }
        },
    ]
    return (
        await models.transactions.Transaction.find()
        .aggregate(pipeline)
        .to_list()
    )


def _category_of(book_id, books):
    """The book's top-level category: the ancestor just below its type's root."""
    chain = [book_id]
    book_type = books[book_id]["type"]
    while True:
        parent_id = books[chain[-1]]["parent_id"]
        if parent_id not in books or books[parent_id]["type"] != book_type:
            break
        chain.append(parent_id)
    return chain[-2] if len(chain) >= 2 else chain[-1]


def _categories(changes, books, book_type, year):
    amounts = collections.defaultdict(float)
    for book_id, by_month in changes.items():
        if books[book_id]["type"] != book_type:
            continue
        total = sum(v for (y, _), v in by_month.items() if y == year)
        if total:
            amounts[_category_of(book_id, books)] += total

    return [
        schemas.overviews.OverviewCategory(
            account_book_id=book_id,
            name=books[book_id]["name"],
            amount=round(amount, 2),
        )
        for book_id, amount in sorted(amounts.items(), key=lambda i: -i[1])
        if round(amount, 2) != 0
    ]


async def get_account_overview(db_account, year=None):
    db_account_books = await models.account_books.AccountBook.find(
        models.account_books.AccountBook.account.id == db_account.id,
        models.account_books.AccountBook.status == "active",
    ).to_list()

    books = {
        book.id: dict(
            type=str(getattr(book.type, "value", book.type)),
            name=book.name,
            parent_id=book.parent.ref.id if book.parent else None,
        )
        for book in db_account_books
    }

    # changes[book_id][(year, month)] = signed balance change of that book
    changes = collections.defaultdict(lambda: collections.defaultdict(float))
    for row in await _get_monthly_flows(list(books)):
        key = (row["_id"]["year"], row["_id"]["month"])
        value = float(row["total"].to_decimal())
        from_id, to_id = row["_id"]["from"], row["_id"]["to"]
        if from_id in books:
            sign = 1 if books[from_id]["type"] in CREDIT_NORMAL_TYPES else -1
            changes[from_id][key] += sign * value
        if to_id in books:
            sign = -1 if books[to_id]["type"] in CREDIT_NORMAL_TYPES else 1
            changes[to_id][key] += sign * value

    years = sorted({y for by_month in changes.values() for (y, _) in by_month})
    if year is None:
        current_year = datetime.date.today().year
        year = current_year if current_year in years or not years else years[-1]

    # Totals per type and per (year, month).
    type_month = collections.defaultdict(lambda: collections.defaultdict(float))
    for book_id, by_month in changes.items():
        for key, value in by_month.items():
            type_month[books[book_id]["type"]][key] += value

    def type_total(types, until=None, only=None):
        return sum(
            value
            for book_type in types
            for key, value in type_month[book_type].items()
            if (until is None or key <= until) and (only is None or key == only)
        )

    def net_worth_until(key):
        return type_total(ASSET_TYPES, until=key) - type_total(
            LIABILITY_TYPES, until=key
        )

    months = []
    for month in range(1, 13):
        income = type_total({"income"}, only=(year, month))
        expense = type_total({"expense"}, only=(year, month))
        months.append(
            schemas.overviews.OverviewMonth(
                month=month,
                income=round(income, 2),
                expense=round(expense, 2),
                net=round(income - expense, 2),
                net_worth=round(net_worth_until((year, month)), 2),
            )
        )

    yearly = []
    for y in years:
        income = sum(v for (yy, _), v in type_month["income"].items() if yy == y)
        expense = sum(v for (yy, _), v in type_month["expense"].items() if yy == y)
        yearly.append(
            schemas.overviews.OverviewYear(
                year=y,
                income=round(income, 2),
                expense=round(expense, 2),
                net=round(income - expense, 2),
            )
        )

    year_end = (year, 12)
    assets = type_total(ASSET_TYPES, until=year_end)
    liabilities = type_total(LIABILITY_TYPES, until=year_end)
    income = sum(m.income for m in months)
    expense = sum(m.expense for m in months)

    balances_by_type = [
        schemas.overviews.OverviewTypeBalance(
            type=book_type, balance=round(type_total({book_type}, until=year_end), 2)
        )
        for book_type in sorted(type_month)
        if book_type not in ("income", "expense")
        and round(type_total({book_type}, until=year_end), 2) != 0
    ]

    return schemas.overviews.AccountOverview(
        account_id=db_account.id,
        account_name=db_account.name,
        currency=db_account.currency,
        year=year,
        years=years,
        totals=schemas.overviews.OverviewTotals(
            assets=round(assets, 2),
            liabilities=round(liabilities, 2),
            equity=round(type_total({"equity"}, until=year_end), 2),
            net_worth=round(assets - liabilities, 2),
        ),
        period=schemas.overviews.OverviewPeriod(
            income=round(income, 2),
            expense=round(expense, 2),
            net=round(income - expense, 2),
            savings_rate=round((income - expense) / income, 4) if income > 0 else None,
        ),
        months=months,
        yearly=yearly,
        balances_by_type=balances_by_type,
        expense_categories=_categories(changes, books, "expense", year),
        income_categories=_categories(changes, books, "income", year),
    )
