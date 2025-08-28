class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self._storage = storage  
        self.__battery_health = 100  

    def get_battery_health(self):
        return f"Battery health: {self.__battery_health}%"

    def call(self, number):
        return f" Calling {number} from {self.model}"

    def take_photo(self):
        return f" Photo taken with {self.brand} {self.model}"


class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)  
        self.gpu = gpu

    def play_game(self, game):
        return f" Playing {game} on {self.model} with {self.gpu} GPU"


if __name__ == "__main__":
   
    phone1 = Smartphone("Apple", "iPhone 14", "256GB")
    phone2 = GamingPhone("Asus", "ROG Phone 7", "512GB", "Adreno 740")

    
    print(phone1.call("123-456-789"))
    print(phone1.take_photo())
    print(phone1.get_battery_health())

    print(phone2.play_game("Genshin Impact"))
    print(phone2.get_battery_health())  
