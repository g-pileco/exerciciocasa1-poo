class Veiculo:
    def __init__ (self, modelo, ano, preco):
        self.modelo = modelo
        self.ano = ano
        self.preco = preco
    def calcular_imposto(self):
        return 0.1 * self._preco 
    
class Carro(Veiculo):
    def __init__(self, modelo, ano, preco, marca):
        self.marca = marca
        super().__init__(modelo, ano, preco)
    def calcular_imposto(self):
        return 0.1 * self.preco
    def desconto(self):
        return self.preco * 0.05
    
class Moto(Veiculo):
    def __init__(self, modelo, ano, preco, cilindrada):
        self.cilindrada = cilindrada
        super().__init__(modelo, ano, preco)
    def calcular_imposto(self):
        return 0.1 * self.preco
    def calcular_imposto(self):
        return 0.05 * self.preco
    
carro = Carro("Sedan", 2020, 50000, "Toyota")
moto = Moto("Esportiva", 2021, 30000, 600)

print(f"Imposto do carro: R${carro.calcular_imposto():.2f}")
print(f"Desconto do carro: R${carro.desconto():.2f}")
print(f"Imposto da moto: R${moto.calcular_imposto():.2f}")

