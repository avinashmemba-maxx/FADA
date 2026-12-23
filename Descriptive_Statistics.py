key_vars = ['Study_Hours', 'Attendance_Pct', 'Score']

stats_summary = pd.DataFrame({
    'Mean': df[key_vars].mean(),
    'Median': df[key_vars].median(),
    'Mode': [df[col].mode().tolist() for col in key_vars],
    'Variance': df[key_vars].var(),
    'Std_Dev': df[key_vars].std()
})

print("\n--- Descriptive Statistics ---")
display(stats_summary.round(2))
