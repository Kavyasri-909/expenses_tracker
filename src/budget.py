def category_budget_check(df, budgets):
    alerts = []

    for category, limit in budgets.items():
        spent = df[df['category'] == category]['amount'].sum()

        if spent > limit:
            alerts.append(f"⚠️ {category} exceeded! ₹{spent}/{limit}")

    return alerts