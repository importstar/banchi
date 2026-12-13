from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.account_type_enum import AccountTypeEnum
from ..types import UNSET, Unset

T = TypeVar("T", bound="OverviewTypeBalance")


@_attrs_define
class OverviewTypeBalance:
    """
    Attributes:
        type_ (AccountTypeEnum):
        balance (float | Unset):  Default: 0.0. Example: 0.0.
    """

    type_: AccountTypeEnum
    balance: float | Unset = 0.0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_ = self.type_.value

        balance = self.balance

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "type": type_,
            }
        )
        if balance is not UNSET:
            field_dict["balance"] = balance

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        type_ = AccountTypeEnum(d.pop("type"))

        balance = d.pop("balance", UNSET)

        overview_type_balance = cls(
            type_=type_,
            balance=balance,
        )

        overview_type_balance.additional_properties = d
        return overview_type_balance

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
