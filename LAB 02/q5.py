class UAV:

    def __init__(self, uav_id, model):
        self.uav_id = uav_id
        self.model = model
        self.__battery_level = 0

    def set_battery_level(self, level):

        if level >= 0 and level <= 100:
            self.__battery_level = level
            print("Battery updated successfully.")

        else:
            print("Invalid battery level! Enter 0 to 100.")

    def get_battery_level(self):
        return self.__battery_level

    def display_info(self):
        print("UAV ID:", self.uav_id)
        print("Model:", self.model)
        print("Battery Level:", self.__battery_level, "%")


# Creating objects
uav1 = UAV(101, "DJI Mavic")
uav2 = UAV(102, "DJI Phantom")
uav3 = UAV(103, "Autel EVO")


# Updating battery levels
uav1.set_battery_level(85)
uav2.set_battery_level(60)
uav3.set_battery_level(95)

# Displaying information
print("\nUAV 1")
uav1.display_info()

print("\nUAV 2")
uav2.display_info()

print("\nUAV 3")
uav3.display_info()

# Using getter
print("\nRetrieved Battery Levels:")

print("UAV 1:", uav1.get_battery_level())
print("UAV 2:", uav2.get_battery_level())
print("UAV 3:", uav3.get_battery_level())