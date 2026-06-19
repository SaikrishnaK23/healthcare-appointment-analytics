import pandas as pd

# ==========================================
# Load Raw Dataset
# ==========================================

df = pd.read_csv(
    "../data/raw_appointments.csv"
)

print("\nDataset Loaded")

# ==========================================
# Data Quality Assessment
# ==========================================

original_records = len(df)

duplicate_records = df.duplicated().sum()

missing_department = (
    df["Department"]
    .isnull()
    .sum()
)

missing_insurance = (
    df["InsuranceType"]
    .isnull()
    .sum()
)

invalid_waiting_days = len(
    df[df["WaitingDays"] < 0]
)

# ==========================================
# Data Cleaning
# ==========================================

# Remove duplicates

df.drop_duplicates(
    inplace=True
)

# Fix missing department

df["Department"] = (
    df["Department"]
    .fillna("Unknown")
)

# Fix missing insurance

df["InsuranceType"] = (
    df["InsuranceType"]
    .fillna("Self-Pay")
)

# Remove invalid waiting days

df = df[
    df["WaitingDays"] >= 0
]

# ==========================================
# Standardize Department Names
# ==========================================

department_mapping = {

    "CARDIOLOGY":
        "Cardiology",

    "cardiology":
        "Cardiology",

    "ORTHOPEDICS":
        "Orthopedics"
}

df["Department"] = (
    df["Department"]
    .replace(department_mapping)
)

# ==========================================
# Additional Validation
# ==========================================

# Age must be between 1 and 100

df = df[
    (df["Age"] >= 1)
    &
    (df["Age"] <= 100)
]

# Consultation Fee must be positive

df = df[
    df["ConsultationFee"] > 0
]

# ==========================================
# Final Metrics
# ==========================================

final_records = len(df)

# ==========================================
# Data Quality Report
# ==========================================

quality_report = pd.DataFrame({

    "Metric":[

        "Original Records",

        "Duplicate Records Removed",

        "Missing Departments Fixed",

        "Missing Insurance Fixed",

        "Invalid Waiting Days Removed",

        "Final Records"

    ],

    "Count":[

        original_records,

        duplicate_records,

        missing_department,

        missing_insurance,

        invalid_waiting_days,

        final_records
    ]
})

# ==========================================
# Save Outputs
# ==========================================

quality_report.to_csv(

    "../data/data_quality_report.csv",

    index=False
)

df.to_csv(

    "../data/cleaned_appointments.csv",

    index=False
)

# ==========================================
# Print Summary
# ==========================================

print("\nData Quality Report\n")

print(quality_report)

print(
    "\nCleaning Completed Successfully"
)
