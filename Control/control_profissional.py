from Control.abstractcontrol import Control
from View.view_profissional import ViewProfissional
from Model.profissional import Profissional
from DAO.profissionalDAO import ProfissionalDAO

class ControlProfissional(Control):
    def __init__(self, control_geral):
        self.__profissionalDAO = ProfissionalDAO()
        self.__tela = ViewProfissional(self)
        self.control_geral = control_geral

    @property
    def profissionais(self):
        return list(self.__profissionalDAO.get_all())

    def cadastrar_profissional(self):
        dados = self.__tela.criar_profissional()
        if(dados == None):
            return None
        if(self.__profissionalDAO.get(dados[2]) != None):
            self.__tela.show_message("Profissionais", "Ja existe um profissional com esse CPF.")
            return None
        self.__profissionalDAO.add(Profissional(dados[0], dados[1], dados[2], dados[3], dados[4]))
        self.__tela.show_message("Profissionais", "Profissional cadastrado.")
        return dados

    def escolher_profissional(self):
        profissionais = self.profissionais
        if(len(profissionais) > 0):
            index = self.__tela.escolher_profissional(profissionais)
            if(index != None):
                return profissionais[index]
        else:
            self.__tela.show_message("Profissionais", "Nenhum profissional cadastrado.")
        return None

    def pegar_profissional(self, cpf : int):
        return self.__profissionalDAO.get(cpf)

    def buscar_profissional(self):
        if(len(self.profissionais) > 0):
            cpf = self.__tela.buscar_profissional()
            if(cpf == None):
                return None
            profissional = self.__profissionalDAO.get(cpf)
            if(profissional != None):
                self.__tela.mostrar_profissional(profissional)
                return profissional
            self.__tela.show_message("Profissionais", "Profissional não encontrado.")
        else:
            self.__tela.show_message("Profissionais", "Nenhum profissional cadastrado.")
        return None

    def excluir_profissional(self):
        if(len(self.profissionais) > 0):
            profissional = self.escolher_profissional()
            if(profissional != None):
                self.__profissionalDAO.remove(profissional.cpf)
                self.__tela.show_message("Profissionais", "Profissional excluido.")
        else:
            self.__tela.show_message("Profissionais", "Nenhum profissional cadastrado.")

    def listar_profissionais(self):
        if(len(self.profissionais) > 0):
            self.__tela.listar_profissionais(self.profissionais)
        else:
            self.__tela.show_message("Profissionais", "Nenhum profissional cadastrado.")

    def iniciar(self):
        switch = {1 : self.cadastrar_profissional, 2 : self.buscar_profissional, 3 : self.excluir_profissional, 4 : self.listar_profissionais, 0 : self.sair}
        while True:
            opcao = self.__tela.tela_opcoes()
            try:
                switch[opcao]()
            except ValueError:
                self.__tela.show_message("Erro", "Valor invalido, verifique os dados digitados.")
    def sair(self):
        self.control_geral.iniciar()
