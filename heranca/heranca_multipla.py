class Mamifero:
    def amamentar(self):
        print("Mamífero amamentando.")

class Aquatico:
    def nadar(self):
        print("Animal nadando.")

class Lontra(Mamifero, Aquatico):
    pass

lontra = Lontra()
lontra.amamentar() 
lontra.nadar()  