from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OverviewYear")


@_attrs_define
class OverviewYear:
    """
    Attributes:
        year (int):  Example: 2026.
        income (float | Unset):  Default: 0.0. Example: 0.0.
        expense (float | Unset):  Default: 0.0. Example: 0.0.
        net (float | Unset):  Default: 0.0. Example: 0.0.
    """

    year: int
    income: float | Unset = 0.0
    expense: float | Unset = 0.0
    net: float | Unset = 0.0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        year = self.year

        income = self.income

        expense = self.expense

        net = self.net

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "year": year,
            }
        )
        if income is not UNSET:
            field_dict["income"] = income
        if expense is not UNSET:
            field_dict["expense"] = expense
        if net is not UNSET:
            field_dict["net"] = net

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        year = d.pop("year")

        income = d.pop("income", UNSET)

        expense = d.pop("expense", UNSET)

        net = d.pop("net", UNSET)

        overview_year = cls(
            year=year,
            income=income,
            expense=expense,
            net=net,
        )

        overview_year.additional_properties = d
        return overview_year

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
