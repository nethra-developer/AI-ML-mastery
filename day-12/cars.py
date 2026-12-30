class Car :
    count = 0
    def __init__(self, model, company) :
        if not model:
            raise ValueError("Model is empty.")
        self.model = model
        self.company = company
        Car.count += 1
    def __str__(self):
            return(f"{self.model} is made by {self.company}.")
    def slogan(self):
         return(f"Drive the {self.model}.")
    @property
    def company(self):
         return(self._company)
    @company.setter
    def company(self, company):
         if not company:
              raise ValueError("Company not filled in!")
         self._company = company
    @classmethod
    def total(cls):
         return f"Cars made: {cls.count}"

class ElectricCar(Car):
     def __init__(self, model, company, battery):
          super().__init__(model, company)
          self.battery = battery
    

first = Car("LC300", "Toyota")
second = Car("Urus", "Lamborghini")
third = ElectricCar("Roadster", "Tesla", "82kWh")

print(first)
print(second)
print(third)
print(f"Battery: {third.battery}")
print(first.slogan())
print(second.slogan())
print(Car.total())
