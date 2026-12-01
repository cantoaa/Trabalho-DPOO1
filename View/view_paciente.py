import FreeSimpleGUI as sg


class ViewPaciente:
    def __init__(self, control_paciente):
        self.control_paciente = control_paciente
        self.__window = None
        self.init_components()

    def init_components(self):
        sg.ChangeLookAndFeel('Reddit')
        layout = [[sg.Text('Menu Paciente', font=("Helvetica", 15))],
                  [sg.Button('Cadastrar Paciente', key=1, size=(30, 1))],
                  [sg.Button('Listar Pacientes', key=2, size=(30, 1))],
                  [sg.Button('Buscar Paciente', key=3, size=(30, 1))],
                  [sg.Button('Alterar Paciente', key=4, size=(30, 1))],
                  [sg.Button('Voltar ao Menu Principal', key=0, size=(30, 1))]]
        self.__window = sg.Window('Pacientes', element_justification='center').Layout(layout)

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

    def cadastrar_paciente(self):
        layout = [[sg.Text('Cadastrar Paciente', font=("Helvetica", 15))],
                  [sg.Text('Nome:', size=(15, 1)), sg.InputText('', key='nome')],
                  [sg.Text('Celular:', size=(15, 1)), sg.InputText('', key='celular')],
                  [sg.Text('CPF:', size=(15, 1)), sg.InputText('', key='cpf')],
                  [sg.Text('Idade:', size=(15, 1)), sg.InputText('', key='idade')],
                  [sg.Button('Confirmar'), sg.Cancel('Cancelar')]]
        self.__window = sg.Window('Cadastrar Paciente').Layout(layout)
        button, values = self.open()
        self.close()
        if(button != 'Confirmar'):
            return None
        return [values['nome'], int(values['celular']), int(values['cpf']), int(values['idade'])]

    def linhas_pacientes(self, pacientes):
        return [[paciente.nome, paciente.celular, paciente.cpf, paciente.idade] for paciente in pacientes]

    def listar_pacientes(self, pacientes):
        layout = [[sg.Table(values=self.linhas_pacientes(pacientes), headings=['Nome', 'Celular', 'CPF', 'Idade'],
                            auto_size_columns=True, justification='left', num_rows=min(15, len(pacientes)))],
                  [sg.Button('OK')]]
        self.__window = sg.Window('Pacientes').Layout(layout)
        self.open()
        self.close()

    def escolher_paciente(self, pacientes):
        layout = [[sg.Text('Selecione o paciente e clique em Escolher')],
                  [sg.Table(values=self.linhas_pacientes(pacientes), headings=['Nome', 'Celular', 'CPF', 'Idade'],
                            auto_size_columns=True, justification='left', num_rows=min(15, len(pacientes)),
                            select_mode=sg.TABLE_SELECT_MODE_BROWSE, key='tb_pacientes')],
                  [sg.Button('Escolher'), sg.Cancel('Cancelar')]]
        self.__window = sg.Window('Escolha o paciente').Layout(layout)
        button, values = self.open()
        self.close()
        if(button != 'Escolher' or len(values['tb_pacientes']) == 0):
            return None
        return values['tb_pacientes'][0]

    def buscar_paciente(self):
        layout = [[sg.Text('Buscar Paciente', font=("Helvetica", 15))],
                  [sg.Text('CPF:', size=(15, 1)), sg.InputText('', key='cpf')],
                  [sg.Button('Confirmar'), sg.Cancel('Cancelar')]]
        self.__window = sg.Window('Buscar Paciente').Layout(layout)
        button, values = self.open()
        self.close()
        if(button != 'Confirmar'):
            return None
        return int(values['cpf'])

    def mostrar_paciente(self, paciente):
        self.show_message('Paciente encontrado', f"Nome: {paciente.nome}\nCelular: {paciente.celular}\nCPF: {paciente.cpf}\nIdade: {paciente.idade}")
