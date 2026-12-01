from Control.abstractcontrol import Control
from View.view_procedimento import ViewProcedimento
from Model.procedimento import Procedimento
from DAO.procedimentoDAO import ProcedimentoDAO


class ControlProcedimento(Control):
    def __init__(self, control_geral):
        self.__procedimentoDAO = ProcedimentoDAO()
        self.__tela = ViewProcedimento(self)
        self.control_geral = control_geral

    @property
    def procedimentos(self):
        return list(self.__procedimentoDAO.get_all())

    def criar_procedimento(self):
        dados = self.__tela.criar_procedimento()
        if(dados == None):
            return None
        if(self.__procedimentoDAO.get(dados[0]) != None):
            self.__tela.show_message("Procedimentos", "Ja existe um procedimento com essa descrição")
            return None
        profissional = self.control_geral.control_profissional.buscar_profissional()
        if(profissional == None):
            return None
        try:
            self.__procedimentoDAO.add(Procedimento(dados[0], dados[1], profissional))
            self.__tela.show_message("Procedimentos", "Procedimento cadastrado.")
        except:
            self.__tela.show_message("Procedimentos", "O procedimento não foi criado, verifique os valores enviados")
        return dados

    def mostrar_procedimentos(self):
        if(len(self.procedimentos) > 0):
            self.__tela.listar_procedimentos(self.procedimentos)
        else:
            self.__tela.show_message("Procedimentos", "Nenhum procedimento cadastrado.")
    def escolher_procedimento(self):
        if(len(self.procedimentos) > 0):
            opcao = self.__tela.escolher_procedimento(self.procedimentos)
            return opcao
        self.__tela.show_message("Procedimentos", "Nenhum procedimento cadastrado.")
        return None

    def alterar_procedimento(self):
        if(len(self.procedimentos) > 0):
            index = self.escolher_procedimento()
            if(index == None):
                return None
            procedimento = self.procedimentos[index]
            dados = self.__tela.alterar_procedimento()
            if(dados == None):
                return None
            profissional = self.control_geral.control_profissional.buscar_profissional()
            if(profissional == None):
                return None
            self.__procedimentoDAO.remove(procedimento.descricao)
            self.__procedimentoDAO.add(Procedimento(dados[0], dados[1], profissional))
            self.__tela.show_message("Procedimentos", "Procedimento alterado.")
        else:
            self.__tela.show_message("Procedimentos", "Nenhum procedimento cadastrado.")

    def excluir_procedimento(self):
        if(len(self.procedimentos) > 0):
            index = self.escolher_procedimento()
            if(index != None):
                self.__procedimentoDAO.remove(self.procedimentos[index].descricao)
                self.__tela.show_message("Procedimentos", "Procedimento excluido.")
        else:
            self.__tela.show_message("Procedimentos", "Nenhum procedimento cadastrado.")

    def iniciar(self):
        switch = {0 : self.sair, 1 : self.criar_procedimento, 2 : self.alterar_procedimento, 3 : self.excluir_procedimento, 4: self.mostrar_procedimentos, 5 : self.proced_mais_carobarato}
        while True:
            opcao = self.__tela.tela_opcoes()
            try:
                switch[opcao]()
            except ValueError:
                self.__tela.show_message("Erro", "Valor invalido, verifique os dados digitados.")
    def proced_mais_carobarato(self):
        procedimentos = self.procedimentos
        if(len(procedimentos) > 0):
            proced_caro = procedimentos[0]
            proced_barato = procedimentos[0]
            for proced in procedimentos:
                if(proced.custo > proced_caro.custo):
                    proced_caro = proced
                if(proced.custo < proced_barato.custo):
                    proced_barato = proced
            self.__tela.mostrar_procedimento(proced_caro, "Procedimento mais caro")
            self.__tela.mostrar_procedimento(proced_barato, "Procedimento mais barato")
        else:
            self.__tela.show_message("Procedimentos", "Nenhum procedimento cadastrado.")
    def sair(self):
        self.control_geral.iniciar()
