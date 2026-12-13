from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OverviewPeriod")


@_attrs_define
class OverviewPeriod:
    """
    Attributes:
        income (float | Unset):  Default: 0.0. Example: 0.0.
        expense (float | Unset):  Default: 0.0. Example: 0.0.
        net (float | Unset):  Default: 0.0. Example: 0.0.
        savings_rate (float | None | Unset):  Example: 0.25.
    """

    income: float | Unset = 0.0
    expense: float | Unset = 0.0
    net: float | Unset = 0.0
    savings_rate: float | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        income = self.income

        expense = self.expense

        net = self.net

        savings_rate: float | None | Unset
        if isinstance(self.savings_rate, Unset):
            savings_rate = UNSET
        else:
            savings_rate = self.savings_rate

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if income is not UNSET:
            field_dict["income"] = income
        if expense is not UNSET:
            field_dict["expense"] = expense
        if net is not UNSET:
            field_dict["net"] = net
        if savings_rate is not UNSET:
            field_dict["savings_rate"] = savings_rate

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        income = d.pop("income", UNSET)

        expense = d.pop("expense", UNSET)

        net = d.pop("net", UNSET)

        def _parse_savings_rate(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        savings_rate = _parse_savings_rate(d.pop("savings_rate", UNSET))

        overview_period = cls(
            income=income,
            expense=expense,
            net=net,
            savings_rate=savings_rate,
        )

        overview_period.additional_properties = d
        return overview_period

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
