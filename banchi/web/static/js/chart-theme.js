// Shared ECharts styling for banchi pages.
// Colors were checked with a colour-vision-deficiency validator against the
// "banchi" light surface: income blue / expense orange / net teal stay apart
// for protan, deutan and tritan viewers (green/red income/expense did not).
window.BanchiCharts = (function () {
  const COLORS = {
    income: "#01729f", // theme primary
    expense: "#e2702e",
    net: "#00a37f",
    text: "#212730", // base-content
    muted: "#6b7079",
    grid: "#e4e1d9", // base-300
    surface: "#fdfcf8", // base-100
  };

  const MONTHS = [
    "Jan", "Feb", "Mar", "Apr", "May", "Jun",
    "Jul", "Aug", "Sep", "Oct", "Nov", "Dec",
  ];

  const formatMoney = (value) =>
    Number(value).toLocaleString(undefined, {
      minimumFractionDigits: 2,
      maximumFractionDigits: 2,
    });

  const formatCompact = (value) =>
    Math.abs(value) >= 1000
      ? Number(value).toLocaleString(undefined, {
          notation: "compact",
          maximumFractionDigits: 1,
        })
      : String(value);

  const valueAxis = () => ({
    type: "value",
    axisLabel: { color: COLORS.muted, formatter: formatCompact },
    splitLine: { lineStyle: { color: COLORS.grid } },
  });

  const categoryAxis = (data) => ({
    type: "category",
    data,
    axisTick: { show: false },
    axisLine: { lineStyle: { color: COLORS.grid } },
    axisLabel: { color: COLORS.muted },
  });

  const bar = (name, data, color) => ({
    name,
    type: "bar",
    data,
    barMaxWidth: 28,
    barGap: "8%",
    itemStyle: { color, borderRadius: [4, 4, 0, 0] },
  });

  const line = (name, data, color, area = false) => ({
    name,
    type: "line",
    data,
    symbol: "circle",
    symbolSize: 8,
    itemStyle: { color, borderColor: COLORS.surface, borderWidth: 2 },
    lineStyle: { color, width: 2 },
    areaStyle: area ? { color, opacity: 0.08 } : undefined,
  });

  // Income/expense bars and a net line over the same categories, one y-axis.
  function flowOption(categories, series) {
    return {
      textStyle: { color: COLORS.text },
      tooltip: {
        trigger: "axis",
        axisPointer: { type: "shadow" },
        valueFormatter: formatMoney,
      },
      legend: { top: 0, textStyle: { color: COLORS.text } },
      grid: { left: 8, right: 8, top: 40, bottom: 8, containLabel: true },
      xAxis: categoryAxis(categories),
      yAxis: valueAxis(),
      series: [
        bar("Income", series.income, COLORS.income),
        bar("Expense", series.expense, COLORS.expense),
        line(series.netLabel || "Net", series.net, COLORS.net),
      ],
    };
  }

  const charts = [];
  function mount(element, option, onClick) {
    if (!element) return null;
    const chart = echarts.init(element);
    chart.setOption(option);
    if (onClick) chart.on("click", onClick);
    charts.push(chart);
    return chart;
  }
  window.addEventListener("resize", () => charts.forEach((c) => c.resize()));

  return {
    COLORS, MONTHS, formatMoney, formatCompact,
    valueAxis, categoryAxis, bar, line, flowOption, mount,
  };
})();
