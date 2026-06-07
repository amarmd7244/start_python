# use a property decoratirs i car class to make model attreibute read only
class Car:
    def __init__(self, model):
        self._model=model
    
    @property
    def model(self):
         return self._model  
     
car=Car("tata")
print(car.model)       