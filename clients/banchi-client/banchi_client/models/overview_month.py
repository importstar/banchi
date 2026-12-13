from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OverviewMonth")


@_attrs_define
class OverviewMonth:
    """
    Attributes:
        month (int):  Example: 1.
        income (float | Unset):  Default: 0.0. Example: 0.0.
        expense (float | Unset):  Default: 0.0. Example: 0.0.
        net (float | Unset):  Default: 0.0. Example: 0.0.
        net_worth (float | Unset):  Default: 0.0. Example: 0.0.
    """

    month: int
    income: float | Unset = 0.0
    expense: float | Unset = 0.0
    net: float | Unset = 0.0
    net_worth: float | Unset = 0.0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        month = self.month

        income = self.income

        expense = self.expense

        net = self.net

        net_worth = self.net_worth

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "month": month,
            }
        )
        if income is not UNSET:
            field_dict["income"] = income
        if expense is not UNSET:
            field_dict["expense"] = expense
        if net is not UNSET:
            field_dict["net"] = net
        if net_worth is not UNSET:
            field_dict["net_worth"] = net_worth

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        month = d.pop("month")

        income = d.pop("income", UNSET)

        expense = d.pop("expense", UNSET)

        net = d.pop("net", UNSET)

        net_worth = d.pop("net_worth", UNSET)

        overview_month = cls(
            month=month,
            income=income,
            expense=expense,
            net=net,
            net_worth=net_worth,
        )

        overview_month.additional_properties = d
        return overview_month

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
