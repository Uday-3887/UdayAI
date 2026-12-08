
def generate_business_insights(
    kpis,
    customer_analysis=None,
    trend_analysis=None
):
    insights = []

    total_sales = kpis.get("total_sales")
    total_profit = kpis.get("total_profit")
    margin = kpis.get("profit_margin")

    if total_sales is not None:
        insights.append(
            f"Total business sales are {total_sales:,.2f}."
        )

    if total_profit is not None:
        if total_profit > 0:
            insights.append(
                f"The business generated a profit of {total_profit:,.2f}."
            )
        elif total_profit < 0:
            insights.append(
                f"The business recorded a loss of {abs(total_profit):,.2f}."
            )
        else:
            insights.append("The business reached break-even profit.")

    if margin is not None:
        insights.append(
            f"Overall profit margin is {margin:.2f}%."
        )

    if customer_analysis:
        highest = customer_analysis.get(
            "highest_revenue_customer"
        )

        if highest:
            customer_id = highest.get("Customer ID")
            sales = highest.get("Sales", 0)

            insights.append(
                f"Top revenue customer is {customer_id} "
                f"with sales of {sales:,.2f}."
            )

    if trend_analysis:
        best = trend_analysis.get("best_sales_month")

        if best:
            insights.append(
                f"Best sales month is {best['Month']} "
                f"with sales of {best['Sales']:,.2f}."
            )

        growth = trend_analysis.get("growth_rate")

        if growth is not None:
            if growth > 0:
                insights.append(
                    f"Sales increased by {growth:.2f}% "
                    "compared with the previous month."
                )
            elif growth < 0:
                insights.append(
                    f"Sales decreased by {abs(growth):.2f}% "
                    "compared with the previous month."
                )
            else:
                insights.append(
                    "Sales remained unchanged compared with the previous month."
                )

    if not insights:
        insights.append("Insufficient data to generate insights.")

    return insights
