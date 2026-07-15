from analytics.eda import summary
def markdown_report(df):
    s=summary(df)
    return f"# Hospital Patient Report\n\nPatients: **{s['patients']}**  \nAverage age: **{s['average_age']}**  \nAverage risk: **{s['average_risk']}**"
