from PyQt6.QtCore import QObject, pyqtSignal

class AppSignals(QObject):
    state_changed = pyqtSignal(str)
    def __init__(self):
        super().__init__()
