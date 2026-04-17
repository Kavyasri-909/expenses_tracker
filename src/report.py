from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet

def generate_report(filename, username, score, df):
    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    content = []

    # -------- TITLE --------
    content.append(Paragraph(f"Expense Report - {username}", styles['Title']))
    content.append(Spacer(1, 12))

    # -------- SCORE --------
    content.append(Paragraph(f"Spending Score: {score}/100", styles['Heading2']))
    content.append(Spacer(1, 12))

    # -------- SUMMARY --------
    total_spend = df['amount'].sum()
    content.append(Paragraph(f"Total Spending: ₹{total_spend}", styles['Normal']))
    content.append(Spacer(1, 12))

    # -------- CATEGORY TABLE --------
    content.append(Paragraph("Category-wise Spending:", styles['Heading3']))
    content.append(Spacer(1, 8))

    category_data = df.groupby("category")["amount"].sum().reset_index()

    table_data = [["Category", "Amount (₹)"]]

    for _, row in category_data.iterrows():
        table_data.append([row['category'], round(row['amount'], 2)])

    table = Table(table_data)

    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),

        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),

        ('GRID', (0, 0), (-1, -1), 1, colors.black),

        ('BACKGROUND', (0, 1), (-1, -1), colors.beige),
    ]))

    content.append(table)
    content.append(Spacer(1, 12))

    # -------- INSIGHT --------
    highest_category = category_data.sort_values(by="amount", ascending=False).iloc[0]

    insight_text = f"Highest spending category: {highest_category['category']} (₹{highest_category['amount']})"
    content.append(Paragraph(insight_text, styles['Normal']))

    # -------- BUILD --------
    doc.build(content)