# ==========================================
# SALARY PREDICTION PROJECT
# ==========================================

# Import Libraries
import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import LabelEncoder
from sklearn.metrics import mean_squared_error, r2_score

import joblib

# ==========================================
# LOAD DATASET
# ==========================================

# Read tab-separated CSV file
df = pd.read_csv("data.csv", sep="\t")

# Show dataset
print("\nDataset Preview:")
print(df.head())

# ==========================================
# HANDLE CATEGORICAL DATA
# ==========================================

# Create encoders
gender_encoder = LabelEncoder()
education_encoder = LabelEncoder()
job_encoder = LabelEncoder()

# Convert text columns into numbers
df["Gender"] = gender_encoder.fit_transform(df["Gender"])

df["Education Level"] = education_encoder.fit_transform(
    df["Education Level"]
)

df["Job Title"] = job_encoder.fit_transform(
    df["Job Title"]
)

# ==========================================
# TARGET VARIABLE
# ==========================================

y = df["Salary"]

# ==========================================
# SINGLE FEATURE MODEL
# ==========================================

# Use only Years of Experience
X_single = df[["Years of Experience"]]

# Train Test Split
X_train_s, X_test_s, y_train_s, y_test_s = train_test_split(
    X_single,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
single_model = LinearRegression()

single_model.fit(X_train_s, y_train_s)

# Prediction
y_pred_s = single_model.predict(X_test_s)

# Evaluation
rmse_single = np.sqrt(
    mean_squared_error(y_test_s, y_pred_s)
)

r2_single = r2_score(
    y_test_s,
    y_pred_s
)

print("\n==============================")
print("Single Feature Model")
print("==============================")

print("RMSE:", rmse_single)
print("R2 Score:", r2_single)

# ==========================================
# MULTIPLE FEATURE MODEL
# ==========================================

# Use all columns except Salary
X_multi = df.drop("Salary", axis=1)

# Train Test Split
X_train_m, X_test_m, y_train_m, y_test_m = train_test_split(
    X_multi,
    y,
    test_size=0.2,
    random_state=42
)

# Train model
multi_model = LinearRegression()

multi_model.fit(X_train_m, y_train_m)

# Prediction
y_pred_m = multi_model.predict(X_test_m)

# Evaluation
rmse_multi = np.sqrt(
    mean_squared_error(y_test_m, y_pred_m)
)

r2_multi = r2_score(
    y_test_m,
    y_pred_m
)

print("\n==============================")
print("Multiple Feature Model")
print("==============================")

print("RMSE:", rmse_multi)
print("R2 Score:", r2_multi)

# ==========================================
# MODEL COMPARISON
# ==========================================

print("\n==============================")
print("Model Comparison")
print("==============================")

print("Single Feature R2 :", r2_single)
print("Multiple Feature R2 :", r2_multi)

# Select best model
if r2_single > r2_multi:

    best_model = single_model

    print("\nSingle Feature Model is Better")

else:

    best_model = multi_model

    print("\nMultiple Feature Model is Better")

# ==========================================
# SAVE BEST MODEL
# ==========================================

joblib.dump(best_model, "best_salary_model.pkl")

print("\nBest model saved successfully!")

# ==========================================
# SAMPLE PREDICTION
# ==========================================

# If single feature model is better
if r2_single > r2_multi:

    # Only Years of Experience needed
    sample = [[5]]

else:

    # Age, Gender, Education, Job Title, Experience
    sample = [[30, 1, 0, 15, 5]]

# Predict salary
prediction = best_model.predict(sample)

print("\nPredicted Salary:", prediction[0])