from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OverviewCategory")


@_attrs_define
class OverviewCategory:
    """
    Attributes:
        account_book_id (str):  Example: 5eb7cf5a86d9755df3a6c593.
        name (str):  Example: Food.
        amount (float | Unset):  Default: 0.0. Example: 0.0.
    """

    account_book_id: str
    name: str
    amount: float | Unset = 0.0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_book_id = self.account_book_id

        name = self.name

        amount = self.amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_book_id": account_book_id,
                "name": name,
            }
        )
        if amount is not UNSET:
            field_dict["amount"] = amount

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_book_id = d.pop("account_book_id")

        name = d.pop("name")

        amount = d.pop("amount", UNSET)

        overview_category = cls(
            account_book_id=account_book_id,
            name=name,
            amount=amount,
        )

        overview_category.additional_properties = d
        return overview_category

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
