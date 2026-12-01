import FreeSimpleGUI as sg
from Model.pagamento import Dinheiro, Pix, CartaoCredito

class ViewAtendimento:
    def __init__(self, control_atendimento):
        self.control_atendimento = control_atendimento
        self.__window = None
        self.init_components()

    def init_components(self):
        sg.ChangeLookAndFeel('Reddit')
        layout = [[sg.Text('Menu Atendimentos', font=("Helvetica", 15))],
                  [sg.Button('Mostrar Atendimentos', key=1, size=(40, 1))],
                  [sg.Button('Cadastrar Atendimento', key=2, size=(40, 1))],
                  [sg.Button('Excluir Atendimento', key=3, size=(40, 1))],
                  [sg.Button('Alterar Atendimento', key=4, size=(40, 1))],
                  [sg.Button('Listar atendimentos', key=5, size=(40, 1))],
                  [sg.Button('Mostrar procedimentos realizados', key=6, size=(40, 1))],
                  [sg.Button('Mostrar atendimento mais caro e o mais barato', key=7, size=(40, 1))],
                  [sg.Button('Realizar pagamento', key=8, size=(40, 1))],
                  [sg.Button('Mostrar pagamento', key=9, size=(40, 1))],
                  [sg.Button('Voltar ao Menu Principal', key=0, size=(40, 1))]]
        self.__window = sg.Window('Atendimentos', element_justification='center').Layout(layout)

    def open(self):
        button, values = self.__window.Read()
        return button, values

    def close(self):
        self.__window.Close()

    def show_message(self, titulo: str, mensagem: str):
        sg.Popup(titulo, mensagem)

    def tela_opcoes(self):
        self.init_components()
        button, values = self.open()
        self.close()
        if(button == sg.WIN_CLOSED):
            button = 0
        return button

    def tela_opcoes_alterar(self):
        layout = [[sg.Text('Alterar Atendimento', font=("Helvetica", 15))],
                  [sg.Button('Atribuir procedimento', key=1, size=(30, 1))],
                  [sg.Button('Mudar profissional', key=2, size=(30, 1))],
                  [sg.Button('Voltar ao menu de atendimentos', key=0, size=(30, 1))]]
        self.__window = sg.Window('Alterar Atendimento', element_justification='center').Layout(layout)
        button, values = self.open()
        self.close()
        if(button == sg.WIN_CLOSED):
            button = 0
        return button

    def linhas_atendimentos(self, atendimentos):
        return [[atendimento.index, atendimento.clinica.nome, atendimento.paciente.nome, atendimento.profissional.nome,
                 f"{atendimento.data[0]}/{atendimento.data[1]}/{atendimento.data[2]}", f"{atendimento.horario[0]}h - {atendimento.horario[1]}h",
                 atendimento.tipo, atendimento.valor, "Sim" if atendimento.pagamento != None else "Não"] for atendimento in atendimentos]

    def listar_atendimentos(self, atendimentos):
        layout = [[sg.Table(values=self.linhas_atendimentos(atendimentos), headings=['Codigo', 'Clinica', 'Paciente', 'Profissional', 'Data', 'Horário', 'Tipo', 'Valor', 'Pago'],
                            auto_size_columns=True, justification='left', num_rows=min(15, len(atendimentos)))],
                  [sg.Button('OK')]]
        self.__window = sg.Window('Atendimentos').Layout(layout)
        self.open()
        self.close()

    def escolher_atendimento(self, atendimentos):
        layout = [[sg.Text('Selecione o atendimento e clique em Escolher')],
                  [sg.Table(values=self.linhas_atendimentos(atendimentos), headings=['Codigo', 'Clinica', 'Paciente', 'Profissional', 'Data', 'Horário', 'Tipo', 'Valor', 'Pago'],
                            auto_size_columns=True, justification='left', num_rows=min(15, len(atendimentos)),
                            select_mode=sg.TABLE_SELECT_MODE_BROWSE, key='tb_atendimentos')],
                  [sg.Button('Escolher'), sg.Cancel('Cancelar')]]
        self.__window = sg.Window('Escolha o atendimento').Layout(layout)
        button, values = self.open()
        self.close()
        if(button != 'Escolher' or len(values['tb_atendimentos']) == 0):
            return None
        return values['tb_atendimentos'][0]

    def cadastrar_atendimento(self):
        layout = [[sg.Text('Cadastrar atendimento', font=("Helvetica", 15))],
                  [sg.Text('Codigo do atendimento:', size=(25, 1)), sg.InputText('', key='index')],
                  [sg.Text('Horario inicial:', size=(25, 1)), sg.InputText('', key='horario1')],
                  [sg.Text('Horario final:', size=(25, 1)), sg.InputText('', key='horario2')],
                  [sg.Text('Nome da clinica:', size=(25, 1)), sg.InputText('', key='clinica_nome')],
                  [sg.Text('Localização da clinica:', size=(25, 1)), sg.InputText('', key='clinica_localizacao')],
                  [sg.Text('Data (dia, mes, ano):', size=(25, 1)), sg.InputText('', key='dia', size=(5, 1)),
                   sg.InputText('', key='mes', size=(5, 1)), sg.InputText('', key='ano', size=(8, 1))],
                  [sg.Text('CPF do paciente:', size=(25, 1)), sg.InputText('', key='cpf_paciente')],
                  [sg.Text('CPF do profissional:', size=(25, 1)), sg.InputText('', key='cpf_profissional')],
                  [sg.Text('Tipo do atendimento:', size=(25, 1)), sg.InputText('', key='tipo')],
                  [sg.Text('Valor do atendimento:', size=(25, 1)), sg.InputText('', key='valor')],
                  [sg.Button('Confirmar'), sg.Cancel('Cancelar')]]
        self.__window = sg.Window('Cadastrar atendimento').Layout(layout)
        button, values = self.open()
        self.close()
        if(button != 'Confirmar'):
            return None
        return {"index" : int(values['index']), "horario1" : int(values['horario1']), "horario2" : int(values['horario2']),
                "clinica_nome" : values['clinica_nome'], "clinica_localizacao" : values['clinica_localizacao'],
                "data" : (int(values['dia']), int(values['mes']), int(values['ano'])),
                "cpf_paciente" : int(values['cpf_paciente']), "cpf_profissional" : int(values['cpf_profissional']),
                "tipo" : values['tipo'], "valor" : int(values['valor'])}

    def mostrar_procedimentos(self, atendimento):
        procedimentos = atendimento.procedimentos
        if(len(procedimentos) == 0):
            self.show_message('Procedimentos', 'Esse atendimento não tem procedimentos.')
            return None
        linhas = [[procedimento.descricao, procedimento.custo, procedimento.profissional.nome] for procedimento in procedimentos]
        layout = [[sg.Table(values=linhas, headings=['Descrição', 'Custo', 'Profissional'],
                            auto_size_columns=True, justification='left', num_rows=min(15, len(linhas)))],
                  [sg.Button('OK')]]
        self.__window = sg.Window(f'Procedimentos do atendimento {atendimento.index}').Layout(layout)
        self.open()
        self.close()

    def mostrar_atendimento(self, atendimento, titulo : str = 'Atendimento'):
        self.show_message(titulo, f"Codigo: {atendimento.index}\nClinica: {atendimento.clinica.nome}\nPaciente: {atendimento.paciente.nome}\nProfissional: {atendimento.profissional.nome}\nData: {atendimento.data[0]}/{atendimento.data[1]}/{atendimento.data[2]}\nHorário: {atendimento.horario[0]}h - {atendimento.horario[1]}h\nTipo: {atendimento.tipo}\nValor: {atendimento.valor}")

    def realizar_pagamento(self, atendimento):
        layout = [[sg.Text('Realizar pagamento', font=("Helvetica", 15))],
                  [sg.Text(f"Valor a pagar: {atendimento.valor}    Data do atendimento: {atendimento.data[0]}/{atendimento.data[1]}/{atendimento.data[2]}")],
                  [sg.Radio('Dinheiro', "RD1", default=True, key='rd_dinheiro'), sg.Radio('PIX', "RD1", key='rd_pix'),
                   sg.Radio('Cartão de crédito', "RD1", key='rd_cartao')],
                  [sg.Text('Data (dia, mes, ano):', size=(25, 1)), sg.InputText('', key='dia', size=(5, 1)),
                   sg.InputText('', key='mes', size=(5, 1)), sg.InputText('', key='ano', size=(8, 1))],
                  [sg.Text('CPF do pagador (PIX):', size=(25, 1)), sg.InputText('', key='cpf')],
                  [sg.Text('Numero do cartão:', size=(25, 1)), sg.InputText('', key='numero_cartao')],
                  [sg.Text('Bandeira do cartão:', size=(25, 1)), sg.InputText('', key='bandeira')],
                  [sg.Button('Confirmar'), sg.Cancel('Cancelar')]]
        self.__window = sg.Window('Realizar pagamento').Layout(layout)
        button, values = self.open()
        self.close()
        if(button != 'Confirmar'):
            return None
        dados = {"modalidade" : 1, "data" : (0,0,0), "cpf" : 0, "numero_cartao" : 0, "bandeira" : ""}
        if(values['rd_pix']):
            dados["modalidade"] = 2
        elif(values['rd_cartao']):
            dados["modalidade"] = 3
        dados["data"] = (int(values['dia']), int(values['mes']), int(values['ano']))
        if(dados["modalidade"] == 2):
            dados["cpf"] = int(values['cpf'])
        elif(dados["modalidade"] == 3):
            dados["numero_cartao"] = int(values['numero_cartao'])
            dados["bandeira"] = values['bandeira']
        return dados

    def mostrar_pagamento(self, pagamento):
        data = f"{pagamento.data[0]}/{pagamento.data[1]}/{pagamento.data[2]}"
        if(isinstance(pagamento, Dinheiro)):
            self.show_message('Pagamento em Dinheiro', f"Valor: {pagamento.valor}\nData: {data}")
        elif(isinstance(pagamento, Pix)):
            self.show_message('Pagamento via PIX', f"Valor: {pagamento.valor}\nData: {data}\nCPF do pagador: {pagamento.cpf}")
        elif(isinstance(pagamento, CartaoCredito)):
            self.show_message('Pagamento no Cartão de crédito', f"Valor: {pagamento.valor}\nData: {data}\nNumero do cartão: {pagamento.numero_cartao}\nBandeira: {pagamento.bandeira}")
