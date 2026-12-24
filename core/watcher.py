import os, time, psutil, dotenv
from PyQt6.QtCore import QThread
from  user_interface.signals import AppSignals

dotenv.load_dotenv(override=True)
game = os.getenv("GAME_PROCESSES", "")
game = set(game.lower().strip().split(","))
# print("Jeux chargés :", repr(game))
class GameWatcher(QThread):
    def __init__(self, signals: AppSignals): 
        super().__init__()
        self.signals = signals
        self.game = game
        self.running = True
        self.gaming = False

    def run(self):
        while self.running:
            game_detected = False
            for proc in psutil.process_iter(['name']):
                if (proc.info['name'] or "").lower() in self.game:
                    # print(f"Jeu détecté : {proc.info['name']}")
                    game_detected = True
                    break
            if game_detected and not self.gaming:
                self.gaming = True
                self.signals.state_changed.emit("sleeping")
            elif not game_detected and self.gaming:
                self.gaming = False
                self.signals.state_changed.emit("idle")
            time.sleep(3)

    def stop(self):
        self.running = False
        self.wait()

