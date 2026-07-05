import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QLabel,
    QPushButton, QHBoxLayout, QFrame, QSlider
)
from PySide6.QtCore import Qt, QProcess, QTimer, QRectF
from PySide6.QtGui import QPainter, QColor, QFont


class StarBackground(QWidget):
    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        stars = [
            (54, 70, "·"), (360, 78, "✦"), (75, 185, "✧"),
            (390, 205, "·"), (42, 360, "✦"), (380, 420, "·"),
            (95, 560, "·"), (345, 590, "✧"), (215, 42, "·"),
        ]

        painter.setPen(QColor(167, 216, 255, 70))
        painter.setFont(QFont("Segoe UI", 12))

        for x, y, char in stars:
            painter.drawText(x, y, char)


class GoveeApp(StarBackground):
    def __init__(self):
        super().__init__()

        self.process = None
        self.brightness_timer = QTimer(self)
        self.brightness_timer.setSingleShot(True)
        self.brightness_timer.timeout.connect(self.send_brightness)

        self.setWindowTitle("Moonlight - H617E Control Tool")
        self.setFixedSize(460, 650)

        self.setStyleSheet("""
        QWidget {
            background: #0F1117;
            color: #E8EEF7;
            font-family: 'Segoe UI';
        }

        QLabel#Title {
            font-size: 30px;
            font-weight: 700;
            color: #E8EEF7;
        }

        QLabel#Moon {
            font-size: 22px;
            color: #A7D8FF;
            padding-right: 6px;
        }

        QLabel#Subtitle {
            color: #7D8796;
            font-size: 12px;
        }

        QLabel#Status {
            color: #A7D8FF;
            font-size: 14px;
            font-weight: 600;
        }

        QLabel#Section {
    background: transparent;
    border: none;
    color: #A7D8FF;
    font-size: 13px;
    font-weight: 600;
    padding: 0px;
    margin-bottom: 2px;
}

        QLabel#Footer {
            color: #5B6777;
            font-size: 11px;
        }

        QLabel#Audio {
            color: #A7D8FF;
            font-family: Consolas;
            font-size: 13px;
        }

        QLabel#Log {
            color: #7D8796;
            font-size: 12px;
        }

        QFrame#Card {
            background: rgba(23, 26, 34, 210);
            border: none;
            border-radius: 18px;
        }

        QPushButton {
            background: transparent;
            border: 1px solid transparent;
            border-radius: 9px;
            padding: 6px;
            min-height: 18px;
            color: #E8EEF7;
            font-size: 13px;
        }

        QPushButton:hover {
            background: rgba(167, 216, 255, 20);
            border: 1px solid #A7D8FF;
            color: #A7D8FF;
        }

        QPushButton:pressed {
            background: #A7D8FF;
            color: #0F1117;
        }

        QSlider::groove:horizontal {
            height: 4px;
            background: #252B36;
            border-radius: 2px;
        }

        QSlider::handle:horizontal {
            background: #A7D8FF;
            width: 12px;
            height: 12px;
            margin: -4px 0;
            border-radius: 6px;
        }

        QSlider::sub-page:horizontal {
            background: #A7D8FF;
            border-radius: 2px;
        }
        """)

        root = QVBoxLayout()
        root.setContentsMargins(28, 24, 28, 18)
        root.setSpacing(14)

        title_row = QHBoxLayout()
        title_row.setAlignment(Qt.AlignCenter)

        moon = QLabel("☾")
        moon.setObjectName("Moon")

        title = QLabel("Moonlight")
        title.setObjectName("Title")

        title_row.addWidget(moon)
        title_row.addWidget(title)

        subtitle = QLabel("H617E Control Tool")
        subtitle.setObjectName("Subtitle")
        subtitle.setAlignment(Qt.AlignCenter)

        self.status = QLabel("🟢 Ready")
        self.status.setObjectName("Status")
        self.status.setAlignment(Qt.AlignCenter)

        root.addLayout(title_row)
        root.addWidget(subtitle)
        root.addWidget(self.status)

        root.addWidget(self.lighting_card())
        root.addWidget(self.effects_card())
        root.addWidget(self.reactive_card())

        self.log = QLabel("Waiting for command...")
        self.log.setObjectName("Log")
        self.log.setAlignment(Qt.AlignCenter)

        footer = QLabel("@ZFHailey")
        footer.setObjectName("Footer")
        footer.setAlignment(Qt.AlignCenter)

        root.addWidget(self.log)
        root.addWidget(footer)

        self.setLayout(root)

    def card(self, title):
        frame = QFrame()
        frame.setObjectName("Card")

        layout = QVBoxLayout(frame)
        layout.setContentsMargins(16, 14, 16, 14)
        layout.setSpacing(8)

        label = QLabel(title)
        label.setObjectName("Section")
        layout.addWidget(label)

        return frame, layout

    def lighting_card(self):
        card, layout = self.card("Lighting")

        row = QHBoxLayout()
        self.btn_on = QPushButton("💡 Turn On")
        self.btn_off = QPushButton("🌙 Turn Off")
        row.addWidget(self.btn_on)
        row.addWidget(self.btn_off)
        layout.addLayout(row)

        self.brightness_label = QLabel("Brightness: 100%")
        self.brightness_label.setObjectName("Subtitle")

        self.brightness_slider = QSlider(Qt.Horizontal)
        self.brightness_slider.setMinimum(1)
        self.brightness_slider.setMaximum(100)
        self.brightness_slider.setValue(100)

        layout.addWidget(self.brightness_label)
        layout.addWidget(self.brightness_slider)

        self.btn_on.clicked.connect(lambda: self.run("on"))
        self.btn_off.clicked.connect(lambda: self.run("off"))
        self.brightness_slider.valueChanged.connect(self.brightness_changed)

        return card

    def effects_card(self):
        card, layout = self.card("Effects")

        row1 = QHBoxLayout()
        row2 = QHBoxLayout()

        self.btn_ambient = QPushButton("Ambient")
        self.btn_rgb = QPushButton("RGB")
        self.btn_flash = QPushButton("Flash")
        self.btn_drop = QPushButton("Drop")

        row1.addWidget(self.btn_ambient)
        row1.addWidget(self.btn_rgb)
        row2.addWidget(self.btn_flash)
        row2.addWidget(self.btn_drop)

        layout.addLayout(row1)
        layout.addLayout(row2)

        self.btn_ambient.clicked.connect(lambda: self.run("ambient"))
        self.btn_rgb.clicked.connect(lambda: self.run("rgb"))
        self.btn_flash.clicked.connect(lambda: self.run("flash"))
        self.btn_drop.clicked.connect(lambda: self.run("drop"))

        return card

    def reactive_card(self):
        card, layout = self.card("Reactive Lighting")

        row = QHBoxLayout()
        self.btn_start = QPushButton("🎵 Start")
        self.btn_stop = QPushButton("⏹ Stop")
        row.addWidget(self.btn_start)
        row.addWidget(self.btn_stop)
        layout.addLayout(row)

        self.audio = QLabel("Audio    ░░░░░░░░░░░░")
        self.audio.setObjectName("Audio")
        self.audio.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.audio)

        self.btn_start.clicked.connect(self.start_sync)
        self.btn_stop.clicked.connect(self.stop_sync)

        return card

    def run(self, command, extra=None):
        if self.process:
            self.log.setText("Please wait...")
            return

        self.status.setText("🟠 Working...")
        self.log.setText(f"Running {command}")

        args = ["command.py", command]
        if extra is not None:
            args.append(str(extra))

        self.process = QProcess(self)
        self.process.finished.connect(self.finished)
        self.process.start(sys.executable, args)

    def finished(self):
        self.status.setText("🟢 Ready")
        self.log.setText("Command finished.")
        self.process = None

    def brightness_changed(self):
        value = self.brightness_slider.value()
        self.brightness_label.setText(f"Brightness: {value}%")
        self.brightness_timer.start(350)

    def send_brightness(self):
        self.run("brightness", self.brightness_slider.value())

    def start_sync(self):
        self.status.setText("🟠 Sync coming soon")
        self.log.setText("Music sync will be implemented next.")

    def stop_sync(self):
        self.status.setText("🟢 Ready")
        self.log.setText("Sync stopped.")


def start_gui():
    app = QApplication([])
    window = GoveeApp()
    window.show()
    app.exec()