



# abstraction, encap 

from abc import ABC, abstractmethod


class Device(ABC):
    
    def __init__(self, name):
        #* private variable, can only control with @property
        self.__toggle = False 
        self.name = name 
    
    
    #* property allows you to just put ".property" no () after AND most of all control private data 
    @property
    def is_on(self):
        if self.__toggle == True:
            return True 
        else:
            return False
    

    def turn_on(self):
        self.__toggle = True 
    
    def turn_off(self):
        self.__toggle = False 
    

    @abstractmethod
    def status(self):
        pass 

            
            
class Light(Device):
    
    def __init__(self, name, brightness=100):
        super().__init__(name)
        self.brightness = brightness
        
    
    def set_brightness(self, level):
        
        if level < 0 or level > 100:
            raise ValueError("Brightness must be between 0 and 100")
            
        self.brightness = level
    
    
    def status(self):
        if self.is_on:
            return f"{self.name}: on at {self.brightness}%"
        else:
            return f"{self.name}: off"
    
    

class Fan(Device):
    
    def __init__(self, name, speed=1):
        super().__init__(name) 
        self.speed = speed 
    
    
    def status(self):
        if self.is_on:
            return f"{self.name}: on at speed {self.speed}"
        else:
            return f"{self.name}: off"
    
    
    
    

class Room:
    def __init__(self, name):
        self.name = name 
        self.devices = []

    def add_device(self, device):
        self.devices.append(device)



#* composition, home owns a room
class Home:
    def __init__(self):
        self.room_list = []

    def add_room(self, name):
        room = Room(name)
        self.room_list.append(room)
        
        return room 
    

    def report(self):
        self.report_list = []
        
        for room in self.room_list:
            for device in room.devices:
                self.report_list.append(device.status())
                
        return self.report_list


    def all_off(self):
        
        for room in self.room_list:
            for device in room.devices:
                device.turn_off()
                
            



home = Home()
living = home.add_room("Living Room")
bedroom = home.add_room("Bedroom")

lamp = Light("Lamp")
fan = Fan("Fan", speed=3)
night = Light("Nightlight", brightness=20)
living.add_device(lamp)
living.add_device(fan)
bedroom.add_device(night)

lamp.turn_on()
fan.turn_on()
lamp.set_brightness(60)
print(home.report())

try:
    lamp.set_brightness(150)
except ValueError:
    print("Invalid brightness")

home.all_off()
print(home.report())
print(lamp.is_on)



# output: 
# ['Lamp: on at 60%', 'Fan: on at speed 3', 'Nightlight: off']
# Invalid brightness
# ['Lamp: off', 'Fan: off', 'Nightlight: off']
# False