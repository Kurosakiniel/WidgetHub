from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QPushButton,
    QFrame,
    QMessageBox,
    QStackedWidget,
    QScrollArea
)
from PySide6.QtCore import Qt

from app.ui.add_widget import AddWidgetDialog
from app.ui.edit_widget import EditWidgetDialog
from app.ui.widget_view import WidgetView

from app.services.widget_manager import (
    get_all_widgets,
    delete_widget,
    toggle_widget
)


class Dashboard(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("WidgetHub")
        self.setMinimumSize(1100, 700)

        self.widget_views = []

        self.setup_ui()
        self.refresh_widgets()
        self.show_dashboard()

        self.setStyleSheet("""
            QMainWindow {
                background-color: #0f1117;
            }

            QLabel {
                color: #ffffff;
                font-family: 'Segoe UI';
            }

            QPushButton {
                background-color: #1c202b;
                color: #ffffff;
                border: none;
                padding: 12px;
                border-radius: 8px;
                text-align: left;
            }

            QPushButton:hover {
                background-color: #292f40;
            }
        """)

    # =====================================
    # INTERFACE PRINCIPAL
    # =====================================

    def setup_ui(self):

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout(central)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # SIDEBAR
        sidebar = QFrame()
        sidebar.setFixedWidth(230)

        sidebar.setStyleSheet("""
            background-color: #151821;
        """)

        sidebar_layout = QVBoxLayout(sidebar)
        sidebar_layout.setContentsMargins(20, 25, 20, 20)

        logo = QLabel("WidgetHub")
        logo.setStyleSheet("""
            font-size: 24px;
            font-weight: bold;
        """)

        sidebar_layout.addWidget(logo)
        sidebar_layout.addSpacing(35)

        self.btn_dashboard = QPushButton("Dashboard")
        self.btn_widgets = QPushButton("Meus Widgets")
        self.btn_settings = QPushButton("Configurações")

        self.btn_dashboard.clicked.connect(self.show_dashboard)
        self.btn_widgets.clicked.connect(self.show_widgets)

        sidebar_layout.addWidget(self.btn_dashboard)
        sidebar_layout.addWidget(self.btn_widgets)
        sidebar_layout.addWidget(self.btn_settings)

        sidebar_layout.addStretch()

        version = QLabel("WidgetHub v0.1.0")
        version.setStyleSheet("color: #777777;")

        sidebar_layout.addWidget(version)

        # PÁGINAS
        self.pages = QStackedWidget()

        self.dashboard_page = self.create_dashboard_page()
        self.widgets_page = self.create_widgets_page()

        self.pages.addWidget(self.dashboard_page)
        self.pages.addWidget(self.widgets_page)

        main_layout.addWidget(sidebar)
        main_layout.addWidget(self.pages)

    # =====================================
    # DASHBOARD
    # =====================================

    def create_dashboard_page(self):

        page = QWidget()

        layout = QVBoxLayout(page)
        layout.setContentsMargins(35, 30, 35, 30)

        title = QLabel("Dashboard")
        title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
        """)

        subtitle = QLabel(
            "Gerencie e organize todos os seus widgets."
        )
        subtitle.setStyleSheet("color: #888888;")

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(25)

        # ESTATÍSTICAS
        stats_layout = QHBoxLayout()

        self.total_stat = self.create_stat(
            "0", "Widgets cadastrados"
        )

        self.active_stat = self.create_stat(
            "0", "Widgets ativos"
        )

        stats_layout.addWidget(self.total_stat)
        stats_layout.addWidget(self.active_stat)

        layout.addLayout(stats_layout)
        layout.addSpacing(25)

        # CABEÇALHO
        header = QHBoxLayout()

        widgets_title = QLabel("Meus Widgets")
        widgets_title.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
        """)

        add_button = QPushButton("+ Adicionar widget")
        add_button.setStyleSheet("""
            QPushButton {
                background-color: #635bff;
                font-weight: bold;
            }

            QPushButton:hover {
                background-color: #5148e5;
            }
        """)

        add_button.clicked.connect(self.open_add_widget)

        header.addWidget(widgets_title)
        header.addStretch()
        header.addWidget(add_button)

        layout.addLayout(header)
        layout.addSpacing(15)

        # CAIXA DOS WIDGETS
        self.dashboard_area = QFrame()
        self.dashboard_area.setStyleSheet("""
            QFrame {
                background-color: #151821;
                border: 1px solid #252a38;
                border-radius: 12px;
            }
        """)

        area_layout = QVBoxLayout(self.dashboard_area)
        area_layout.setContentsMargins(8, 8, 8, 8)

        # ROLAGEM DOS CARDS
        self.dashboard_scroll = QScrollArea()
        self.dashboard_scroll.setWidgetResizable(True)
        self.dashboard_scroll.setFrameShape(
            QFrame.Shape.NoFrame
        )

        self.dashboard_scroll.setStyleSheet("""
            QScrollArea {
                background-color: #151821;
                border: none;
            }

            QScrollBar:vertical {
                background-color: #151821;
                width: 8px;
            }

            QScrollBar::handle:vertical {
                background-color: #303647;
                border-radius: 4px;
            }

            QScrollBar::handle:vertical:hover {
                background-color: #635bff;
            }
        """)

        self.dashboard_scroll.viewport().setStyleSheet("""
            background-color: #151821;
            border: none;
        """)

        self.dashboard_cards_container = QWidget()
        self.dashboard_cards_container.setStyleSheet("""
            QWidget {
                background-color: #151821;
                border: none;
            }
        """)

        self.dashboard_cards_layout = QVBoxLayout(
            self.dashboard_cards_container
        )

        self.dashboard_cards_layout.setContentsMargins(
            0, 0, 0, 0
        )

        self.dashboard_cards_layout.setSpacing(10)

        self.dashboard_scroll.setWidget(
            self.dashboard_cards_container
        )

        area_layout.addWidget(self.dashboard_scroll)

        layout.addWidget(self.dashboard_area, 1)

        return page

    # =====================================
    # MEUS WIDGETS - ÁREA DE TRABALHO
    # =====================================

    def create_widgets_page(self):

        page = QWidget()

        layout = QVBoxLayout(page)
        layout.setContentsMargins(35, 30, 35, 30)

        title = QLabel("Meus Widgets")
        title.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
        """)

        subtitle = QLabel(
            "Organize seus widgets na área de trabalho."
        )
        subtitle.setStyleSheet("color: #888888;")

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(20)

        self.widgets_area = QScrollArea()
        self.widgets_area.setWidgetResizable(False)

        self.widgets_area.setStyleSheet("""
            QScrollArea {
                background-color: #11141d;
                border: 1px solid #252a38;
                border-radius: 12px;
            }

            QScrollBar:vertical {
                background-color: #151821;
                width: 10px;
            }

            QScrollBar:horizontal {
                background-color: #151821;
                height: 10px;
            }

            QScrollBar::handle {
                background-color: #303647;
                border-radius: 4px;
            }
        """)

        self.widgets_area.viewport().setStyleSheet("""
            background-color: #11141d;
        """)

        self.canvas = QWidget()
        self.canvas.resize(1600, 1000)

        self.canvas.setStyleSheet("""
            background-color: #11141d;
        """)

        self.widgets_area.setWidget(self.canvas)

        layout.addWidget(self.widgets_area, 1)

        return page

    # =====================================
    # ESTATÍSTICAS
    # =====================================

    def create_stat(self, value, description):

        card = QFrame()
        card.setStyleSheet("""
            QFrame {
                background-color: #151821;
                border: 1px solid #252a38;
                border-radius: 10px;
            }
        """)

        layout = QVBoxLayout(card)

        number = QLabel(value)
        number.setObjectName("stat_number")

        number.setStyleSheet("""
            font-size: 28px;
            font-weight: bold;
            border: none;
        """)

        text = QLabel(description)
        text.setStyleSheet("""
            color: #888888;
            border: none;
        """)

        layout.addWidget(number)
        layout.addWidget(text)

        return card

    # =====================================
    # NAVEGAÇÃO
    # =====================================

    def show_dashboard(self):

        self.pages.setCurrentWidget(self.dashboard_page)

        self.btn_dashboard.setStyleSheet(
            "background-color: #292f40;"
        )

        self.btn_widgets.setStyleSheet("")

    def show_widgets(self):

        self.pages.setCurrentWidget(self.widgets_page)

        self.btn_widgets.setStyleSheet(
            "background-color: #292f40;"
        )

        self.btn_dashboard.setStyleSheet("")

        self.refresh_canvas()

    # =====================================
    # CADASTRO
    # =====================================

    def open_add_widget(self):

        dialog = AddWidgetDialog(self)

        if dialog.exec():
            self.refresh_widgets()

    # =====================================
    # EDIÇÃO
    # =====================================

    def open_edit_widget(self, widget):

        dialog = EditWidgetDialog(widget, self)

        if dialog.exec():
            self.refresh_widgets()

    # =====================================
    # EXCLUSÃO
    # =====================================

    def remove_widget(self, widget_id, widget_name):

        response = QMessageBox.question(
            self,
            "Excluir widget",
            f"Deseja realmente excluir '{widget_name}'?",
            QMessageBox.StandardButton.Yes |
            QMessageBox.StandardButton.No
        )

        if response == QMessageBox.StandardButton.Yes:

            delete_widget(widget_id)
            self.refresh_widgets()

    # =====================================
    # ATIVAR / DESATIVAR
    # =====================================

    def change_widget_status(self, widget_id):

        toggle_widget(widget_id)
        self.refresh_widgets()

    # =====================================
    # ATUALIZAR DASHBOARD
    # =====================================

    def refresh_widgets(self):

        widgets = get_all_widgets()

        total = len(widgets)

        active = sum(
            widget["active"] for widget in widgets
        )

        self.total_stat.findChild(
            QLabel, "stat_number"
        ).setText(str(total))

        self.active_stat.findChild(
            QLabel, "stat_number"
        ).setText(str(active))

        # LIMPAR CARDS ANTIGOS
        while self.dashboard_cards_layout.count():

            item = self.dashboard_cards_layout.takeAt(0)

            if item.widget():
                item.widget().deleteLater()

        if not widgets:

            empty_label = QLabel(
                "Nenhum widget cadastrado ainda."
            )

            empty_label.setAlignment(
                Qt.AlignmentFlag.AlignCenter
            )

            empty_label.setStyleSheet("""
                color: #888888;
                font-size: 15px;
                background-color: transparent;
                border: none;
            """)

            self.dashboard_cards_layout.addStretch()
            self.dashboard_cards_layout.addWidget(empty_label)
            self.dashboard_cards_layout.addStretch()

        else:

            for widget in widgets:
                self.create_widget_card(widget)

            self.dashboard_cards_layout.addStretch()

        # ATUALIZAR ÁREA VISUAL
        if self.pages.currentWidget() == self.widgets_page:
            self.refresh_canvas()

    # =====================================
    # CARD DE CADA WIDGET
    # =====================================

    def create_widget_card(self, widget):

        card = QFrame()

        card.setStyleSheet("""
            QFrame {
                background-color: #1c202b;
                border: 1px solid #303647;
                border-radius: 8px;
            }
        """)

        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(12, 10, 12, 10)
        card_layout.setSpacing(5)

        name = QLabel(widget["name"])
        name.setStyleSheet("""
            font-size: 17px;
            font-weight: bold;
            background: transparent;
            border: none;
        """)

        url = QLabel(widget["url"])
        url.setWordWrap(True)
        url.setStyleSheet("""
            color: #888888;
            background: transparent;
            border: none;
        """)

        status_text = (
            "Ativo" if widget["active"] else "Desativado"
        )

        status = QLabel(f"Status: {status_text}")
        status.setStyleSheet("""
            color: #aaaaaa;
            background: transparent;
            border: none;
        """)

        actions = QHBoxLayout()

        edit_button = QPushButton("Editar")
        edit_button.clicked.connect(
            lambda checked=False, w=widget:
            self.open_edit_widget(w)
        )

        toggle_text = (
            "Desativar" if widget["active"] else "Ativar"
        )

        toggle_button = QPushButton(toggle_text)
        toggle_button.clicked.connect(
            lambda checked=False, wid=widget["id"]:
            self.change_widget_status(wid)
        )

        delete_button = QPushButton("Excluir")
        delete_button.setStyleSheet("""
            QPushButton {
                background-color: #8b3038;
            }

            QPushButton:hover {
                background-color: #b33b46;
            }
        """)

        delete_button.clicked.connect(
            lambda checked=False,
            wid=widget["id"],
            wname=widget["name"]:
            self.remove_widget(wid, wname)
        )

        actions.addWidget(edit_button)
        actions.addWidget(toggle_button)
        actions.addWidget(delete_button)

        card_layout.addWidget(name)
        card_layout.addWidget(url)
        card_layout.addWidget(status)
        card_layout.addLayout(actions)

        self.dashboard_cards_layout.addWidget(card)

    # =====================================
    # ATUALIZAR ÁREA DE TRABALHO
    # =====================================

    def refresh_canvas(self):

        widgets = get_all_widgets()

        for view in self.widget_views:
            view.deleteLater()

        self.widget_views.clear()

        active_widgets = [
            widget for widget in widgets
            if widget["active"]
        ]

        if not active_widgets:
            return

        for widget in active_widgets:

            view = WidgetView(widget, self.canvas)

            view.show()

            self.widget_views.append(view)
