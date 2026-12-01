import FreeSimpleGUI as sg


class ViewProcedimento:
    def __init__(self, controlador_procedimento):
        self.controlador_procedimento = controlador_procedimento
        self.__window = None
        self.init_components()

    def init_components(self):
        sg.ChangeLookAndFeel('Reddit')
        layout = [[sg.Text('Menu Procedimento', font=("Helvetica", 15))],
                  [sg.Button('Cadastrar procedimento', key=1, size=(40, 1))],
                  [sg.Button('Alterar procedimento', key=2, size=(40, 1))],
                  [sg.Button('Excluir procedimento', key=3, size=(40, 1))],
                  [sg.Button('Listar procedimentos', key=4, size=(40, 1))],
                  [sg.Button('Mostrar procedimento mais caro e mais barato', key=5, size=(40, 1))],
                  [sg.Button('Voltar ao Menu Principal', key=0, size=(40, 1))]]
        self.__window = sg.Window('Procedimentos', element_justification='center').Layout(layout)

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

    def pega_dados_procedimento(self, titulo : str, texto_custo : str):
        layout = [[sg.Text(titulo, font=("Helvetica", 15))],
                  [sg.Text('Descrição:', size=(20, 1)), sg.InputText('', key='descricao')],
                  [sg.Text(texto_custo, size=(20, 1)), sg.InputText('', key='custo')],
                  [sg.Button('Confirmar'), sg.Cancel('Cancelar')]]
        self.__window = sg.Window(titulo).Layout(layout)
        button, values = self.open()
        self.close()
        if(button != 'Confirmar'):
            return None
        return [values['descricao'], int(values['custo'])]

    def criar_procedimento(self):
        return self.pega_dados_procedimento('Criando procedimento', 'Custo:')

    def alterar_procedimento(self):
        return self.pega_dados_procedimento('Alterando procedimento', 'Novo custo:')

    def linhas_procedimentos(self, procedimentos):
        return [[procedimento.descricao, procedimento.custo, procedimento.profissional.nome] for procedimento in procedimentos]

    def listar_procedimentos(self, procedimentos):
        layout = [[sg.Table(values=self.linhas_procedimentos(procedimentos), headings=['Descrição', 'Custo', 'Profissional Responsavel'],
                            auto_size_columns=True, justification='left', num_rows=min(15, len(procedimentos)))],
                  [sg.Button('OK')]]
        self.__window = sg.Window('Procedimentos').Layout(layout)
        self.open()
        self.close()

    def escolher_procedimento(self, procedimentos):
        layout = [[sg.Text('Selecione o procedimento e clique em Escolher')],
                  [sg.Table(values=self.linhas_procedimentos(procedimentos), headings=['Descrição', 'Custo', 'Profissional Responsavel'],
                            auto_size_columns=True, justification='left', num_rows=min(15, len(procedimentos)),
                            select_mode=sg.TABLE_SELECT_MODE_BROWSE, key='tb_procedimentos')],
                  [sg.Button('Escolher'), sg.Cancel('Cancelar')]]
        self.__window = sg.Window('Escolha o procedimento').Layout(layout)
        button, values = self.open()
        self.close()
        if(button != 'Escolher' or len(values['tb_procedimentos']) == 0):
            return None
        return values['tb_procedimentos'][0]

    def mostrar_procedimento(self, procedimento, titulo : str = 'Procedimento'):
        self.show_message(titulo, f"Descrição: {procedimento.descricao}\nCusto: {procedimento.custo}\nProfissional Responsavel: {procedimento.profissional.nome}")
