from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="OverviewTotals")


@_attrs_define
class OverviewTotals:
    """
    Attributes:
        assets (float | Unset):  Default: 0.0. Example: 0.0.
        liabilities (float | Unset):  Default: 0.0. Example: 0.0.
        equity (float | Unset):  Default: 0.0. Example: 0.0.
        net_worth (float | Unset):  Default: 0.0. Example: 0.0.
    """

    assets: float | Unset = 0.0
    liabilities: float | Unset = 0.0
    equity: float | Unset = 0.0
    net_worth: float | Unset = 0.0
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        assets = self.assets

        liabilities = self.liabilities

        equity = self.equity

        net_worth = self.net_worth

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if assets is not UNSET:
            field_dict["assets"] = assets
        if liabilities is not UNSET:
            field_dict["liabilities"] = liabilities
        if equity is not UNSET:
            field_dict["equity"] = equity
        if net_worth is not UNSET:
            field_dict["net_worth"] = net_worth

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        assets = d.pop("assets", UNSET)

        liabilities = d.pop("liabilities", UNSET)

        equity = d.pop("equity", UNSET)

        net_worth = d.pop("net_worth", UNSET)

        overview_totals = cls(
            assets=assets,
            liabilities=liabilities,
            equity=equity,
            net_worth=net_worth,
        )

        overview_totals.additional_properties = d
        return overview_totals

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
