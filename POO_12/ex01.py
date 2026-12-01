class Funcionario(object):
    def __init__(self, nome, salario):
        self.__nome=nome
        self._salario=salario

    def get_nome(self):
        return self.__nome

    def get_salario(self):
        return self._salario

    def __str__(self):
        return f"Nome: {self.__nome} - Salário: {self.get_salario()}"

class Gerente(Funcionario):
    def __init__(self, nome, salario, gratificacao):
        super().__init__(nome, salario)
        self.__gratificacao=gratificacao

    def get_salario(self):
        return super().get_salario()+self.__gratificacao


x=Funcionario("Jose Maria", 5000)
y=Gerente("Maria Jose", 5000, 3000)
print(x)
print(y)