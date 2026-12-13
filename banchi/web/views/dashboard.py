import datetime
from flask import Blueprint, render_template, request
from flask_login import login_required, current_user

from .. import acl

from .. import banchi_api_clients

from banchi_client import models


from banchi_client.api.v1 import (
    get_all_v1_accounts_get,
    get_all_v1_spaces_get,
    get_overview_v1_accounts_account_id_overview_get,
)


module = Blueprint("dashboard", __name__, url_prefix="/dashboard")


@module.route("/admin")
@acl.roles_required("admin")
def index_admin():
    now = datetime.datetime.now()

    client = banchi_api_clients.client.get_current_client()
    response = get_all_v1_spaces_get.sync(client=client)
    print("response->", response)

    return render_template(
        "/dashboard/index-admin.html",
        now=datetime.datetime.now(),
    )


@module.route("")
@login_required
def index():
    client = banchi_api_clients.client.get_current_client()
    accounts = get_all_v1_accounts_get.sync(client=client)
    accounts = accounts.accounts if accounts else []

    account = next(
        (a for a in accounts if a.id == request.args.get("account_id")),
        accounts[0] if accounts else None,
    )

    overview = None
    if account:
        overview = get_overview_v1_accounts_account_id_overview_get.sync(
            client=client,
            account_id=account.id,
            year=request.args.get("year", type=int),
        )

    return render_template(
        "/dashboard/index-user.html",
        accounts=accounts,
        account=account,
        overview=overview,
    )


@module.route("/me")
@login_required
def me():
    return index_user()
