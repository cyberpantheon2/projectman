import sqlite3

class Database:
    def __init__(self, db_name):
        self.conn = sqlite3.connect(db_name)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS medications (
            id INTEGER PRIMARY KEY,
            drug_name TEXT,
            dosage TEXT,
            frequency TEXT,
            duration INTEGER,
            special_instructions TEXT
        )
        """)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS adherence (
            id INTEGER PRIMARY KEY,
            medication_id INTEGER,
            taken BOOLEAN,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
        )
        """)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS caregivers (
            id INTEGER PRIMARY KEY,
            caregiver_name TEXT,
            patient_name TEXT
        )
        """)
        cursor.execute("""
        CREATE TABLE IF NOT EXISTS prescriptions (
            id INTEGER PRIMARY KEY,
            file BLOB
        )
        """)
        self.conn.commit()

    def add_medication(self, drug_name, dosage, frequency, duration, special_instructions):
        cursor = self.conn.cursor()
        cursor.execute("""
        INSERT INTO medications (drug_name, dosage, frequency, duration, special_instructions)
        VALUES (?, ?, ?, ?, ?)
        """, (drug_name, dosage, frequency, duration, special_instructions))
        self.conn.commit()

    def get_adherence_data(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM adherence")
        return cursor.fetchall()

    def generate_summary_report(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM adherence")
        return cursor.fetchall()

    def link_caregiver(self, caregiver_name, patient_name):
        cursor = self.conn.cursor()
        cursor.execute("""
        INSERT INTO caregivers (caregiver_name, patient_name)
        VALUES (?, ?)
        """, (caregiver_name, patient_name))
        self.conn.commit()

    def store_prescription(self, file):
        cursor = self.conn.cursor()
        cursor.execute("""
        INSERT INTO prescriptions (file)
        VALUES (?)
        """, (file.read(),))
        self.conn.commit()

    def get_prescriptions(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM prescriptions")
        return cursor.fetchall()
