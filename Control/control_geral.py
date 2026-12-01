from Control.control_paciente import ControlPaciente
from Control.control_profissional import ControlProfissional
from Control.control_procedimento import ControlProcedimento
from Control.control_clinica import ControlClinica
from Control.control_atendimento import ControlAtendimento
from Control.abstractcontrol import Control
from View.view_geral import ViewGeral

class ControlGeral(Control):
    __instance = None

    def __init__(self):
        self.control_atendimento = ControlAtendimento(self)
        self.control_procedimento = ControlProcedimento(self)
        self.control_clinica = ControlClinica(self)
        self.control_paciente = ControlPaciente(self)
        self.control_profissional = ControlProfissional(self)
        self.tela = ViewGeral(self)

    def __new__(cls):
        if ControlGeral.__instance is None:
            ControlGeral.__instance = object.__new__(cls)
        return ControlGeral.__instance

    def sair(self):
        exit()

    def iniciar(self):
        switch = {0 : self.sair, 1 : self.control_atendimento.iniciar, 2 : self.control_paciente.iniciar, 3 : self.control_profissional.iniciar, 4 : self.control_procedimento.iniciar, 5 : self.control_clinica.iniciar}
        while True:
            opcao = self.tela.tela_opcoes()
            switch[opcao]()
