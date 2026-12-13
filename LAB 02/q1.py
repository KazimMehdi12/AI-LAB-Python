class HealthcareAgent:

    def __init__(self, agent_id, patient_name, status):
        self.agent_id = agent_id
        self.patient_name = patient_name
        self.status = status

    def display_info(self):
        print("Agent ID:", self.agent_id)
        print("Patient Name:", self.patient_name)
        print("Status:", self.status)


class HeartMonitoringAgent(HealthcareAgent):

    def monitor_heart_rate(self):
        print(self.patient_name, "Heart Rate: 75 BPM")
        print("Vital signs are normal.")


class MedicineReminderAgent(HealthcareAgent):

    def remind_medicine(self):
        print("Reminder:", self.patient_name, "Please take your medicine.")


class HealthPredictionAgent(HealthcareAgent):

    def predict_health_risk(self):
        print("Analyzing health data for", self.patient_name)
        print("Health Risk: Low")


# Creating objects
heart = HeartMonitoringAgent(101, "Nadeem", "Active")
medicine = MedicineReminderAgent(102, "Ali", "Active")
prediction = HealthPredictionAgent(103, "Ahmed", "Active")


# Calling methods
print("HEART MONITORING")
heart.display_info()
heart.monitor_heart_rate()

print("\nMEDICINE REMINDER")
medicine.display_info()
medicine.remind_medicine()

print("\nHEALTH PREDICTION")
prediction.display_info()
prediction.predict_health_risk()