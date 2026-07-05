from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout, QSlider
from PySide6.QtCore import Qt


class HomePage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()
        layout.setContentsMargins(36, 32, 36, 24)
        layout.setSpacing(18)

        title = QLabel("☾  Moonlight")
        title.setObjectName("Title")
        title.setAlignment(Qt.AlignCenter)

        subtitle = QLabel("H617E CONTROL TOOL")
        subtitle.setObjectName("Subtitle")
        subtitle.setAlignment(Qt.AlignCenter)

        self.status = QLabel("● Ready")
        self.status.setObjectName("Status")
        self.status.setAlignment(Qt.AlignCenter)

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(self.status)
        layout.addSpacing(16)

        layout.addLayout(self.section("Lighting"))

        row = QHBoxLayout()
        self.btn_on = QPushButton("💡 Turn On")
        self.btn_off = QPushButton("🌙 Turn Off")
        row.addWidget(self.btn_on)
        row.addWidget(self.btn_off)
        layout.addLayout(row)

        bright_row = QHBoxLayout()
        self.brightness_label = QLabel("Brightness")
        self.brightness_label.setObjectName("Small")
        self.brightness_value = QLabel("100%")
        self.brightness_value.setObjectName("Status")

        bright_row.addWidget(self.brightness_label)
        bright_row.addWidget(self.brightness_value)
        bright_row.addStretch()

        self.brightness_slider = QSlider(Qt.Horizontal)
        self.brightness_slider.setRange(1, 100)
        self.brightness_slider.setValue(100)

        layout.addLayout(bright_row)
        layout.addWidget(self.brightness_slider)

        layout.addSpacing(16)
        layout.addLayout(self.section("Color Studio"))

        self.btn_color_studio = QPushButton("Open Color Studio  ›")
        layout.addWidget(self.btn_color_studio)

        row2 = QHBoxLayout()
        self.btn_ambient = QPushButton("Ambient")
        self.btn_rgb = QPushButton("RGB")
        self.btn_flash = QPushButton("Flash")
        self.btn_drop = QPushButton("Drop")
        row2.addWidget(self.btn_ambient)
        row2.addWidget(self.btn_rgb)
        row2.addWidget(self.btn_flash)
        row2.addWidget(self.btn_drop)
        layout.addLayout(row2)

        layout.addSpacing(16)
        layout.addLayout(self.section("Music Sync"))

        row3 = QHBoxLayout()
        self.btn_start = QPushButton("🎵 Start")
        self.btn_stop = QPushButton("⏹ Stop")
        row3.addWidget(self.btn_start)
        row3.addWidget(self.btn_stop)
        layout.addLayout(row3)

        self.audio_meter = QLabel("Audio Level    ▁▂▃▄▅▆▇█▇▆▄▃▂▁")
        self.audio_meter.setObjectName("Small")
        layout.addWidget(self.audio_meter)

        layout.addStretch()

        self.log = QLabel("Waiting for command...")
        self.log.setObjectName("Small")
        self.log.setAlignment(Qt.AlignCenter)

        footer = QLabel("@ZFHailey")
        footer.setObjectName("Small")
        footer.setAlignment(Qt.AlignCenter)

        layout.addWidget(self.log)
        layout.addWidget(footer)

        self.setLayout(layout)

    def section(self, text):
        row = QHBoxLayout()

        star = QLabel("✦")
        star.setStyleSheet("color:#A7D8FF; font-size:18px;")

        label = QLabel(text)
        label.setObjectName("Section")

        line = QLabel("─" * 38)
        line.setStyleSheet("color:#172033;")

        row.addWidget(star)
        row.addSpacing(8)
        row.addWidget(label)
        row.addSpacing(12)
        row.addWidget(line)
        row.addStretch()

        return row