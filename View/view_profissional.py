import FreeSimpleGUI as sg


class ViewProfissional:
    def __init__(self, control_profissional):
        self.control_profissional = control_profissional
        self.__window = None
        self.init_components()

    def init_components(self):
        sg.ChangeLookAndFeel('Reddit')
        layout = [[sg.Text('Menu Profissional', font=("Helvetica", 15))],
                  [sg.Button('Cadastrar profissional', key=1, size=(30, 1))],
                  [sg.Button('Buscar profissional', key=2, size=(30, 1))],
                  [sg.Button('Excluir profissional', key=3, size=(30, 1))],
                  [sg.Button('Listar Profissionais', key=4, size=(30, 1))],
                  [sg.Button('Voltar ao Menu Principal', key=0, size=(30, 1))]]
        self.__window = sg.Window('Profissionais', element_justification='center').Layout(layout)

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

    def criar_profissional(self):
        layout = [[sg.Text('Cadastrar profissional', font=("Helvetica", 15))],
                  [sg.Text('Nome:', size=(20, 1)), sg.InputText('', key='nome')],
                  [sg.Text('Celular:', size=(20, 1)), sg.InputText('', key='celular')],
                  [sg.Text('CPF:', size=(20, 1)), sg.InputText('', key='cpf')],
                  [sg.Text('Especialidade:', size=(20, 1)), sg.InputText('', key='especialidade')],
                  [sg.Text('Registro profissional:', size=(20, 1)), sg.InputText('', key='rp')],
                  [sg.Button('Confirmar'), sg.Cancel('Cancelar')]]
        self.__window = sg.Window('Cadastrar profissional').Layout(layout)
        button, values = self.open()
        self.close()
        if(button != 'Confirmar'):
            return None
        return [values['nome'], int(values['celular']), int(values['cpf']), values['especialidade'], values['rp']]

    def linhas_profissionais(self, profissionais):
        return [[profissional.nome, profissional.especialidade, profissional.cpf, profissional.celular, profissional.rp] for profissional in profissionais]

    def listar_profissionais(self, profissionais):
        layout = [[sg.Table(values=self.linhas_profissionais(profissionais), headings=['Nome', 'Especialidade', 'CPF', 'Celular', 'Registro Profissional'],
                            auto_size_columns=True, justification='left', num_rows=min(15, len(profissionais)))],
                  [sg.Button('OK')]]
        self.__window = sg.Window('Profissionais').Layout(layout)
        self.open()
        self.close()

    def escolher_profissional(self, profissionais):
        layout = [[sg.Text('Selecione o profissional e clique em Escolher')],
                  [sg.Table(values=self.linhas_profissionais(profissionais), headings=['Nome', 'Especialidade', 'CPF', 'Celular', 'Registro Profissional'],
                            auto_size_columns=True, justification='left', num_rows=min(15, len(profissionais)),
                            select_mode=sg.TABLE_SELECT_MODE_BROWSE, key='tb_profissionais')],
                  [sg.Button('Escolher'), sg.Cancel('Cancelar')]]
        self.__window = sg.Window('Escolha o profissional').Layout(layout)
        button, values = self.open()
        self.close()
        if(button != 'Escolher' or len(values['tb_profissionais']) == 0):
            return None
        return values['tb_profissionais'][0]

    def buscar_profissional(self):
        layout = [[sg.Text('Buscar profissional', font=("Helvetica", 15))],
                  [sg.Text('CPF do profissional:', size=(20, 1)), sg.InputText('', key='cpf')],
                  [sg.Button('Confirmar'), sg.Cancel('Cancelar')]]
        self.__window = sg.Window('Buscar profissional').Layout(layout)
        button, values = self.open()
        self.close()
        if(button != 'Confirmar'):
            return None
        return int(values['cpf'])

    def mostrar_profissional(self, profissional):
        self.show_message('Profissional encontrado', f"Nome: {profissional.nome}\nEspecialidade: {profissional.especialidade}\nCPF: {profissional.cpf}\nCelular: {profissional.celular}\nRegistro Profissional: {profissional.rp}")
