from Model.atendimento import Atendimento
from Model.pagamento import Dinheiro, Pix, CartaoCredito
from View.view_atendimento import ViewAtendimento
from Control.abstractcontrol import Control
from DAO.atendimentoDAO import AtendimentoDAO



class ControlAtendimento(Control):
    def __init__(self, control_geral):
        self.__atendimentoDAO = AtendimentoDAO()
        self.__tela = ViewAtendimento(self)
        self.control_geral = control_geral

    @property
    def atendimentos(self):
        return list(self.__atendimentoDAO.get_all())

    def cadastrar_atendimento(self):
        dados = self.__tela.cadastrar_atendimento()
        if(dados == None):
            return None
        if(self.__atendimentoDAO.get(dados["index"]) != None):
            self.__tela.show_message("Atendimentos", "Ja existe um atendimento com esse codigo.")
            return None
        if(not (dados["horario1"] < 24 and dados["horario1"] >= 0 and dados["horario2"] < 24 and dados["horario2"] >= 0 and dados["horario1"] < dados["horario2"])):
            self.__tela.show_message("Atendimentos", "Tentou-se inserir uma faixa de horario inexistente.")
            return None
        clinica = self.control_geral.control_clinica.pegar_clinica(dados["clinica_nome"], dados["clinica_localizacao"])
        if(clinica == None):
            self.__tela.show_message("Atendimentos", "Clinica não encontrada.")
            return None
        if(dados["horario1"] < clinica.horario[0] or dados["horario2"] > clinica.horario[1]):
            self.__tela.show_message("Atendimentos", "Não é possivel realizar o atendimento, pois não está no horario de atendimento da clinica.")
            return None
        paciente = self.control_geral.control_paciente.pegar_paciente(dados["cpf_paciente"])
        if(paciente == None):
            self.__tela.show_message("Atendimentos", "Paciente não encontrado.")
            return None
        if(paciente.idade < 18):
            self.__tela.show_message("Atendimentos", "Não é possivel um paciente menor de 18 anos fazer um atendimento.")
            return None
        profissional = self.control_geral.control_profissional.pegar_profissional(dados["cpf_profissional"])
        if(profissional == None):
            self.__tela.show_message("Atendimentos", "Profissional não encontrado.")
            return None
        atendimento = Atendimento(clinica, paciente, profissional, dados["data"], [dados["horario1"], dados["horario2"]], dados["tipo"], dados["valor"], dados["index"])
        self.__atendimentoDAO.add(atendimento)
        self.__tela.show_message("Atendimentos", "Atendimento cadastrado.")
    def mostrar_atendimentos(self):
        if(len(self.atendimentos) > 0):
            self.__tela.listar_atendimentos(self.atendimentos)
        else:
            self.__tela.show_message("Atendimentos", "Nenhum atendimento cadastrado.")
    def escolher_atendimento(self):
        atendimentos = self.atendimentos
        if(len(atendimentos) > 0):
            opcao = self.__tela.escolher_atendimento(atendimentos)
            if(opcao != None):
                return atendimentos[opcao].index
        else:
            self.__tela.show_message("Atendimentos", "Nenhum atendimento cadastrado.")
        return None
    def iniciar(self):
        switch = {0 : self.sair, 1 : self.mostrar_atendimentos, 2 : self.cadastrar_atendimento, 3 : self.excluir_atendimento, 4:self.alterar_atendimento, 5 : self.mostrar_atendimentos, 6 : self.mostrar_procedimentos, 7 : self.atendimento_mais_carobarato, 8 : self.realizar_pagamento, 9 : self.mostrar_pagamento}
        while True:
            opcao = self.__tela.tela_opcoes()
            try:
                switch[opcao]()
            except ValueError:
                self.__tela.show_message("Erro", "Valor invalido, verifique os dados digitados.")
    def sair(self):
        self.control_geral.iniciar()
    def alterar_atendimento(self):
        if(len(self.atendimentos) > 0):
            switch = {0 : self.iniciar, 1 : self.adicionar_procedimento, 2 : self.alterar_profatendimento}
            while True:
                opcao = self.__tela.tela_opcoes_alterar()
                try:
                    switch[opcao]()
                except ValueError:
                    self.__tela.show_message("Erro", "Valor invalido, verifique os dados digitados.")
        else:
            self.__tela.show_message("Atendimentos", "Nenhum atendimento cadastrado.")

    def alterar_profatendimento(self):
        index = self.escolher_atendimento()
        if(index == None):
            return None
        prof = self.control_geral.control_profissional.buscar_profissional()
        if(prof == None):
            return None
        atendimento = self.__atendimentoDAO.get(index)
        atendimento.profissional = prof
        self.__atendimentoDAO.update(index, atendimento)
        self.__tela.show_message("Atendimentos", "Profissional do atendimento alterado.")

    def adicionar_procedimento(self):
        index = self.escolher_atendimento()
        if(index == None):
            return None
        atendimento = self.__atendimentoDAO.get(index)
        if(atendimento.pagamento != None):
            self.__tela.show_message("Atendimentos", "Atendimento ja pago, não é possivel adicionar procedimentos.")
            return None
        proced = self.control_geral.control_procedimento.escolher_procedimento()
        if(proced == None):
            return None
        procedimento = self.control_geral.control_procedimento.procedimentos[proced]
        atendimento.procedimentos.append(procedimento)
        atendimento.valor = atendimento.valor + procedimento.custo
        self.__atendimentoDAO.update(index, atendimento)
        self.__tela.show_message("Atendimentos", f"Procedimento adicionado. Novo valor do atendimento: {atendimento.valor}")
    def mostrar_procedimentos(self):
        index = self.escolher_atendimento()
        if(index != None):
            self.__tela.mostrar_procedimentos(self.__atendimentoDAO.get(index))
    #def mostrar_clinica_mais_atend(self):
    #    for atendimento in self.__atendimentos:
    #        clinicas = []
    #        if(atendimento.clinica not in clinicas):
    #            clinicas.append()
    # Depois implementar
    def atendimento_mais_carobarato(self):
        atendimentos = self.atendimentos
        if(len(atendimentos) > 0):
            atendimento_caro = atendimentos[0]
            atendimento_barato = atendimentos[0]
            for atendimento in atendimentos:
                if(atendimento.valor > atendimento_caro.valor):
                    atendimento_caro = atendimento
                if(atendimento.valor < atendimento_barato.valor):
                    atendimento_barato = atendimento
            self.__tela.mostrar_atendimento(atendimento_caro, "Atendimento mais caro")
            self.__tela.mostrar_atendimento(atendimento_barato, "Atendimento mais barato")
        else:
            self.__tela.show_message("Atendimentos", "Nenhum atendimento cadastrado.")
    def excluir_atendimento(self):
        index = self.escolher_atendimento()
        if(index != None):
            self.__atendimentoDAO.remove(index)
            self.__tela.show_message("Atendimentos", "Atendimento excluido.")

    def data_ate_atendimento(self, data_pagamento : tuple, data_atendimento : tuple):
        return (data_pagamento[2], data_pagamento[1], data_pagamento[0]) <= (data_atendimento[2], data_atendimento[1], data_atendimento[0])

    def realizar_pagamento(self):
        index = self.escolher_atendimento()
        if(index == None):
            return None
        atendimento = self.__atendimentoDAO.get(index)
        if(atendimento.pagamento != None):
            self.__tela.show_message("Pagamento", "Esse atendimento ja foi pago.")
            return None
        dados = self.__tela.realizar_pagamento(atendimento)
        if(dados == None):
            return None
        if(not self.data_ate_atendimento(dados["data"], atendimento.data)):
            self.__tela.show_message("Pagamento", "Não é possivel realizar o pagamento, os pagamentos devem ser realizados até a data do atendimento.")
            return None
        if(dados["modalidade"] == 1):
            pagamento = Dinheiro(atendimento.valor, dados["data"])
        elif(dados["modalidade"] == 2):
            pagamento = Pix(atendimento.valor, dados["data"], dados["cpf"])
        else:
            pagamento = CartaoCredito(atendimento.valor, dados["data"], dados["numero_cartao"], dados["bandeira"])
        atendimento.pagamento = pagamento
        self.__atendimentoDAO.update(index, atendimento)
        self.__tela.show_message("Pagamento", "Pagamento realizado com sucesso.")

    def mostrar_pagamento(self):
        index = self.escolher_atendimento()
        if(index == None):
            return None
        atendimento = self.__atendimentoDAO.get(index)
        if(atendimento.pagamento == None):
            self.__tela.show_message("Pagamento", "Esse atendimento ainda não foi pago.")
        else:
            self.__tela.mostrar_pagamento(atendimento.pagamento)
