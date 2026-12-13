// Charts for the accounting overview on the user dashboard.
// Reads the API's AccountOverview from <script id="dashboard-chart-data">.
(function () {
  const dataElement = document.getElementById("dashboard-chart-data");
  if (!dataElement || typeof echarts === "undefined" || !window.BanchiCharts) {
    return;
  }

  const {
    COLORS, MONTHS, formatMoney, formatCompact,
    valueAxis, categoryAxis, line, flowOption, mount,
  } = window.BanchiCharts;
  const data = JSON.parse(dataElement.textContent);
  const byId = (id) => document.getElementById(id);
  const TOP_CATEGORIES = 10;

  const TYPE_LABELS = {
    asset: "Asset",
    bank: "Bank",
    cash: "Cash",
    "credit card": "Credit card",
    equity: "Equity",
    liability: "Liability",
    stock: "Stock",
    "multual fund": "Mutual fund",
    trading: "Trading",
  };

  function emptyState(element, message) {
    if (element) {
      element.classList.add("flex", "items-center", "justify-center", "text-base-content/60");
      element.textContent = message;
    }
  }

  // Ranked horizontal bars, largest first, one hue, value at the bar end.
  function rankedBarOption(rows, color) {
    return {
      textStyle: { color: COLORS.text },
      tooltip: {
        trigger: "item",
        formatter: (p) => `${p.name}<br><b>${formatMoney(p.value)}</b>`,
      },
      grid: { left: 8, right: 64, top: 8, bottom: 8, containLabel: true },
      xAxis: { ...valueAxis(), axisLabel: { show: false }, splitLine: { show: false } },
      yAxis: {
        ...categoryAxis(rows.map((r) => r.name)),
        inverse: true,
        axisLabel: { color: COLORS.text, width: 140, overflow: "truncate" },
      },
      series: [
        {
          type: "bar",
          data: rows.map((r) => ({ value: r.amount, id: r.account_book_id })),
          barMaxWidth: 18,
          itemStyle: { color, borderRadius: [0, 4, 4, 0] },
          label: {
            show: true,
            position: "right",
            color: COLORS.text,
            formatter: (p) => formatCompact(p.value),
          },
        },
      ],
    };
  }

  // Give ranked bar charts a height that fits their rows (36px per bar).
  function mountRanked(element, rows, color, onClick) {
    if (!element) return;
    element.style.height = `${Math.max(rows.length * 36 + 16, 120)}px`;
    mount(element, rankedBarOption(rows, color), onClick);
  }

  function topWithOther(categories) {
    const top = categories.slice(0, TOP_CATEGORIES);
    const rest = categories.slice(TOP_CATEGORIES);
    if (rest.length) {
      top.push({
        name: `Other (${rest.length})`,
        amount: Math.round(rest.reduce((s, c) => s + c.amount, 0) * 100) / 100,
        account_book_id: null,
      });
    }
    return top;
  }

  const openAccountBook = (params) => {
    const id = params.data && params.data.id;
    if (id) window.location.href = `/account-books/${id}`;
  };

  // 1. Income vs expense by month.
  const months = data.months || [];
  mount(
    byId("dashboard-chart-monthly"),
    flowOption(MONTHS, {
      income: months.map((m) => m.income),
      expense: months.map((m) => m.expense),
      net: months.map((m) => m.net),
    })
  );

  // 2. Net worth at each month-end.
  mount(byId("dashboard-chart-net-worth"), {
    textStyle: { color: COLORS.text },
    tooltip: { trigger: "axis", valueFormatter: formatMoney },
    grid: { left: 8, right: 16, top: 16, bottom: 8, containLabel: true },
    xAxis: { ...categoryAxis(MONTHS), boundaryGap: false },
    yAxis: { ...valueAxis(), scale: true },
    series: [line("Net worth", months.map((m) => m.net_worth), COLORS.income, true)],
  });

  // 3. Balance sheet by account type.
  const balances = (data.balances_by_type || []).map((b) => ({
    name: TYPE_LABELS[b.type] || b.type,
    amount: b.balance,
  }));
  if (balances.length) {
    mountRanked(
      byId("dashboard-chart-balance-sheet"),
      balances.sort((a, b) => Math.abs(b.amount) - Math.abs(a.amount)),
      COLORS.income
    );
  } else {
    emptyState(byId("dashboard-chart-balance-sheet"), "No balances yet");
  }

  // 4 & 5. Top categories for the year.
  const categoryCharts = [
    ["dashboard-chart-expense-categories", data.expense_categories, COLORS.expense, "No expenses this year"],
    ["dashboard-chart-income-categories", data.income_categories, COLORS.income, "No income this year"],
  ];
  for (const [id, categories, color, emptyMessage] of categoryCharts) {
    if (categories && categories.length) {
      mountRanked(byId(id), topWithOther(categories), color, openAccountBook);
    } else {
      emptyState(byId(id), emptyMessage);
    }
  }

  // 6. Income vs expense by year.
  const yearly = data.yearly || [];
  if (yearly.length) {
    mount(
      byId("dashboard-chart-yearly"),
      flowOption(
        yearly.map((y) => String(y.year)),
        {
          income: yearly.map((y) => y.income),
          expense: yearly.map((y) => y.expense),
          net: yearly.map((y) => y.net),
        }
      ),
      (params) => {
        const url = new URL(window.location.href);
        url.searchParams.set("year", params.name);
        window.location.href = url.toString();
      }
    );
  } else {
    emptyState(byId("dashboard-chart-yearly"), "No transactions yet");
  }
})();
