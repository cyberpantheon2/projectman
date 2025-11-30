import schedule
import time
from threading import Thread

class NotificationManager:
    def __init__(self):
        self.jobs = []

    def schedule_notifications(self, drug_name, frequency, duration):
        def notify():
            print(f"Reminder: Take your medication - {drug_name}")
        for _ in range(duration):
            if frequency == "Once a day":
                schedule.every().day.at("09:00").do(notify)
            elif frequency == "Twice a day":
                schedule.every().day.at("09:00").do(notify)
                schedule.every().day.at("21:00").do(notify)
            # Add more frequencies as needed

    def run_scheduler(self):
        while True:
            schedule.run_pending()
            time.sleep(1)

    def start(self):
        thread = Thread(target=self.run_scheduler)
        thread.start()
