import streamlit as st
import pandas as pd
from datetime import date

from database import (
    create_table,
    add_patient,
    view_patients,
    delete_patient,
    update_patient 
)

from model import predict_health

# Create database table
create_table()

# Title
st.title("🏥 Health Prediction Application")
st.info("This application predicts potential health risks using patient blood test results.")

st.sidebar.title("🏥 Health Prediction App")

st.sidebar.info(
    "AI Powered Patient Health Analysis"
)


# Patient Entry Form
st.header("Patient Information")

with st.form("patient_form", clear_on_submit=True,enter_to_submit=False):

    col1, col2 = st.columns(2)

    with col1:
        name = st.text_input("Full Name")
        email = st.text_input("Email Address")
        glucose = st.number_input("Glucose", min_value=0.0)

    with col2:
        dob = st.date_input(
            "Date of Birth",
            min_value=date(1950,1,1),
            max_value=date.today()
        )

        haemoglobin = st.number_input(
            "Haemoglobin",
            min_value=0.0
        )

        cholesterol = st.number_input(
            "Cholesterol",
            min_value=0.0
        )

    submitted = st.form_submit_button("Submit Patient")

    if submitted:

        if name.strip() == "":
            st.error("Please enter Full Name")

        elif "@" not in email:
            st.error("Please enter valid Email")

        else:

            remarks = predict_health(
                glucose,
                haemoglobin,
                cholesterol
            )

            add_patient(
                name,
                str(dob),
                email,
                glucose,
                haemoglobin,
                cholesterol,
                remarks
            )

            st.success("Data Saved Successfully")




# View Records

st.subheader("📋 All Patient Records")

data = view_patients()

df = pd.DataFrame(
    data,
    columns=[
        "ID",
        "Full Name",
        "Date of Birth",
        "Email",
        "Glucose",
        "Haemoglobin",
        "Cholesterol",
        "Remarks"
    ]
)

# Format DOB
if not df.empty:
    df["Date of Birth"] = pd.to_datetime(
        df["Date of Birth"]
    ).dt.strftime("%d-%m-%Y")

# Serial Number
df.index = range(1, len(df) + 1)

# Dashboard Metric
st.metric(
    "Total Patients",
    len(df)
)

# Display Table
st.dataframe(
    df,
    width="stretch",
    hide_index=True
)



# Delete Record


st.subheader("Delete Patient Record")

patient_id = st.number_input(
    "Enter Patient ID to Delete",
    min_value=1,
    step=1
)

if st.button("Delete Record"):

    delete_patient(patient_id)

    st.success("Record Deleted Successfully")


# Update Remarks


st.subheader("✏️ Update Patient Details")

update_id = st.number_input(
    "Patient ID",
    min_value=1,
    step=1,
    key="update"
)

update_name = st.text_input(
    "Updated Name"
)

update_dob = st.date_input(
    "Updated Date of Birth",
    min_value=date(1950, 1, 1),
    max_value=date.today(),
    key="update_dob"
)

update_email = st.text_input(
    "Updated Email"
)

update_glucose = st.number_input(
    "Updated Glucose",
    min_value=0.0,
    key="update_glucose"
)

update_haemoglobin = st.number_input(
    "Updated Haemoglobin",
    min_value=0.0,
    key="update_haemoglobin"
)

update_cholesterol = st.number_input(
    "Updated Cholesterol",
    min_value=0.0,
    key="update_cholesterol"
)

if st.button("Update Patient Details", key="update1"):

    if (
        update_name.strip() == "" or
        update_email.strip() == ""
    ):
        st.error("Please fill all fields before updating.")

    else:

        remarks = predict_health(
            update_glucose,
            update_haemoglobin,
            update_cholesterol
        )

        update_patient(
            update_id,
            update_name,
            str(update_dob),
            update_email,
            update_glucose,
            update_haemoglobin,
            update_cholesterol,
            remarks
        )

        st.success("Patient Record Updated Successfully")


st.markdown("---")
st.caption("Developed by Harathi Gaddam | Junior AI/ML Developer Assessment")