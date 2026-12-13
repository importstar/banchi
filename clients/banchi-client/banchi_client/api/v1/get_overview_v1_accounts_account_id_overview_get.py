from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.account_overview import AccountOverview
from ...models.http_validation_error import HTTPValidationError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    account_id: str,
    *,
    year: int | None | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_year: int | None | Unset
    if isinstance(year, Unset):
        json_year = UNSET
    else:
        json_year = year
    params["year"] = json_year

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/accounts/{account_id}/overview".format(
            account_id=quote(str(account_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AccountOverview | HTTPValidationError | None:
    if response.status_code == 200:
        response_200 = AccountOverview.from_dict(response.json())

        return response_200

    if response.status_code == 422:
        response_422 = HTTPValidationError.from_dict(response.json())

        return response_422

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AccountOverview | HTTPValidationError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    year: int | None | Unset = UNSET,
) -> Response[AccountOverview | HTTPValidationError]:
    """Get Overview

    Args:
        account_id (str):  Example: 5eb7cf5a86d9755df3a6c593.
        year (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountOverview | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        year=year,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    *,
    client: AuthenticatedClient,
    year: int | None | Unset = UNSET,
) -> AccountOverview | HTTPValidationError | None:
    """Get Overview

    Args:
        account_id (str):  Example: 5eb7cf5a86d9755df3a6c593.
        year (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountOverview | HTTPValidationError
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
        year=year,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    year: int | None | Unset = UNSET,
) -> Response[AccountOverview | HTTPValidationError]:
    """Get Overview

    Args:
        account_id (str):  Example: 5eb7cf5a86d9755df3a6c593.
        year (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountOverview | HTTPValidationError]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        year=year,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    *,
    client: AuthenticatedClient,
    year: int | None | Unset = UNSET,
) -> AccountOverview | HTTPValidationError | None:
    """Get Overview

    Args:
        account_id (str):  Example: 5eb7cf5a86d9755df3a6c593.
        year (int | None | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountOverview | HTTPValidationError
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            year=year,
        )
    ).parsed
