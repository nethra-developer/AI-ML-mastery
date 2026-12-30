class Car :
    def __init__(self, model, company) :
        if not model:
            raise ValueError("Model is empty.")
        if not company:
            raise ValueError("Company isn't filled in.")
        self.model = model
        self.company = company
    def __str__(self):
            return(f"{self.model} is made by {self.company}.")
    def slogan(self):
         return(f"Drive the {self.model}.")
    

first = Car("LC300", "Toyota")
second = Car("Urus", "Lamborghini")

print(first)
print(second)
print(first.slogan())
print(second.slogan())
