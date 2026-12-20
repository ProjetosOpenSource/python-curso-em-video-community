from rich import print

class Caneta:
    def __init__(self, msg, cor):
        self.msg = msg
        self.cor = cor
        self.tampa = False

    def destampar(self):
        self.tampa = True

    def mensagem(self):
        if self.tampa == True:
            match self.cor:
                case 'vermelho':
                    return f'[red]{self.msg}[/]'
                case 'azul':
                    return f'[blue]{self.msg}[/]'
                case 'verde':
                    return f'[green]{self.msg}[/]'
        else:
            return 'Destampe a caneta primeiro'

caneta01 = Caneta('Meu nome é Nicolle', 'verde')
caneta01.destampar()
print(caneta01.mensagem())

caneta02 = Caneta('Meu nome é Nicolle', 'vermelho')
caneta02.destampar()
print(caneta02.mensagem())

caneta03 = Caneta('Meu nome é Nicolle', 'azul')
caneta03.destampar()
print(caneta03.mensagem())