correlation_matrix = df[key_vars].corr()

print("\n--- Correlation Matrix (Pearson) ---")
display(correlation_matrix.round(4))
