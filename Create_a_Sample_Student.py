data = {
    'Student_ID': range(1, 16),
    'Study_Hours': [2, 3, 5, 7, 4, 8, 1, 6, 5, 9, 3, 4, 6, 2, 7],
    'Attendance_Pct': [65, 70, 82, 95, 78, 92, 55, 88, 80, 98, 72, 75, 85, 60, 90],
    'Score': [42, 48, 68, 85, 55, 91, 35, 78, 72, 94, 49, 60, 81, 40, 88]
}

df = pd.DataFrame(data)

# Define "Pass" as Score >= 50 (1 = Pass, 0 = Fail)
df['Passed'] = np.where(df['Score'] >= 50, 1, 0)

print("--- Student Performance Dataset ---")
display(df.head())
