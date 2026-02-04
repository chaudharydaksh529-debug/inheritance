class vehical:
    def __init__(self , name, maxspeed,mileage):
        self.name = name
        self.maxspeed = maxspeed
        self.mileage = mileage


class bus(vehical):
    pass

school_bus = bus("school volvo",180,12)

print("vehical name:",school_bus.name,"speed",school_bus.maxspeed,"mileage",school_bus.mileage)