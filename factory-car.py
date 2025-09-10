from abc import ABC,abstractmethod

class Car(ABC):
    @abstractmethod
    def call_suv(self):
        pass
    @abstractmethod
    def call_coupe(self):
        pass

class Benz(Car):
    def call_suv(self):
        return Gla()
    def call_coupe(self):
        return Cls()
class BMW(Car):
    def call_suv(self):
        return X1()
    def call_coupe(self):
        return M2()
class Suv(ABC):
    @abstractmethod
    def create_suv(self):
        pass
class Coupe(ABC):
    @abstractmethod
    def create_coupe(self):
        pass
class Gla(Suv):
    def create_suv(self):
        print("This is Benz Gla ...")
class Cls(Coupe):
    def create_coupe(self):
        print("This is Benz Cls ...")
class X1(Suv):
    def create_suv(self):
        print("This is BMW  X1 ...")
class M2(Coupe):
    def create_coupe(self):
        print("This is BMW M2 ...")
class Client_suv :
    def order(self,brand):
        brands = {
            "benz" : Benz , 
            "bmw"  : BMW

        }
        product = brands[brand]().call_suv()
        product.create_suv()

class Client_coupe :
    def order(self,brand):
        brands = {
            "benz" : Benz ,
            "bmw"  : BMW
        }
        product = brands[brand]().call_coupe()
        product.create_coupe()
car1 = Client_suv()
car1.order("benz")
car2 = Client_suv()
car2.order("bmw")
car3 = Client_coupe()
car3.order("benz")
car4 = Client_coupe()
car4.order("bmw")



    

