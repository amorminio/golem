import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLineEdit, QPushButton, QLabel, 
                             QTextEdit, QMessageBox, QListWidget, QFrame)
from PySide6.QtCore import Qt

class SSHManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gerenciador SSH/SFTP - Debian")
        self.setMinimumSize(800, 500)

        # Widget Principal com Layout Horizontal (Lateral + Conteúdo)
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QHBoxLayout(self.central_widget)

        # --- 1. BARRA LATERAL (Servidores Salvos) ---
        self.setup_sidebar()

        # --- 2. ÁREA DE CONTEÚDO (Direita) ---
        self.content_layout = QVBoxLayout()
        self.main_layout.addLayout(self.content_layout, stretch=4) # Proporção maior

        self.setup_form()
        self.setup_logs()

    def setup_sidebar(self):
        sidebar_container = QVBoxLayout()
        
        label_sidebar = QLabel("Servidores Salvos")
        label_sidebar.setStyleSheet("font-weight: bold; margin-bottom: 5px;")
        
        self.server_list = QListWidget()
        self.server_list.setStyleSheet("""
            QListWidget {
                background-color: #2b2b2b;
                color: white;
                border-radius: 5px;
                padding: 5px;
            }
            QListWidget::item:selected {
                background-color: #3d5afe;
            }
        """)
        
        # Exemplo de dados (Depois você pode carregar de um JSON ou SQLite)
        self.server_list.addItem("Servidor Produção (192.168.1.10)")
        self.server_list.addItem("Raspberry Pi Local")
        self.server_list.addItem("Backup Server")
        
        # Evento de clique na lista
        self.server_list.itemClicked.connect(self.on_server_selected)

        btn_add_server = QPushButton("+ Adicionar Novo")
        
        sidebar_container.addWidget(label_sidebar)
        sidebar_container.addWidget(self.server_list)
        sidebar_container.addWidget(btn_add_server)

        # Adiciona ao layout principal com um separador visual
        self.main_layout.addLayout(sidebar_container, stretch=1)
        
        # Linha vertical separadora
        line = QFrame()
        line.setFrameShape(QFrame.VLine)
        line.setFrameShadow(QFrame.Sunken)
        self.main_layout.addWidget(line)

    def setup_form(self):
        form_layout = QHBoxLayout()
        self.input_host = QLineEdit()
        self.input_host.setPlaceholderText("IP/Host")
        self.input_user = QLineEdit()
        self.input_user.setPlaceholderText("Usuário")
        self.input_pass = QLineEdit()
        self.input_pass.setPlaceholderText("Senha")
        self.input_pass.setEchoMode(QLineEdit.Password)
        
        btn_conectar = QPushButton("Conectar")
        btn_conectar.clicked.connect(self.conectar_ssh)

        form_layout.addWidget(self.input_host)
        form_layout.addWidget(self.input_user)
        form_layout.addWidget(self.input_pass)
        form_layout.addWidget(btn_conectar)
        self.content_layout.addLayout(form_layout)

    def setup_logs(self):
        self.log_area = QTextEdit()
        self.log_area.setReadOnly(True)
        self.log_area.setStyleSheet("background-color: #1e1e1e; color: #00ff00; font-family: monospace;")
        self.content_layout.addWidget(QLabel("Console / Logs:"))
        self.content_layout.addWidget(self.log_area)

    def on_server_selected(self, item):
        # Aqui você implementaria a lógica de carregar os dados do servidor selecionado
        self.log_area.append(f"Servidor selecionado: {item.text()}")

    def conectar_ssh(self):
        self.log_area.append(f"Iniciando conexão com {self.input_host.text()}...")
        # Lógica do Paramiko aqui...

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SSHManager()
    window.show()
    sys.exit(app.exec())