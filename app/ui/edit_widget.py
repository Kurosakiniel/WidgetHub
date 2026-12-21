
from PySide6.QtWidgets import (
    QDialog,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QMessageBox
)

from app.services.widget_manager import update_widget


class EditWidgetDialog(QDialog):

    def __init__(self, widget, parent=None):
        super().__init__(parent)

        self.widget = widget

        self.setWindowTitle("Editar Widget")
        self.setFixedSize(450, 320)

        self.setup_ui()

        self.setStyleSheet("""
            QDialog {
                background-color: #151821;
            }

            QLabel {
                color: white;
                font-size: 14px;
            }

            QLineEdit {
                background-color: #1c202b;
                color: white;
                border: 1px solid #303647;
                border-radius: 7px;
                padding: 10px;
            }

            QPushButton {
                background-color: #635bff;
                color: white;
                border: none;
                border-radius: 7px;
                padding: 11px;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #5148e5;
            }
        """)

    def setup_ui(self):

        layout = QVBoxLayout(self)
        layout.setSpacing(12)
        layout.setContentsMargins(25, 25, 25, 25)

        title = QLabel("Editar widget")
        title.setStyleSheet(
            "font-size: 22px; font-weight: bold;"
        )

        layout.addWidget(title)

        layout.addWidget(QLabel("Nome do widget"))

        self.name_input = QLineEdit()
        self.name_input.setText(self.widget["name"])

        layout.addWidget(self.name_input)

        layout.addWidget(QLabel("URL do widget"))

        self.url_input = QLineEdit()
        self.url_input.setText(self.widget["url"])

        layout.addWidget(self.url_input)

        layout.addStretch()

        buttons = QHBoxLayout()

        cancel_button = QPushButton("Cancelar")
        cancel_button.setStyleSheet("""
            QPushButton {
                background-color: #303647;
            }
        """)
        cancel_button.clicked.connect(self.reject)

        save_button = QPushButton("Salvar alterações")
        save_button.clicked.connect(self.save_widget)

        buttons.addWidget(cancel_button)
        buttons.addWidget(save_button)

        layout.addLayout(buttons)

    def save_widget(self):

        name = self.name_input.text().strip()
        url = self.url_input.text().strip()

        if not name or not url:
            QMessageBox.warning(
                self,
                "Atenção",
                "Preencha o nome e a URL do widget."
            )
            return

        if not url.startswith(("http://", "https://")):
            QMessageBox.warning(
                self,
                "URL inválida",
                "A URL precisa começar com http:// ou https://."
            )
            return

        update_widget(
            self.widget["id"],
            name,
            url
        )

        QMessageBox.information(
            self,
            "Sucesso",
            "Widget atualizado com sucesso!"
        )

        self.accept()
