class AgriculturalThreat:

    def __init__(self, threat_id, name, severity):
        self.threat_id = threat_id
        self.name = name
        self.severity = severity

    def display_info(self):
        print("Threat ID:", self.threat_id)
        print("Name:", self.name)
        print("Severity:", self.severity)


class CropDiseaseThreat(AgriculturalThreat):

    def detect_disease(self):
        print("Checking crops for diseases...")
        print("Disease detected: Leaf infection")


class PestThreat(AgriculturalThreat):

    def detect_pests(self):
        print("Checking crops for pests...")
        print("Pests detected: Locusts")


class WaterStressThreat(AgriculturalThreat):

    def check_soil_moisture(self):
        print("Checking soil moisture...")
        print("Warning: Insufficient water")


# Creating objects
disease = CropDiseaseThreat(1, "Crop Disease", "High")
pest = PestThreat(2, "Pest Attack", "Medium")
water = WaterStressThreat(3, "Water Stress", "High")


# Calling methods
print("CROP DISEASE")
disease.display_info()
disease.detect_disease()

print("\nPEST DETECTION")
pest.display_info()
pest.detect_pests()

print("\nWATER STRESS")
water.display_info()
water.check_soil_moisture()