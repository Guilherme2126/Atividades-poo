from abc import ABC, abstractmethod

# Classe Abstrata / Interface
class Veiculo(ABC):
    def __init__(self, modelo: str):
        self.modelo = modelo

    @abstractmethod
    def acelerar(self):
        pass


class Carro(Veiculo):
    def acelerar(self):
        print(f"O carro {self.modelo} acelera a 250 km/h  (Troca rápida de marchas)")

class Moto(Veiculo):
    def acelerar(self):
        print(f"A moto {self.modelo} acelera a 220 km/h (Alta rotação e agilidade)")

class Caminhao(Veiculo):
    def acelerar(self):
        print(f"O caminhão {self.modelo} acelera a 75km/h (Torque pesado em marcha baixa)")


class CarroEletrico(Veiculo):
    def acelerar(self):
        print(f"O carro elétrico {self.modelo} acelera a  352 km/h (Torque instantâneo e silencioso)")


pista_de_corrida = [
    Carro("Nissan Skyline GTR"),
    Moto("Harley Davidson Sportster S"),
    Caminhao("Mercedes-Benz L-312"),
    CarroEletrico("Rimac Nevera")
]

print("--- Largada da simulação de corrida ---")
for veiculo in pista_de_corrida:
    veiculo.acelerar()