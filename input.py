from distutils.command.check import check


class GetData():
    def __init__(self):
        print("Crie seu próprio quadrinho. Siga o exemplo abaixo\n"
              "Panel 1: [Character Name]: Dialogue goes here.")
        self.user_data = input("Conte sua história:\n")

    def check_data(self):
        data = self.user_data.split(":")

        if len(data) != 3:
            print(
                "Something is Missing, please check your input.\n"
                "Your input has to be, Panel Number, Character Name, and his Dialogue. Splited by colum ':'")



        print(self.user_data.split(":"))


teste = GetData()
teste.check_data()