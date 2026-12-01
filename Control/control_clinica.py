from Control.abstractcontrol import Control
from View.view_clinica import ViewClinica
from Model.clinica import Clinica
from DAO.clinicaDAO import ClinicaDAO


class ControlClinica(Control):
    def __init__(self, control_geral):
        self.__clinicaDAO = ClinicaDAO()
        self.__tela = ViewClinica(self)
        self.control_geral = control_geral

    @property
    def clinicas(self):
        return list(self.__clinicaDAO.get_all())

    def cadastrar_clinica(self):
        dados = self.__tela.criar_clinica()
        if(dados == None):
            return None
        if(self.__clinicaDAO.get(dados["nome"]) != None):
            self.__tela.show_message("Clinicas", "Ja existe uma clinica com esse nome")
            return None
        self.__clinicaDAO.add(Clinica(dados["nome"],dados["localizacao"], dados["descricao"], [dados["horario1"],dados["horario2"]]))
        self.__tela.show_message("Clinicas", "Clinica cadastrada.")

    def listar_clinicas(self):
        if(len(self.clinicas) > 0):
            self.__tela.listar_clinicas(self.clinicas)
        else:
            self.__tela.show_message("Clinicas", "Nenhuma clinica cadastrada.")
    def excluir_clinica(self):
        if(len(self.clinicas) > 0):
            index = self.escolher_clinica()
            if(index != None):
                self.__clinicaDAO.remove(self.clinicas[index].nome)
                self.__tela.show_message("Clinicas", "Clinica excluida.")
        else:
            self.__tela.show_message("Clinicas", "Nenhuma clinica cadastrada.")

    def escolher_clinica(self):
        if(len(self.clinicas) > 0):
            clinica = self.__tela.escolher_clinica(self.clinicas)
            return clinica
        self.__tela.show_message("Clinicas", "Nenhuma clinica cadastrada.")
        return None
    def alterar_clinica(self):
        index = self.escolher_clinica()
        if(index == None):
            return None
        clinica = self.clinicas[index]
        dados = self.__tela.criar_clinica()
        if(dados == None):
            return None
        nova_clinica = Clinica(dados["nome"],dados["localizacao"],dados["descricao"], [dados["horario1"], dados["horario2"]])
        self.__clinicaDAO.remove(clinica.nome)
        self.__clinicaDAO.add(nova_clinica)
        self.__tela.show_message("Clinicas", "Clinica alterada.")

    def pegar_clinica(self, nome : str, localizacao : str):
        clinica = self.__clinicaDAO.get(nome)
        if(clinica != None and clinica.localizacao == localizacao):
            return clinica
        return None

    def buscar_clinica(self):
        if(len(self.clinicas) > 0):
            dados = self.__tela.buscar_clinica()
            if(dados == None):
                return None
            clinica = self.pegar_clinica(dados["nome"], dados["localizacao"])
            if(clinica != None):
                self.__tela.mostrar_clinica(clinica)
                return clinica
            self.__tela.show_message("Clinicas", "Clinica não encontrada.")
        else:
            self.__tela.show_message("Clinicas", "Nenhuma clinica cadastrada.")
        return None

    def iniciar(self):
        switch = {1 : self.cadastrar_clinica, 2 : self.excluir_clinica, 3 : self.listar_clinicas, 4 : self.buscar_clinica, 5 : self.alterar_clinica, 0 : self.sair}
        while True:
            opcao = self.__tela.tela_opcoes()
            try:
                switch[opcao]()
            except ValueError:
                self.__tela.show_message("Erro", "Valor invalido, verifique os dados digitados.")
    def sair(self):
        self.control_geral.iniciar()
