// Income / expense / balance charts for the account book summary page.
// Reads its data from <script id="summary-chart-data" type="application/json">.
(function () {
  const dataElement = document.getElementById("summary-chart-data");
  if (!dataElement || typeof echarts === "undefined" || !window.BanchiCharts) {
    return;
  }

  const { MONTHS, flowOption, mount } = window.BanchiCharts;
  const data = JSON.parse(dataElement.textContent);
  const series = (s) => ({
    income: s.income,
    expense: s.expense,
    net: s.balance,
    netLabel: "Balance",
  });

  if (data.yearly.years.length) {
    mount(
      document.getElementById("summary-chart-yearly"),
      flowOption(data.yearly.years.map(String), series(data.yearly)),
      (params) => {
        const target = document.getElementById(`year-${params.name}`);
        if (target) target.scrollIntoView({ behavior: "smooth" });
      }
    );
  }

  document.querySelectorAll("[data-summary-chart-year]").forEach((element) => {
    const year = element.dataset.summaryChartYear;
    if (!data.monthly[year]) return;
    mount(element, flowOption(MONTHS, series(data.monthly[year])), (params) => {
      window.location.href = `${data.view_url}/${year}/${params.dataIndex + 1}`;
    });
  });
})();
