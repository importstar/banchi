from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.currency_enum import CurrencyEnum
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.overview_category import OverviewCategory
    from ..models.overview_month import OverviewMonth
    from ..models.overview_period import OverviewPeriod
    from ..models.overview_totals import OverviewTotals
    from ..models.overview_type_balance import OverviewTypeBalance
    from ..models.overview_year import OverviewYear


T = TypeVar("T", bound="AccountOverview")


@_attrs_define
class AccountOverview:
    """
    Attributes:
        account_id (str):  Example: 5eb7cf5a86d9755df3a6c593.
        account_name (str):
        currency (CurrencyEnum):
        year (int):  Example: 2026.
        totals (OverviewTotals):
        period (OverviewPeriod):
        years (list[int] | Unset):
        months (list[OverviewMonth] | Unset):
        yearly (list[OverviewYear] | Unset):
        balances_by_type (list[OverviewTypeBalance] | Unset):
        expense_categories (list[OverviewCategory] | Unset):
        income_categories (list[OverviewCategory] | Unset):
    """

    account_id: str
    account_name: str
    currency: CurrencyEnum
    year: int
    totals: OverviewTotals
    period: OverviewPeriod
    years: list[int] | Unset = UNSET
    months: list[OverviewMonth] | Unset = UNSET
    yearly: list[OverviewYear] | Unset = UNSET
    balances_by_type: list[OverviewTypeBalance] | Unset = UNSET
    expense_categories: list[OverviewCategory] | Unset = UNSET
    income_categories: list[OverviewCategory] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        account_name = self.account_name

        currency = self.currency.value

        year = self.year

        totals = self.totals.to_dict()

        period = self.period.to_dict()

        years: list[int] | Unset = UNSET
        if not isinstance(self.years, Unset):
            years = self.years

        months: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.months, Unset):
            months = []
            for months_item_data in self.months:
                months_item = months_item_data.to_dict()
                months.append(months_item)

        yearly: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.yearly, Unset):
            yearly = []
            for yearly_item_data in self.yearly:
                yearly_item = yearly_item_data.to_dict()
                yearly.append(yearly_item)

        balances_by_type: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.balances_by_type, Unset):
            balances_by_type = []
            for balances_by_type_item_data in self.balances_by_type:
                balances_by_type_item = balances_by_type_item_data.to_dict()
                balances_by_type.append(balances_by_type_item)

        expense_categories: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.expense_categories, Unset):
            expense_categories = []
            for expense_categories_item_data in self.expense_categories:
                expense_categories_item = expense_categories_item_data.to_dict()
                expense_categories.append(expense_categories_item)

        income_categories: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.income_categories, Unset):
            income_categories = []
            for income_categories_item_data in self.income_categories:
                income_categories_item = income_categories_item_data.to_dict()
                income_categories.append(income_categories_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "account_id": account_id,
                "account_name": account_name,
                "currency": currency,
                "year": year,
                "totals": totals,
                "period": period,
            }
        )
        if years is not UNSET:
            field_dict["years"] = years
        if months is not UNSET:
            field_dict["months"] = months
        if yearly is not UNSET:
            field_dict["yearly"] = yearly
        if balances_by_type is not UNSET:
            field_dict["balances_by_type"] = balances_by_type
        if expense_categories is not UNSET:
            field_dict["expense_categories"] = expense_categories
        if income_categories is not UNSET:
            field_dict["income_categories"] = income_categories

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.overview_category import OverviewCategory  # noqa: PLC0415
        from ..models.overview_month import OverviewMonth  # noqa: PLC0415
        from ..models.overview_period import OverviewPeriod  # noqa: PLC0415
        from ..models.overview_totals import OverviewTotals  # noqa: PLC0415
        from ..models.overview_type_balance import OverviewTypeBalance  # noqa: PLC0415
        from ..models.overview_year import OverviewYear  # noqa: PLC0415

        d = dict(src_dict)
        account_id = d.pop("account_id")

        account_name = d.pop("account_name")

        currency = CurrencyEnum(d.pop("currency"))

        year = d.pop("year")

        totals = OverviewTotals.from_dict(d.pop("totals"))

        period = OverviewPeriod.from_dict(d.pop("period"))

        years = cast(list[int], d.pop("years", UNSET))

        _months = d.pop("months", UNSET)
        months: list[OverviewMonth] | Unset = UNSET
        if _months is not UNSET:
            months = []
            for months_item_data in _months:
                months_item = OverviewMonth.from_dict(months_item_data)

                months.append(months_item)

        _yearly = d.pop("yearly", UNSET)
        yearly: list[OverviewYear] | Unset = UNSET
        if _yearly is not UNSET:
            yearly = []
            for yearly_item_data in _yearly:
                yearly_item = OverviewYear.from_dict(yearly_item_data)

                yearly.append(yearly_item)

        _balances_by_type = d.pop("balances_by_type", UNSET)
        balances_by_type: list[OverviewTypeBalance] | Unset = UNSET
        if _balances_by_type is not UNSET:
            balances_by_type = []
            for balances_by_type_item_data in _balances_by_type:
                balances_by_type_item = OverviewTypeBalance.from_dict(balances_by_type_item_data)

                balances_by_type.append(balances_by_type_item)

        _expense_categories = d.pop("expense_categories", UNSET)
        expense_categories: list[OverviewCategory] | Unset = UNSET
        if _expense_categories is not UNSET:
            expense_categories = []
            for expense_categories_item_data in _expense_categories:
                expense_categories_item = OverviewCategory.from_dict(expense_categories_item_data)

                expense_categories.append(expense_categories_item)

        _income_categories = d.pop("income_categories", UNSET)
        income_categories: list[OverviewCategory] | Unset = UNSET
        if _income_categories is not UNSET:
            income_categories = []
            for income_categories_item_data in _income_categories:
                income_categories_item = OverviewCategory.from_dict(income_categories_item_data)

                income_categories.append(income_categories_item)

        account_overview = cls(
            account_id=account_id,
            account_name=account_name,
            currency=currency,
            year=year,
            totals=totals,
            period=period,
            years=years,
            months=months,
            yearly=yearly,
            balances_by_type=balances_by_type,
            expense_categories=expense_categories,
            income_categories=income_categories,
        )

        account_overview.additional_properties = d
        return account_overview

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
