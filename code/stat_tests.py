from scipy.stats import ttest_rel
import pandas as pd

# Read the data
data = pd.read_csv("code/data/post-task.csv")
data = data.iloc[:, :9]  # Keep only the first 9 columns
data = data.drop(columns=["Timestamp", "What is your participant ID? ", "Which task did you work on?"])

# Filter the rows for CLARITY and WarningInspector
CLARITY = data[data["Which tool did you use? "] == "CLARITY (which derives the summary rules for grouping warnings)"]
baseline = data[data["Which tool did you use? "] == "WarningInspector"]

# Loop through each metric
for metric in data.columns:
    if metric == "Which tool did you use? ":
        continue

    CLARITY_metric = CLARITY[metric].dropna().astype(float).tolist()
    baseline_metric = baseline[metric].dropna().astype(float).tolist()

    # Calculate T-Test
    t_stat, p_value = ttest_rel(CLARITY_metric, baseline_metric)
    
    # Calculate Variance and Standard Deviation
    CLARITY_variance = pd.Series(CLARITY_metric).var()
    CLARITY_std_dev = pd.Series(CLARITY_metric).std()
    CLARITY_median = pd.Series(CLARITY_metric).median()
    baseline_variance = pd.Series(baseline_metric).var()
    baseline_std_dev = pd.Series(baseline_metric).std()
    baseline_median = pd.Series(baseline_metric).median()

    # Print Results
    print()
    print(f"Metric: {metric}")
    print(f"CLARITY - Variance: {CLARITY_variance}, Std Dev: {CLARITY_std_dev}, Median: {CLARITY_median}")
    print(f"Baseline - Variance: {baseline_variance}, Std Dev: {baseline_std_dev}, Median: {baseline_median}")
    print(f"T-Statistic: {t_stat}")
    print(f"P-Value: {p_value}")
    print()

    if p_value < 0.1:
        print("The difference is statistically significant for", metric)
    else:
        print("The difference is not statistically significant for", metric)
