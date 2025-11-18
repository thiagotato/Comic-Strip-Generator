class GetData():
    def __init__(self):
        print("Crie seu próprio quadrinho. Siga o exemplo abaixo\n"
              "Panel 1: [Character Name]: Dialogue goes here.")
        self.user_data = input("Conte sua história:\n")

    def check_data(self):
        print(self.user_data)


teste = GetData()
teste.check_data()