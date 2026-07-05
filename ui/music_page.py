from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QHBoxLayout
from PySide6.QtCore import Qt


class MusicPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()
        layout.setContentsMargins(36, 32, 36, 24)
        layout.setSpacing(18)

        title = QLabel("☾  Music Sync")
        title.setObjectName("Title")
        title.setAlignment(Qt.AlignCenter)

        subtitle = QLabel("REACTIVE LIGHTING COMING NEXT")
        subtitle.setObjectName("Subtitle")
        subtitle.setAlignment(Qt.AlignCenter)

        row = QHBoxLayout()
        self.btn_start = QPushButton("🎵 Start")
        self.btn_stop = QPushButton("⏹ Stop")
        row.addWidget(self.btn_start)
        row.addWidget(self.btn_stop)

        meter = QLabel("Audio Level    ▁▂▃▄▅▆▇█▇▆▄▃▂▁")
        meter.setObjectName("Small")
        meter.setAlignment(Qt.AlignCenter)

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(30)
        layout.addLayout(row)
        layout.addWidget(meter)
        layout.addStretch()

        self.setLayout(layout)