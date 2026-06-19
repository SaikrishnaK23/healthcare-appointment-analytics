import pandas as pd
import mysql.connector

# Load cleaned data

df = pd.read_csv(
    "../data/cleaned_appointments.csv"
)

# MySQL connection

conn = mysql.connector.connect(
    host="localhost",
    port=3306,
    user="root",
    password="root",
    database="healthcare_analytics"
)

cursor = conn.cursor()

# Optional: clear table before reload

cursor.execute(
    "TRUNCATE TABLE appointments"
)

insert_query = """
INSERT INTO appointments
(
AppointmentID,
PatientID,
PatientName,
Age,
Gender,
City,
Department,
DoctorName,
BookingDate,
AppointmentDate,
Status,
WaitingDays,
InsuranceType,
ConsultationFee
)
VALUES
(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
"""

for _, row in df.iterrows():

    values = (

        int(row["AppointmentID"]),

        int(row["PatientID"]),

        row["PatientName"],

        int(row["Age"]),

        row["Gender"],

        row["City"],

        row["Department"],

        row["DoctorName"],

        row["BookingDate"],

        row["AppointmentDate"],

        row["Status"],

        int(row["WaitingDays"]),

        row["InsuranceType"],

        float(row["ConsultationFee"])
    )

    cursor.execute(
        insert_query,
        values
    )

conn.commit()

print(
    cursor.rowcount,
    "records inserted"
)

cursor.close()
conn.close()
