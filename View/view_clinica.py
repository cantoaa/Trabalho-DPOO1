import FreeSimpleGUI as sg


class ViewClinica:
    def __init__(self, control_clinica):
        self.control_clinica = control_clinica
        self.__window = None
        self.init_components()

    def init_components(self):
        sg.ChangeLookAndFeel('Reddit')
        layout = [[sg.Text('Menu Clinica', font=("Helvetica", 15))],
                  [sg.Button('Cadastrar clinica', key=1, size=(30, 1))],
                  [sg.Button('Excluir clinica', key=2, size=(30, 1))],
                  [sg.Button('Listar clinicas', key=3, size=(30, 1))],
                  [sg.Button('Buscar clinica', key=4, size=(30, 1))],
                  [sg.Button('Alterar clinica', key=5, size=(30, 1))],
                  [sg.Button('Voltar ao Menu Principal', key=0, size=(30, 1))]]
        self.__window = sg.Window('Clinicas', element_justification='center').Layout(layout)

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

    def linhas_clinicas(self, clinicas):
        return [[clinica.nome, clinica.localizacao, clinica.descricao, clinica.horario[0], clinica.horario[1]] for clinica in clinicas]

    def listar_clinicas(self, clinicas):
        layout = [[sg.Table(values=self.linhas_clinicas(clinicas), headings=['Nome', 'Localização', 'Descrição', 'Abre', 'Fecha'],
                            auto_size_columns=True, justification='left', num_rows=min(15, len(clinicas)))],
                  [sg.Button('OK')]]
        self.__window = sg.Window('Clinicas').Layout(layout)
        self.open()
        self.close()

    def buscar_clinica(self):
        layout = [[sg.Text('Buscar clinica', font=("Helvetica", 15))],
                  [sg.Text('Nome:', size=(15, 1)), sg.InputText('', key='nome')],
                  [sg.Text('Localização:', size=(15, 1)), sg.InputText('', key='localizacao')],
                  [sg.Button('Confirmar'), sg.Cancel('Cancelar')]]
        self.__window = sg.Window('Buscar clinica').Layout(layout)
        button, values = self.open()
        self.close()
        if(button != 'Confirmar'):
            return None
        return {"nome" : values['nome'], "localizacao" : values['localizacao']}

    def criar_clinica(self):
        layout = [[sg.Text('Cadastrar clinica', font=("Helvetica", 15))],
                  [sg.Text('Nome:', size=(25, 1)), sg.InputText('', key='nome')],
                  [sg.Text('Localização:', size=(25, 1)), sg.InputText('', key='localizacao')],
                  [sg.Text('Descrição:', size=(25, 1)), sg.InputText('', key='descricao')],
                  [sg.Text('Horario de abertura:', size=(25, 1)), sg.InputText('', key='horario1')],
                  [sg.Text('Horario de fechamento:', size=(25, 1)), sg.InputText('', key='horario2')],
                  [sg.Button('Confirmar'), sg.Cancel('Cancelar')]]
        self.__window = sg.Window('Cadastrar clinica').Layout(layout)
        button, values = self.open()
        self.close()
        if(button != 'Confirmar'):
            return None
        return {"nome" : values['nome'], "localizacao" : values['localizacao'], "descricao" : values['descricao'],
                "horario1" : int(values['horario1']), "horario2" : int(values['horario2'])}

    def escolher_clinica(self, clinicas):
        layout = [[sg.Text('Selecione a clinica e clique em Escolher')],
                  [sg.Table(values=self.linhas_clinicas(clinicas), headings=['Nome', 'Localização', 'Descrição', 'Abre', 'Fecha'],
                            auto_size_columns=True, justification='left', num_rows=min(15, len(clinicas)),
                            select_mode=sg.TABLE_SELECT_MODE_BROWSE, key='tb_clinicas')],
                  [sg.Button('Escolher'), sg.Cancel('Cancelar')]]
        self.__window = sg.Window('Escolha a clinica').Layout(layout)
        button, values = self.open()
        self.close()
        if(button != 'Escolher' or len(values['tb_clinicas']) == 0):
            return None
        return values['tb_clinicas'][0]

    def mostrar_clinica(self, clinica):
        self.show_message('Clinica encontrada', f"Nome: {clinica.nome}\nLocalização: {clinica.localizacao}\nDescrição: {clinica.descricao}\nHorario(abertura): {clinica.horario[0]}\nHorario(fechamento): {clinica.horario[1]}")
