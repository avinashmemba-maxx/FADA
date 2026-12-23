# ---------------------------------------------------------
study_threshold = 5

# Simple Probability: P(Passing)
p_pass = (df['Passed'] == 1).mean()

# Simple Probability: P(Study Hours >= 5)
p_high_study = (df['Study_Hours'] >= study_threshold).mean()

# Joint Probability: P(Passing AND Study Hours >= 5)
p_pass_and_high_study = ((df['Passed'] == 1) & (df['Study_Hours'] >= study_threshold)).mean()

# Conditional Probability: P(Passing | Study Hours >= 5)
high_study_group = df[df['Study_Hours'] >= study_threshold]
p_pass_given_high_study = (high_study_group['Passed'] == 1).mean()

# Conditional Probability: P(Passing | Study Hours < 5) for comparison
low_study_group = df[df['Study_Hours'] < study_threshold]
p_pass_given_low_study = (low_study_group['Passed'] == 1).mean()

print("\n--- Probability Calculations ---")
print(f"P(Pass)                           = {p_pass:.4f} ({p_pass*100:.1f}%)")
print(f"P(Study Hours >= {study_threshold})               = {p_high_study:.4f} ({p_high_study*100:.1f}%)")
print(f"P(Pass AND Study Hours >= {study_threshold})      = {p_pass_and_high_study:.4f} ({p_pass_and_high_study*100:.1f}%)")
print(f"P(Pass | Study Hours >= {study_threshold})        = {p_pass_given_high_study:.4f} ({p_pass_given_high_study*100:.1f}%)")
print(f"P(Pass | Study Hours < {study_threshold})         = {p_pass_given_low_study:.4f} ({p_pass_given_low_study*100:.1f}%)")
