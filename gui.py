from PySide6.QtWidgets import QApplication, QWidget, QHBoxLayout, QStackedWidget
from PySide6.QtCore import QProcess, QTimer
import sys

from ui.theme import APP_STYLE
from ui.sidebar import Sidebar
from ui.home_page import HomePage
from ui.color_page import ColorPage
from ui.music_page import MusicPage


class MoonlightApp(QWidget):
    def __init__(self):
        super().__init__()

        self.process = None
        self.setWindowTitle("Moonlight - H617E Control Tool")
        self.setFixedSize(720, 520)
        self.setStyleSheet(APP_STYLE)

        self.sidebar = Sidebar()

        self.pages = QStackedWidget()
        self.home = HomePage()
        self.colors = ColorPage()
        self.music = MusicPage()

        self.pages.addWidget(self.home)
        self.pages.addWidget(self.colors)
        self.pages.addWidget(self.music)

        layout = QHBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        layout.addWidget(self.sidebar)
        layout.addWidget(self.pages)

        self.setLayout(layout)

        self.brightness_timer = QTimer(self)
        self.brightness_timer.setSingleShot(True)
        self.brightness_timer.timeout.connect(self.send_brightness)

        self.connect_signals()

    def connect_signals(self):
        self.sidebar.home.clicked.connect(lambda: self.pages.setCurrentWidget(self.home))
        self.sidebar.colors.clicked.connect(lambda: self.pages.setCurrentWidget(self.colors))
        self.sidebar.music.clicked.connect(lambda: self.pages.setCurrentWidget(self.music))

        self.home.btn_on.clicked.connect(lambda: self.run("on"))
        self.home.btn_off.clicked.connect(lambda: self.run("off"))
        self.home.btn_ambient.clicked.connect(lambda: self.run("ambient"))
        self.home.btn_rgb.clicked.connect(lambda: self.run("rgb"))
        self.home.btn_flash.clicked.connect(lambda: self.run("flash"))
        self.home.btn_drop.clicked.connect(lambda: self.run("drop"))
        self.home.btn_color_studio.clicked.connect(lambda: self.pages.setCurrentWidget(self.colors))

        self.home.brightness_slider.valueChanged.connect(self.brightness_changed)

        self.colors.btn_back.clicked.connect(lambda: self.pages.setCurrentWidget(self.home))

        self.music.btn_start.clicked.connect(self.start_sync)
        self.music.btn_stop.clicked.connect(self.stop_sync)

    def run(self, command, extra=None):
        if self.process:
            self.home.log.setText("Please wait for the current command to finish.")
            return

        self.home.status.setText("● Working")
        self.home.log.setText(f"Running {command}...")

        args = ["command.py", command]
        if extra is not None:
            args.append(str(extra))

        self.process = QProcess(self)
        self.process.finished.connect(self.finished)
        self.process.start(sys.executable, args)

    def finished(self):
        self.home.status.setText("● Ready")
        self.home.log.setText("Command finished.")
        self.process = None

    def brightness_changed(self):
        value = self.home.brightness_slider.value()
        self.home.brightness_value.setText(f"{value}%")
        self.brightness_timer.start(350)

    def send_brightness(self):
        self.run("brightness", self.home.brightness_slider.value())

    def start_sync(self):
        self.home.status.setText("● Music soon")
        self.home.log.setText("Music sync will be implemented next.")

    def stop_sync(self):
        self.home.status.setText("● Ready")
        self.home.log.setText("Sync stopped.")


def start_gui():
    app = QApplication([])
    window = MoonlightApp()
    window.show()
    app.exec()