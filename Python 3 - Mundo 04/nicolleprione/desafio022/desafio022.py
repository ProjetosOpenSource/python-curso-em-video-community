class ControleRemoto:
    volume_maximo = 10
    volume_minimo = 0
    canal_maximo = 8
    canal_minimo = 1

    def __init__(self):
        self.volume_atual = 5
        self.canal_atual = 1
        self.ligada = False

    def liga_desliga(self):
        if self.ligada == False:
            self.ligada = True
        else:
            self.ligada = False

    def canal_mais(self):
        if self.ligada == True:
            if self.canal_atual < ControleRemoto.canal_maximo:
                self.canal_atual += 1
                print(self.canal_atual)

    def canal_menos(self):
        if self.ligada == True:
            if self.canal_atual == ControleRemoto.canal_maximo or self.canal_atual > ControleRemoto.canal_minimo:
                self.canal_atual -= 1
                print(self.canal_atual)

    def volume_mais(self):
        if self.ligada == True:
            if self.volume_atual < ControleRemoto.volume_maximo:
                self.volume_atual += 1
                print(self.volume_atual)

    def volume_menos(self):
        if self.ligada == True:
            if self.volume_atual == ControleRemoto.volume_maximo or self.volume_atual > ControleRemoto.volume_minimo:
                self.volume_atual -= 1
                print(self.volume_atual)

    def status(self):
        while True:
            print('< CH >     + VOL -')
            comando = input('-> ')
            match comando:
                case '<':
                    self.canal_menos()
                case '>':
                    self.canal_mais()
                case '+':
                    self.volume_mais()
                case '-':
                    self.volume_menos()
                case '0':
                    break

televisao = tv.ControleRemoto()
televisao.liga_desliga()
televisao.status()