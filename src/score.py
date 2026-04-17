def calculate_score(df):
    total = df['amount'].sum()

    essential = df[df['type'] == "Essential"]['amount'].sum()
    lifestyle = df[df['type'] == "Lifestyle"]['amount'].sum()

    if total == 0:
        return 0

    ratio = lifestyle / total

    score = 100 - (ratio * 100)

    return round(score, 2)