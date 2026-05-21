import sys
from PyQt5.QtWidgets import QApplication, QDialog, QMessageBox
import pymysql # Biblioteca para conexão com o MySQL
# Importa a classe gerada pelo seu arquivo (ajuste o nome do arquivo se necessário)
from ficha_usuario import Ui_Dialog

class ControleFicha(QDialog):
    def __init__(self):
        super().__init__()
        # 1. Configura a interface visual criada no Qt Designer
        self.ui = Ui_Dialog()
        self.ui.setupUi(self)

        # 2. Conecta cada botão a uma função de ação
        self.configurar_botoes()

    def configurar_botoes(self):
        self.ui.btn_incluir.clicked.connect(self.acao_incluir)
        self.ui.btn_localizar.clicked.connect(self.acao_localizar)
        self.ui.btn_Deletar.clicked.connect(self.acao_deletar)
        self.ui.btn_Atualizar.clicked.connect(self.acao_atualizar)
    def acao_incluir(self):
        nome = self.ui.nome_usuario.text() # Pega o texto digitado
        if nome.strip() == "":
            QMessageBox.warning(self, "Aviso", "Por favor, digite um nome!")
            return
        
        db = self.conectar_banco()
        if db:
            try:
                cursor = db.cursor()
                # O 'codigo' é AUTO_INCREMENT, então inserimos apenas o 'nome'
                sql = "INSERT INTO usuarios (nome) VALUES (%s)"
                cursor.execute(sql, (nome,))
                db.commit()
                QMessageBox.information(self, "Sucesso", f"Usuário '{nome}' gravado no banco!")
                self.ui.nome_usuario.clear()
            except Exception as e:
                QMessageBox.critical(self, "Erro", f"Falha ao incluir:\n{e}")
            finally:
                db.close()
        
        print(f"Usuário incluído: {nome}")
        # Limpa o campo após incluir
        self.ui.nome_usuario.clear()
    def acao_localizar(self):
        nome = self.ui.nome_usuario.text()
        if nome.strip() == "":
            QMessageBox.warning(self, "Aviso", "Digite um nome para localizar!")
            return

        QMessageBox.information(self, "Localizar", f"Buscando pelo usuário: {nome}")


        print("Ação de localizar acionada.")
        
    def acao_deletar(self):
        nome = self.ui.nome_usuario.text()
        if nome.strip() == "":
            QMessageBox.warning(self, "Aviso", "Selecione ou digite um nome para deletar!")
            return
        
        QMessageBox.information(self, "Deletar", f"Usuário '{nome}' deletado do sistema.")
        self.ui.nome_usuario.clear()
        print("Ação de deletar acionada.")

    def acao_atualizar(self):
        nome = self.ui.nome_usuario.text()
        if nome.strip() == "":
            QMessageBox.warning(self, "Aviso", "Digite um nome para atualizar!")
            return
        
        QMessageBox.information(self, "Atualizar", f"Dados do usuário '{nome}' atualizados.")

        print("Ação de atualizar acionada.")

    def conectar_banco(self):
        """Estabelece a conexão com o banco de dados MySQL na porta 3307"""
        try:
            conexao = pymysql.connect(
                host="localhost",
                port=3307,          # Porta indicada por você
                user="root",        # Substitua pelo seu usuário do MySQL se for diferente
                password="usbw",    # Coloque a senha do seu MySQL aqui
                database="test",    # SUBSTITUA PELO NOME DO SEU BANCO DE DADOS
                charset="latin1"    # Alinhado com o CHARSET da sua imagem
            )
            return conexao
        except Exception as e:
            QMessageBox.critical(self, "Erro de Conexão", f"Não foi possível conectar ao banco:\n{e}")
            return None
# 4. Execução do programa
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ControleFicha()
    window.show()
    sys.exit(app.exec_())