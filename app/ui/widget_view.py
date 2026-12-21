
from PySide6.QtWidgets import (
    QFrame,
    QVBoxLayout,
    QHBoxLayout,
    QLabel
)
from PySide6.QtCore import Qt, QUrl, QPoint
from PySide6.QtWebEngineWidgets import QWebEngineView

from app.services.widget_manager import update_widget_geometry


class WidgetView(QFrame):

    def __init__(self, widget_data, parent=None):
        super().__init__(parent)

        self.widget_data = widget_data
        self.drag_position = QPoint()
        self.resize_start = QPoint()
        self.initial_size = self.size()
        self.resizing = False

        self.setMinimumSize(250, 180)

        self.resize(
            widget_data["width"],
            widget_data["height"]
        )

        self.setup_ui()

        self.move(
            widget_data["position_x"],
            widget_data["position_y"]
        )

    def setup_ui(self):

        self.setStyleSheet("""
            WidgetView {
                background-color: #151821;
                border: 1px solid #635bff;
                border-radius: 8px;
            }
        """)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(1, 1, 1, 1)
        main_layout.setSpacing(0)

        self.title_bar = QFrame()
        self.title_bar.setFixedHeight(32)
        self.title_bar.setStyleSheet("""
            QFrame {
                background-color: #252a38;
                border: none;
                border-top-left-radius: 7px;
                border-top-right-radius: 7px;
            }
        """)

        title_layout = QHBoxLayout(self.title_bar)
        title_layout.setContentsMargins(10, 0, 5, 0)

        title = QLabel(self.widget_data["name"])
        title.setStyleSheet("""
            color: white;
            font-weight: bold;
            border: none;
        """)

        title_layout.addWidget(title)
        title_layout.addStretch()
        main_layout.addWidget(self.title_bar)

        self.browser = QWebEngineView()
        self.browser.setUrl(QUrl(self.widget_data["url"]))
        main_layout.addWidget(self.browser, 1)

        self.resize_grip = QFrame()
        self.resize_grip.setFixedSize(18, 18)
        self.resize_grip.setCursor(
            Qt.CursorShape.SizeFDiagCursor
        )
        self.resize_grip.setStyleSheet("""
            QFrame {
                background-color: #635bff;
                border: none;
                border-bottom-right-radius: 6px;
            }
        """)

        grip_layout = QHBoxLayout()
        grip_layout.setContentsMargins(0, 0, 3, 3)
        grip_layout.addStretch()
        grip_layout.addWidget(self.resize_grip)
        main_layout.addLayout(grip_layout)

        self.title_bar.mousePressEvent = self.drag_start
        self.title_bar.mouseMoveEvent = self.drag_move
        self.title_bar.mouseReleaseEvent = self.drag_end

        self.resize_grip.mousePressEvent = self.resize_start_event
        self.resize_grip.mouseMoveEvent = self.resize_move_event
        self.resize_grip.mouseReleaseEvent = self.resize_end_event

    def save_geometry(self):

        update_widget_geometry(
            self.widget_data["id"],
            self.x(),
            self.y(),
            self.width(),
            self.height()
        )

    def drag_start(self, event):

        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_position = (
                event.globalPosition().toPoint()
                - self.frameGeometry().topLeft()
            )

    def drag_move(self, event):

        if event.buttons() & Qt.MouseButton.LeftButton:

            parent = self.parentWidget()

            if parent is None:
                return

            new_position = (
                event.globalPosition().toPoint()
                - self.drag_position
            )

            max_x = max(0, parent.width() - self.width())
            max_y = max(0, parent.height() - self.height())

            x = max(0, min(new_position.x(), max_x))
            y = max(0, min(new_position.y(), max_y))

            self.move(x, y)

    def drag_end(self, event):

        if event.button() == Qt.MouseButton.LeftButton:
            self.save_geometry()

    def resize_start_event(self, event):

        if event.button() == Qt.MouseButton.LeftButton:
            self.resizing = True
            self.resize_start = event.globalPosition().toPoint()
            self.initial_size = self.size()

    def resize_move_event(self, event):

        if not self.resizing:
            return

        parent = self.parentWidget()

        if parent is None:
            return

        current_position = event.globalPosition().toPoint()
        difference = current_position - self.resize_start

        max_width = max(250, parent.width() - self.x())
        max_height = max(180, parent.height() - self.y())

        new_width = self.initial_size.width() + difference.x()
        new_height = self.initial_size.height() + difference.y()

        new_width = max(250, min(new_width, max_width))
        new_height = max(180, min(new_height, max_height))

        self.resize(new_width, new_height)

    def resize_end_event(self, event):

        self.resizing = False
        self.save_geometry()

    def resizeEvent(self, event):

        super().resizeEvent(event)

        width_scale = self.width() / 400
        height_scale = self.height() / 300

        scale = min(width_scale, height_scale)
        scale = max(0.45, min(scale, 1.5))

        self.browser.setZoomFactor(scale)
