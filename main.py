import os
os.system('cls')
class MinecraftBot:
    def __init__(self,id,level):
        self.botname= id
        self.level= level
        self.battery_level= 100
        if level>=100:
            self.speed= "Efficiency V"
        elif level>=80:
            self.speed= "Efficiency IV"
        elif level>=60:
            self.speed= "Efficiency III"
        elif level>=40:
            self.speed= "Efficiency II"
        elif level>=20:
            self.speed= "Efficiency I"
        else:
            self.speed="Normal"
    def charge(self):
        self.battery_level= 100
        print(f"Bot {self.botname} is now fully recharged")
class Mining_Bot(MinecraftBot):
    def Mine(self):
        self.battery_level-=30
        print(f"{self.botname} lvl.{self.level} is mining Diamonds with {self.speed}! Battery dropped to {self.battery_level}%")
class Farming_Bot(MinecraftBot):
    def Farm(self):
        self.battery_level-=15
        print(f"{self.botname} lvl.{self.level} is farming Wheats with {self.speed}! Battery dropped to {self.battery_level}%")
print("--- Spawning Your Automation Network ---")
miner = Mining_Bot("Miner_Alpha", 81)
farmer = Farming_Bot("Farmer_Beta", 45)
miner.Mine()
farmer.Farm()
print("\n--- Low Battery Warning Protocol ---")
farmer.charge()
print(f"Farmer Beta Current Battery: {farmer.battery_level}%")
