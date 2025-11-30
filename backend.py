from database import Database
from notifications import NotificationManager

class MedicationManager:
    def __init__(self, db: Database):
        self.db = db
        self.notifier = NotificationManager()

    def schedule_medication(self, drug_name, dosage, frequency, duration, special_instructions):
        self.db.add_medication(drug_name, dosage, frequency, duration, special_instructions)
        self.notifier.schedule_notifications(drug_name, frequency, duration)

    def get_adherence_report(self):
        return self.db.get_adherence_data()

    def generate_summary_report(self):
        return self.db.generate_summary_report()

    def link_caregiver(self, caregiver_name, patient_name):
        self.db.link_caregiver(caregiver_name, patient_name)

    def store_prescription(self, file):
        self.db.store_prescription(file)

    def get_prescription_history(self):
        return self.db.get_prescriptions()
