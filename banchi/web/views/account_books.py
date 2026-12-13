from xmlrpc import client
from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required
import datetime
import decimal
from collections import OrderedDict


from banchi_client import models
from banchi_client.api.v1 import (
    create_v1_account_books_post,
    create_v1_transactions_post,
    update_v1_account_books_account_book_id_put,
    update_v1_transactions_transaction_id_put,
    get_all_v1_account_books_get,
    get_all_v1_transactions_get,
    get_v1_account_books_account_book_id_get,
    get_v1_transactions_transaction_id_get,
    get_label_v1_account_books_account_book_id_label_get,
    get_children_v1_account_books_account_book_id_children_get,
    get_summary_by_year_month_v1_account_books_account_book_id_summary_year_month_get,
    get_summaries_v1_account_books_account_book_id_summaries_get,
    get_balance_v1_account_books_account_book_id_balance_get,
    get_balance_by_year_month_v1_account_books_account_book_id_balance_year_month_get,
    delete_v1_account_books_account_book_id_delete,
    delete_v1_transactions_transaction_id_delete,
    get_all_tags_v1_transactions_tags_get,
)

from .. import banchi_api_clients
from .. import forms
from .. import utils

module = Blueprint("account_books", __name__, url_prefix="/account-books")


@module.route("")
@login_required
def index():
    account_id = request.args.get("account_id")
    account_books = []

    if not account_id:
        return redirect("dashboard.index")

    client = banchi_api_clients.client.get_current_client()
    response = get_all_v1_account_books_get.sync(client=client, account_id=account_id)

    account_books = response.account_books
    balances = dict()
    display_account_books = dict()
    now = datetime.datetime.now()

    display_names = utils.account_books.get_display_names(account_books)
    account_book_month_summaries = dict()
    for account_book in account_books:
        display_account_books[account_book.id] = dict(
            name=display_names[account_book.id],
            account_balance=get_balance_v1_account_books_account_book_id_balance_get.sync(
                client=client, account_book_id=account_book.id
            ),
            month_summary=get_summary_by_year_month_v1_account_books_account_book_id_summary_year_month_get.sync(
                client=client,
                account_book_id=account_book.id,
                year=now.year,
                month=now.month,
            ),
            obj=account_book,
        )

    display_account_books = OrderedDict(
        sorted(display_account_books.items(), key=lambda a: a[1]["name"])
    )

    return render_template(
        "/account_books/index.html",
        account_books=account_books,
        balances=balances,
        display_account_books=display_account_books,
    )


@module.route("/create", defaults=dict(account_book_id=None), methods=["GET", "POST"])
@module.route("/<account_book_id>/edit", methods=["GET", "POST"])
@login_required
def create_or_edit(account_book_id):
    form = forms.account_books.AccountBookForm()
    client = banchi_api_clients.client.get_current_client()
    account_book = None
    account_id = request.args.get("account_id")
    parent_id = request.args.get("parent_id", None)

    if account_book_id:
        account_book = get_v1_account_books_account_book_id_get.sync(
            client=client, account_book_id=account_book_id
        )

    if request.method == "GET" and account_book:
        form = forms.account_books.AccountBookForm(obj=account_book)
        form.type.data = account_book.type_
        if account_book.parent:
            form.parent_id.data = account_book.parent.id

    elif request.method == "GET" and not account_book and parent_id:
        parent = get_v1_account_books_account_book_id_get.sync(
            client=client, account_book_id=parent_id
        )

        form.parent_id.data = parent_id
        form.type.data = parent.type_

    if account_book:
        account_id = account_book.account.id

    if account_id:
        response = get_all_v1_account_books_get.sync(
            client=client, account_id=account_id
        )

        account_books = response.account_books

        display_names = utils.account_books.get_display_names(account_books)

        form.parent_id.choices.extend(
            sorted(
                [
                    (account_book.id, display_names[account_book.id])
                    for account_book in account_books
                ],
                key=lambda abn: abn[1],
            )
        )

    if not form.validate_on_submit():
        return render_template(
            "/account_books/create-or-edit.html", form=form, account_book=account_book
        )

    data = form.data.copy()
    if data["parent_id"] == "-":
        data["parent_id"] = None
    if account_id:
        data["account_id"] = account_id
    else:
        data["account_id"] = None

    if not account_book:
        account_book = models.CreatedAccountBook.from_dict(data)
        response = create_v1_account_books_post.sync(client=client, body=account_book)
    else:
        account_book = models.UpdatedAccountBook.from_dict(data)
        response = update_v1_account_books_account_book_id_put.sync(
            client=client, account_book_id=account_book_id, body=account_book
        )

    if not response:
        print("error cannot save")

    account_book_id = response.id
    if response.parent:
        account_book_id = response.parent.id

    return redirect(url_for("account_books.view", account_book_id=account_book_id))


@module.route("/<account_book_id>")
@login_required
def view(account_book_id):
    client = banchi_api_clients.client.get_current_client()
    account_book = get_v1_account_books_account_book_id_get.sync(
        client=client, account_book_id=account_book_id
    )

    args = request.args.to_dict().copy()
    try:
        started_date = datetime.datetime.fromisoformat(args["started_date"])
        args["started_date"] = started_date
    except Exception:
        args.pop("started_date", None)

    try:
        ended_date = datetime.datetime.fromisoformat(args["ended_date"])
        args["ended_date"] = ended_date
    except Exception:
        args.pop("ended_date", None)

    if "description" in args and not args["description"]:
        args.pop("description", None)

    try:
        if "value" in args:
            args["value"] = decimal.Decimal(args["value"])
    except Exception:
        args.pop("value", None)

    args["page"] = int(request.args.get("page", "1"))
    args["size_per_page"] = int(request.args.get("size_per_page", "50"))

    response = get_all_v1_transactions_get.sync(
        client=client,
        from_account_book_id=account_book.id,
        to_account_book_id=account_book.id,
        **args,
    )
    transaction_chunk = response

    label = get_label_v1_account_books_account_book_id_label_get.sync(
        client=client, account_book_id=account_book.id
    )
    balance = get_balance_v1_account_books_account_book_id_balance_get.sync(
        client=client, account_book_id=account_book.id
    )

    now = datetime.datetime.now()

    month_summary = get_summary_by_year_month_v1_account_books_account_book_id_summary_year_month_get.sync(
        client=client, account_book_id=account_book.id, year=now.year, month=now.month
    )

    # print(">>>", month_summary)

    response = get_children_v1_account_books_account_book_id_children_get.sync(
        client=client, account_book_id=account_book.id
    )

    account_book_children = response.account_books
    account_book_children_balance = dict()
    for abc in account_book_children:
        abc_balance = get_balance_v1_account_books_account_book_id_balance_get.sync(
            client=client, account_book_id=abc.id
        )
        account_book_children_balance[abc.id] = abc_balance

    response = get_all_v1_account_books_get.sync(
        client=client, account_id=account_book.account.id
    )
    account_books = response.account_books

    display_names = utils.account_books.get_display_names(account_books)

    form = forms.account_books.TransactionFilterForm(data=args)
    return render_template(
        "/account_books/view.html",
        account_book=account_book,
        account_book_display_names=display_names,
        transaction_chunk=transaction_chunk,
        label=label,
        balance=balance,
        month_summary=month_summary,
        account_book_children=account_book_children,
        account_book_children_balance=account_book_children_balance,
        form=form,
        # account_book_children=account_book_children,
        # get_balance_sub_balance=get_balance_sub_balance,
    )


@module.route("/<account_book_id>/<int:year>/<int:month>")
@login_required
def view_by_year_month(account_book_id, year, month):
    client = banchi_api_clients.client.get_current_client()
    account_book = get_v1_account_books_account_book_id_get.sync(
        client=client, account_book_id=account_book_id
    )

    month_account_book_summary = get_summary_by_year_month_v1_account_books_account_book_id_summary_year_month_get.sync(
        client=client, account_book_id=account_book_id, year=year, month=month
    )

    last_mounth = month - 1
    last_year = year
    if last_mounth == 0:
        last_mounth = 12
        last_year = year - 1

    last_month_account_book_summary = get_summary_by_year_month_v1_account_books_account_book_id_summary_year_month_get.sync(
        client=client,
        account_book_id=account_book_id,
        year=last_year,
        month=last_mounth,
    )

    response = get_all_v1_transactions_get.sync(
        client=client,
        from_account_book_id=account_book.id,
        to_account_book_id=account_book.id,
        year=year,
        month=month,
    )
    transaction_chunk = response

    label = get_label_v1_account_books_account_book_id_label_get.sync(
        client=client, account_book_id=account_book.id
    )
    balance = get_balance_v1_account_books_account_book_id_balance_get.sync(
        client=client, account_book_id=account_book.id
    )

    # response = get_children_v1_account_books_account_book_id_children_get.sync(
    #     client=client, account_book_id=account_book.id
    # )

    # account_book_children = response.account_books
    # account_book_children_balance = dict()
    # for abc in account_book_children:
    #     abc_balance = get_balance_v1_account_books_account_book_id_balance_get.sync(
    #         client=client, account_book_id=abc.id
    #     )
    #     account_book_children_balance[abc.id] = abc_balance

    response = get_all_v1_account_books_get.sync(
        client=client, account_id=account_book.account.id
    )
    account_books = response.account_books

    display_names = utils.account_books.get_display_names(account_books)

    last_month_balance = get_balance_by_year_month_v1_account_books_account_book_id_balance_year_month_get.sync(
        client=client,
        account_book_id=account_book.id,
        year=last_year,
        month=last_mounth,
    )

    return render_template(
        "/account_books/view-year-month.html",
        account_book=account_book,
        account_book_display_names=display_names,
        transaction_chunk=transaction_chunk,
        label=label,
        balance=balance,
        # account_book_children=account_book_children,
        # account_book_children_balance=account_book_children_balance,
        month_summary=month_account_book_summary,
        last_month_account_book_summary=last_month_account_book_summary,
        last_month_balance=last_month_balance,
    )


@module.route("/<account_book_id>/all-transactions")
@login_required
def view_recursive_transactions(account_book_id):
    client = banchi_api_clients.client.get_current_client()
    account_book = get_v1_account_books_account_book_id_get.sync(
        client=client, account_book_id=account_book_id
    )

    response = get_all_v1_transactions_get.sync(
        client=client,
        from_account_book_id=account_book.id,
        to_account_book_id=account_book.id,
    )
    transactions = response.transactions

    label = get_label_v1_account_books_account_book_id_label_get.sync(
        client=client, account_book_id=account_book.id
    )
    balance = get_balance_v1_account_books_account_book_id_balance_get.sync(
        client=client, account_book_id=account_book.id
    )

    response = get_all_v1_account_books_get.sync(
        client=client, account_id=account_book.account.id
    )
    account_books = response.account_books

    display_names = utils.account_books.get_display_names(account_books)

    account_book_children = [
        ab for ab in account_books if ab.parent and ab.parent.id == account_book.id
    ]

    def get_balance_sub_balance(account_book, balance):
        for b in balance:
            if b.id == account_book.id:
                return b
        return None

    return render_template(
        "/account_books/view.html",
        account_book=account_book,
        account_book_display_names=display_names,
        transactions=transactions,
        label=label,
        balance=balance,
        account_book_children=account_book_children,
        get_balance_sub_balance=get_balance_sub_balance,
    )


@module.route(
    "/<account_book_id>/transactions/add-bulk",
    methods=["GET", "POST"],
)
@login_required
def add_bulk_transactions(account_book_id):

    client = banchi_api_clients.client.get_current_client()
    account_book = None

    if account_book_id:
        account_book = get_v1_account_books_account_book_id_get.sync(
            client=client, account_book_id=account_book_id
        )

    account_id = request.args.get("account_id", None)
    if account_book:
        account_id = account_book.account.id

    response = get_all_v1_account_books_get.sync(client=client, account_id=account_id)

    account_books = response.account_books

    all_tags = (
        get_all_tags_v1_transactions_tags_get.sync(
            client=client, account_id=account_id
        ).tags
        if account_id
        else []
    )

    form = forms.transactions.TransactionListForm()

    display_names = utils.account_books.get_display_names(
        account_books, excluse_none_parent=True
    )
    account_book_choices = [
        (str(ab.id), display_names[ab.id])
        for ab in account_books
        if ab.id in display_names
    ]

    account_book_choices = sorted(
        account_book_choices,
        key=lambda abn: abn[1],
    )

    if request.method == "GET":
        [form.transactions.append_entry() for _ in range(9)]

    for sub_form in form.transactions:
        sub_form.to_account_book_id.choices = account_book_choices
        sub_form.from_account_book_id.choices = account_book_choices

        if request.method == "GET" and account_book:
            sub_form.from_account_book_id.data = str(account_book.id)
            sub_form.to_account_book_id.data = str(account_book.id)

    if not form.validate_on_submit():

        return render_template(
            "/account_books/add-or-edit-transaction.html",
            account_book=account_book,
            form=form,
            all_tags=all_tags,
        )

    for idx, sub_form in enumerate(form.transactions):
        if (
            not sub_form.data
            or not sub_form.date.data
            or (
                not sub_form.data.get("description_", "").strip()
                or not sub_form.data.get("value", 0)
            )
        ):
            continue

        entry_data = sub_form.data.copy()
        entry_data.pop("csrf_token")
        entry_data["date"] = entry_data["date"].isoformat()
        entry_data["value"] = float(entry_data["value"])
        entry_data["description"] = entry_data["description_"]

        transaction = models.CreatedTransaction.from_dict(entry_data)

        response = create_v1_transactions_post.sync(client=client, body=transaction)

    return redirect(url_for("account_books.view", account_book_id=account_book.id))


@module.route("/<account_book_id>/verify-statement", methods=["GET", "POST"])
@login_required
def verify_statement(account_book_id):
    client = banchi_api_clients.client.get_current_client()
    account_book = get_v1_account_books_account_book_id_get.sync(
        client=client, account_book_id=account_book_id
    )

    form = forms.account_books.VerifyStatementForm()
    report = None
    parse_error = None

    if form.validate_on_submit():
        try:
            statement = utils.bank_statements.parse_statement(
                form.bank.data, form.statement.data.stream, password=form.password.data
            )
        except utils.bank_statements.StatementParseError as error:
            parse_error = str(error)
        else:
            started_date = statement["started_date"].replace(
                hour=0, minute=0, second=0, microsecond=0
            )
            ended_date = statement["ended_date"].replace(
                hour=23, minute=59, second=59, microsecond=999999
            )

            response = get_all_v1_transactions_get.sync(
                client=client,
                from_account_book_id=account_book_id,
                to_account_book_id=account_book_id,
                started_date=started_date,
                ended_date=ended_date,
                size_per_page=1000,
            )
            report = utils.bank_statements.reconcile_statement(
                statement["entries"], account_book_id, response.transactions
            )
            report["account_number"] = statement["account_number"]
            report["started_date"] = statement["started_date"]
            report["ended_date"] = statement["ended_date"]

    return render_template(
        "/account_books/verify-statement.html",
        account_book=account_book,
        form=form,
        report=report,
        parse_error=parse_error,
    )


@module.route(
    "/transactions/add",
    methods=["GET", "POST"],
    defaults=dict(account_book_id=None, transaction_id=None),
)
@module.route(
    "/<account_book_id>/transactions/add",
    methods=["GET", "POST"],
    defaults=dict(transaction_id=None),
)
@module.route(
    "/<account_book_id>/transactions/<transaction_id>/edit", methods=["GET", "POST"]
)
@login_required
def add_or_edit_transaction(account_book_id, transaction_id):
    client = banchi_api_clients.client.get_current_client()
    account_book = None

    if account_book_id:
        account_book = get_v1_account_books_account_book_id_get.sync(
            client=client, account_book_id=account_book_id
        )

    account_id = request.args.get("account_id", None)
    if account_book:
        account_id = account_book.account.id

    response = get_all_v1_account_books_get.sync(client=client, account_id=account_id)

    account_books = response.account_books

    all_tags = (
        get_all_tags_v1_transactions_tags_get.sync(
            client=client, account_id=account_id
        ).tags
        if account_id
        else []
    )

    form = forms.transactions.TransactionForm()

    transaction = None
    if transaction_id:
        transaction = get_v1_transactions_transaction_id_get.sync(
            client=client, transaction_id=transaction_id
        )

        form = forms.transactions.TransactionForm(obj=transaction)

    display_names = utils.account_books.get_display_names(
        account_books, excluse_none_parent=True
    )
    account_book_choices = [
        (str(ab.id), display_names[ab.id])
        for ab in account_books
        if ab.id in display_names
    ]
    to_account_book_choices = account_book_choices

    account_book_choices = sorted(
        account_book_choices,
        key=lambda abn: abn[1],
    )

    # if not transaction:
    #     to_account_book_choices = [
    #         (str(ab.id), ab.display_name)
    #         for ab in response.account_books
    #         if ab != account_book
    #     ]

    #     to_account_book_choices = sorted(
    #         to_account_book_choices,
    #         key=lambda abn: abn[1],
    #     )

    form.to_account_book_id.choices = account_book_choices
    form.from_account_book_id.choices = account_book_choices

    if not form.validate_on_submit():
        if request.method == "GET" and account_book:
            form.from_account_book_id.data = str(account_book.id)
            form.to_account_book_id.data = str(account_book.id)

        if request.method == "GET" and transaction:
            form.to_account_book_id.data = str(transaction.to_account_book.id)
            form.from_account_book_id.data = str(transaction.from_account_book.id)
            form.value.data = decimal.Decimal(form.value.data)
            form.description_.data = transaction.description

        if request.method == "GET" and not transaction:
            prefill_date = request.args.get("date")
            prefill_value = request.args.get("value")
            prefill_description = request.args.get("description")
            prefill_direction = request.args.get("direction")

            if prefill_date:
                try:
                    form.date.data = datetime.datetime.fromisoformat(prefill_date)
                except ValueError:
                    pass

            if prefill_value:
                try:
                    form.value.data = decimal.Decimal(prefill_value)
                except decimal.InvalidOperation:
                    pass

            if prefill_description:
                form.description_.data = prefill_description

            if account_book and prefill_direction == "withdrawal":
                form.from_account_book_id.data = str(account_book.id)
                form.to_account_book_id.data = ""
            elif account_book and prefill_direction == "deposit":
                form.to_account_book_id.data = str(account_book.id)
                form.from_account_book_id.data = ""

        # if not transaction:
        #     form.from_account_book_id.render_kw = {"disabled": ""}

        return render_template(
            "/account_books/add-or-edit-transaction.html",
            account_book=account_book,
            form=form,
            all_tags=all_tags,
        )

    data = form.data.copy()
    data.pop("csrf_token")

    data["date"] = data["date"].isoformat()
    data["value"] = float(data["value"])
    data["description"] = data["description_"]
    if not transaction:
        transaction = models.CreatedTransaction.from_dict(data)
        response = create_v1_transactions_post.sync(client=client, body=transaction)
    else:
        transaction = models.UpdatedTransaction.from_dict(data)
        response = update_v1_transactions_transaction_id_put.sync(
            client=client, body=transaction, transaction_id=transaction_id
        )
    if not account_book:
        account_book = response.from_account_book

    return redirect(url_for("account_books.view", account_book_id=account_book.id))


@module.route("/<account_book_id>/transactions/<transaction_id>/delete")
@login_required
def delete_transaction(account_book_id, transaction_id):
    client = banchi_api_clients.client.get_current_client()
    transaction = delete_v1_transactions_transaction_id_delete.sync(
        client=client, transaction_id=transaction_id
    )

    return redirect(url_for("account_books.view", account_book_id=account_book_id))


@module.route("/<account_book_id>/delete")
@login_required
def delete(account_book_id):
    client = banchi_api_clients.client.get_current_client()
    account_book = delete_v1_account_books_account_book_id_delete.sync(
        client=client, account_book_id=account_book_id
    )

    return redirect(url_for("account_books.index", account_id=account_book.account.id))


@module.route("/<account_book_id>/summary")
@login_required
def summary(account_book_id):
    client = banchi_api_clients.client.get_current_client()
    account_book = get_v1_account_books_account_book_id_get.sync(
        client=client, account_book_id=account_book_id
    )
    account_book_summaries = (
        get_summaries_v1_account_books_account_book_id_summaries_get.sync(
            client=client, account_book_id=account_book_id
        )
    )

    years = list(
        set([summary.year for summary in account_book_summaries.account_book_summaries])
    )
    years.sort(reverse=True)

    # Series for the summary charts: one point per year, and twelve per month
    # of each year (months without a summary stay at 0).
    yearly = {
        year: dict(income=0.0, expense=0.0, balance=0.0) for year in sorted(years)
    }
    monthly = {
        year: dict(income=[0.0] * 12, expense=[0.0] * 12, balance=[0.0] * 12)
        for year in years
    }
    for item in account_book_summaries.account_book_summaries:
        values = dict(
            income=float(item.increase),
            expense=float(item.decrease),
            balance=float(item.balance),
        )
        for key, value in values.items():
            yearly[item.year][key] += value
            monthly[item.year][key][item.month - 1] += value

    chart_data = dict(
        view_url=url_for("account_books.view", account_book_id=account_book.id),
        yearly=dict(
            years=list(yearly),
            income=[round(v["income"], 2) for v in yearly.values()],
            expense=[round(v["expense"], 2) for v in yearly.values()],
            balance=[round(v["balance"], 2) for v in yearly.values()],
        ),
        monthly={
            str(year): {key: [round(v, 2) for v in series] for key, series in data.items()}
            for year, data in monthly.items()
        },
    )

    return render_template(
        "/account_books/summary.html",
        account_book_summaries=account_book_summaries.account_book_summaries,
        account_book=account_book,
        years=years,
        chart_data=chart_data,
    )
