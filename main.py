import math
from abc import ABC, abstractmethod
from enum import Enum

class Locality:
    def __init__(self, name: str, locality_coefficient: float):
        self.name = name
        self.locality_coefficient = locality_coefficient

class Property(ABC):
    @abstractmethod
    def __init__(self, locality: Locality):
        self.locality = locality

class Estate_type(Enum):
    land = 0.85
    building_site = 9
    forrest = 0.35
    garden = 2

class Estate(Property):
    def __init__(self, locality: Locality, estate_type: Estate_type, area: int):
        super().__init__(locality)
        self.estate_type = estate_type
        self.area = area

    def __str__(self):
        return f'Typ pozemku {self.estate_type}, localita {self.locality.name}, koeficient {self.locality.locality_coefficient}, {self.area} metrů čtverečních, daň {self.calculate_tax()} Kč.'

    def calculate_tax(self):
        return math.ceil(self.area * self.estate_type.value * self.locality.locality_coefficient)
    
class Residence(Property):
    def __init__(self, locality: Locality, area:int, commercial:bool):
        super().__init__(locality)
        self.area = area
        self.commercial = commercial

    def __str__(self):
        if self.commercial:
            typ_nemovitosti = "komerční"
        else:
            typ_nemovitosti = "soukromý"
        return f'Typ nemovitosti {typ_nemovitosti}, localita {self.locality.name}, koeficient {self.locality.locality_coefficient}, {self.area} metrů čtverečních, daň {self.calculate_tax()} Kč.'

    def calculate_tax(self):
        if self.commercial:
            commercial_coefficient = 2
        else:
            commercial_coefficient = 1
        sazba = 15

        return math.ceil(self.area * self.locality.locality_coefficient * sazba * commercial_coefficient)
    
class TaxReport:
    def __init__(self, name: str, property_list: list):
        self.name = name
        self.property_list = property_list

    def add_property(self, property):
        self.property_list.append(property)

    def calculate_tax(self):
        celkova_dan = 0
        for item in self.property_list:
            celkova_dan += item.calculate_tax()
        return celkova_dan
        

    

Manetin = Locality("Manětín", 0.8)
pozemek = Estate(Manetin, Estate_type.land, 900)

print(pozemek.calculate_tax())

dum = Residence(Manetin, 120, 0)
print(dum.calculate_tax())

Brno = Locality("Brno", 3)
kancelar = Residence(Brno, 90, 1)
print(kancelar.calculate_tax())


list1 = [pozemek, dum]
priznani1 = TaxReport("ucetni", list1)
priznani1.add_property(kancelar)
print(priznani1.calculate_tax())






