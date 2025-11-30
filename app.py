import streamlit as st
from backend import MedicationManager
from database import Database
from notifications import NotificationManager

# Initialize database and backend
db = Database("medication_reminder.db")
manager = MedicationManager(db)
notifier = NotificationManager()

# Streamlit UI
st.title("Medication Reminder Management System")

# Tabs for different features
tab1, tab2, tab3, tab4 = st.tabs(["Schedule Medication", "Adherence Tracking", "Caregiver Monitoring", "Prescription History"])

# Tab 1: Schedule Medication
with tab1:
    st.header("Schedule Medication")
    drug_name = st.text_input("Drug Name")
    dosage = st.text_input("Dosage")
    frequency = st.selectbox("Frequency", ["Once a day", "Twice a day", "Every 6 hours", "Every 8 hours"])
    duration = st.number_input("Duration (in days)", min_value=1, step=1)
    special_instructions = st.text_area("Special Instructions (Optional)")
    if st.button("Schedule Medication"):
        manager.schedule_medication(drug_name, dosage, frequency, duration, special_instructions)
        st.success("Medication scheduled successfully!")

# Tab 2: Adherence Tracking
with tab2:
    st.header("Adherence Tracking")
    adherence_data = manager.get_adherence_report()
    st.write("Adherence Report")
    st.dataframe(adherence_data)
    if st.button("Generate Summary Report"):
        report = manager.generate_summary_report()
        st.write(report)

# Tab 3: Caregiver Monitoring
with tab3:
    st.header("Caregiver Monitoring")
    caregiver_name = st.text_input("Caregiver Name")
    patient_name = st.text_input("Patient Name")
    if st.button("Link Caregiver"):
        manager.link_caregiver(caregiver_name, patient_name)
        st.success(f"Caregiver {caregiver_name} linked to patient {patient_name}.")

# Tab 4: Prescription History
with tab4:
    st.header("Prescription History")
    uploaded_file = st.file_uploader("Upload Prescription", type=["jpg", "png", "pdf"])
    if uploaded_file:
        manager.store_prescription(uploaded_file)
        st.success("Prescription uploaded successfully!")
    st.write("Prescription Records")
    prescriptions = manager.get_prescription_history()
    st.dataframe(prescriptions)
