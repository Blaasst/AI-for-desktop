from PyQt6.QtWidgets import QWidget, QApplication
from PyQt6.QtCore import Qt
import sys
from  user_interface.avatar_window import AvatarWindow
from  user_interface.signals import AppSignals
from core.watcher import GameWatcher

def main() -> None:
    app = QApplication(sys.argv)
    signals = AppSignals()
    window = AvatarWindow()
    signals.state_changed.connect(window.set_state)
    watcher = GameWatcher(signals)
    watcher.start()
    window.show()
    app.aboutToQuit.connect(watcher.stop)
    sys.exit(app.exec())

if __name__ == "__main__":
    main()