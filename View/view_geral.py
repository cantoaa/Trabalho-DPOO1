import FreeSimpleGUI as sg


class ViewGeral:
    def __init__(self, control_geral):
        self.control_geral = control_geral
        self.__window = None
        self.init_components()

    def init_components(self):
        sg.ChangeLookAndFeel('Reddit')
        layout = [[sg.Text('Menu Geral', font=("Helvetica", 15))],
                  [sg.Button('Atendimentos', key=1, size=(25, 1))],
                  [sg.Button('Pacientes', key=2, size=(25, 1))],
                  [sg.Button('Profissionais', key=3, size=(25, 1))],
                  [sg.Button('Procedimentos', key=4, size=(25, 1))],
                  [sg.Button('Clinicas', key=5, size=(25, 1))],
                  [sg.Button('Sair', key=0, size=(25, 1))]]
        self.__window = sg.Window('Menu Geral', element_justification='center').Layout(layout)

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
