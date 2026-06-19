import pandas as pd
import numpy as np
from faker import Faker
from datetime import timedelta

fake = Faker()

np.random.seed(42)

NUM_RECORDS = 15000

departments = {
    "Cardiology": [
        "Dr. Sharma",
        "Dr. Rao",
        "Dr. Patel"
    ],
    "Orthopedics": [
        "Dr. Kumar",
        "Dr. Reddy",
        "Dr. Singh"
    ],
    "Neurology": [
        "Dr. Gupta",
        "Dr. Nair"
    ],
    "Dermatology": [
        "Dr. Mehta",
        "Dr. Das"
    ],
    "Pediatrics": [
        "Dr. Verma",
        "Dr. Joseph"
    ],
    "General Medicine": [
        "Dr. Khan",
        "Dr. Prasad"
    ]
}

cities = [
    "Hyderabad",
    "Bangalore",
    "Chennai",
    "Mumbai",
    "Delhi"
]

insurance_types = [
    "Private",
    "Corporate",
    "Government",
    "Self-Pay"
]

records = []

for appointment_id in range(1, NUM_RECORDS + 1):

    patient_id = np.random.randint(
        10000,
        14000
    )

    department = np.random.choice(
        list(departments.keys())
    )

    doctor = np.random.choice(
        departments[department]
    )

    booking_date = fake.date_between(
        start_date="-1y",
        end_date="today"
    )

    waiting_days = np.random.randint(
        0,
        31
    )

    appointment_date = (
        pd.Timestamp(booking_date)
        +
        timedelta(days=waiting_days)
    )

    status = np.random.choice(
        [
            "Completed",
            "No Show",
            "Cancelled"
        ],
        p=[
            0.75,
            0.15,
            0.10
        ]
    )

    consultation_fee = np.random.randint(
        300,
        3000
    )

    records.append({

        "AppointmentID":
            appointment_id,

        "PatientID":
            patient_id,

        "PatientName":
            fake.name(),

        "Age":
            np.random.randint(
                1,
                90
            ),

        "Gender":
            np.random.choice(
                [
                    "Male",
                    "Female"
                ]
            ),

        "City":
            np.random.choice(
                cities
            ),

        "Department":
            department,

        "DoctorName":
            doctor,

        "BookingDate":
            booking_date,

        "AppointmentDate":
            appointment_date,

        "Status":
            status,

        "WaitingDays":
            waiting_days,

        "InsuranceType":
            np.random.choice(
                insurance_types
            ),

        "ConsultationFee":
            consultation_fee
    })

df = pd.DataFrame(records)

# =====================================
# Introduce Data Quality Issues
# =====================================

# Missing Department Values
missing_rows = np.random.choice(
    df.index,
    300,
    replace=False
)

df.loc[
    missing_rows,
    "Department"
] = None

# Missing Insurance
insurance_rows = np.random.choice(
    df.index,
    200,
    replace=False
)

df.loc[
    insurance_rows,
    "InsuranceType"
] = None

# Invalid Waiting Days
bad_waiting_rows = np.random.choice(
    df.index,
    50,
    replace=False
)

df.loc[
    bad_waiting_rows,
    "WaitingDays"
] = -5

# Duplicate Records
duplicates = df.sample(
    200,
    random_state=42
)

df = pd.concat(
    [
        df,
        duplicates
    ],
    ignore_index=True
)

# Inconsistent Department Names
df["Department"] = df["Department"].replace({

    "Cardiology":
        np.random.choice([
            "Cardiology",
            "CARDIOLOGY",
            "cardiology"
        ]),

    "Orthopedics":
        np.random.choice([
            "Orthopedics",
            "ORTHOPEDICS"
        ])
})

df.to_csv(
    "../data/raw_appointments.csv",
    index=False
)

print(
    "Healthcare Dataset Generated Successfully"
)

print(
    "Total Records:",
    len(df)
)
