from PyQt6.QtWidgets import QWidget, QApplication
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPainter, QPen, QColor, QMouseEvent, QBrush

class AvatarWindow(QWidget):
    def __init__(self):
        super().__init__()  
        self.setWindowFlags(Qt.WindowType.WindowStaysOnTopHint | Qt.WindowType.FramelessWindowHint)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.resize(800, 800)
        self._drag_pos = None
        self.state = "idle"

    def paintEvent(self, event)  -> None:
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing, True)
        if self.state == "idle":
            painter.setPen(QPen(QColor("Cyan"), 3))
        elif self.state == "thinking":
            painter.setPen(QPen(QColor("magenta"), 3))
        elif self.state == "answering":
            painter.setPen(QPen(QColor("green"), 3))
        elif self.state == "sleeping":
            painter.setPen(QPen(QColor("Yellow"), 3))
        painter.drawEllipse(400, 400, 50, 50)

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            self._drag_pos = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
        

    def mouseMoveEvent(self, event: QMouseEvent)  -> None:
        if self._drag_pos is not None and event.buttons() & Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self._drag_pos)

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        if event.button() ==  Qt.MouseButton.LeftButton:
            self._drag_pos = None

    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Escape:
            self.close()        

    def set_state(self, state: str) -> None:
        self.state = state
        self.update()
