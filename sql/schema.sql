DROP DATABASE IF EXISTS healthcare_analytics;

CREATE DATABASE healthcare_analytics;

USE healthcare_analytics;

CREATE TABLE appointments (

    AppointmentID INT PRIMARY KEY,

    PatientID INT,

    PatientName VARCHAR(100),

    Age INT,

    Gender VARCHAR(20),

    City VARCHAR(100),

    Department VARCHAR(100),

    DoctorName VARCHAR(100),

    BookingDate DATE,

    AppointmentDate DATE,

    Status VARCHAR(30),

    WaitingDays INT,

    InsuranceType VARCHAR(50),

    ConsultationFee DECIMAL(10,2)

);