from Model.paciente import Paciente
from View.view_paciente import ViewPaciente
from Control.abstractcontrol import Control
from DAO.pacienteDAO import PacienteDAO

class ControlPaciente(Control):
    def __init__(self, control_geral):
        self.__pacienteDAO = PacienteDAO()
        self.__tela = ViewPaciente(self)
        self.control_geral = control_geral

    @property
    def pacientes(self):
        return list(self.__pacienteDAO.get_all())

    def cadastrar_paciente(self):
        dados = self.__tela.cadastrar_paciente()
        if(dados == None):
            return None
        if(self.__pacienteDAO.get(dados[2]) != None):
            self.__tela.show_message("Pacientes", "Ja existe um paciente com esse CPF.")
            return None
        paciente = Paciente(dados[0],dados[1],dados[2],dados[3])
        self.__pacienteDAO.add(paciente)
        self.__tela.show_message("Pacientes", "Paciente cadastrado.")
    def listar_pacientes(self):
        if(len(self.pacientes) > 0):
            self.__tela.listar_pacientes(self.pacientes)
        else:
            self.__tela.show_message("Pacientes", "Nenhum paciente cadastrado.")
    def excluir_paciente(self):
        if(len(self.pacientes) > 0):
            paciente = self.escolher_paciente()
            if(paciente != None):
                self.__pacienteDAO.remove(paciente.cpf)
    def iniciar(self):
        switch = {1 : self.cadastrar_paciente, 2 : self.listar_pacientes, 3 : self.buscar_paciente, 4 : self.alterar_paciente, 0 : self.sair}
        while True:
            opcao = self.__tela.tela_opcoes()
            try:
                switch[opcao]()
            except ValueError:
                self.__tela.show_message("Erro", "Valor invalido, verifique os dados digitados.")
    def sair(self):
        self.control_geral.iniciar()

    def escolher_paciente(self):
        pacientes = self.pacientes
        if(len(pacientes) > 0):
            index = self.__tela.escolher_paciente(pacientes)
            if(index != None):
                return pacientes[index]
        else:
            self.__tela.show_message("Pacientes", "Nenhum paciente cadastrado.")
        return None

    def pegar_paciente(self, cpf : int):
        return self.__pacienteDAO.get(cpf)

    def buscar_paciente(self):
        if(len(self.pacientes) > 0):
            cpf = self.__tela.buscar_paciente()
            if(cpf == None):
                return None
            paciente = self.__pacienteDAO.get(cpf)
            if(paciente != None):
                self.__tela.mostrar_paciente(paciente)
                return paciente
            self.__tela.show_message("Pacientes", "Paciente não encontrado.")
        else:
            self.__tela.show_message("Pacientes", "Nenhum paciente cadastrado.")
        return None
    def alterar_paciente(self):
        paciente = self.escolher_paciente()
        if(paciente != None):
            dados = self.__tela.cadastrar_paciente()
            if(dados == None):
                return None
            self.__pacienteDAO.remove(paciente.cpf)
            self.__pacienteDAO.add(Paciente(dados[0],dados[1],dados[2],dados[3]))
            self.__tela.show_message("Pacientes", "Paciente alterado.")
