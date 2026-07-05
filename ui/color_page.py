from PySide6.QtWidgets import QWidget, QVBoxLayout, QLabel, QPushButton, QLineEdit
from PySide6.QtCore import Qt


class ColorPage(QWidget):
    def __init__(self):
        super().__init__()

        layout = QVBoxLayout()
        layout.setContentsMargins(36, 32, 36, 24)
        layout.setSpacing(18)

        self.btn_back = QPushButton("‹ Back")

        title = QLabel("☾  Color Studio")
        title.setObjectName("Title")
        title.setAlignment(Qt.AlignCenter)

        subtitle = QLabel("COLOR WHEEL COMING NEXT")
        subtitle.setObjectName("Subtitle")
        subtitle.setAlignment(Qt.AlignCenter)

        moon = QLabel("◯")
        moon.setAlignment(Qt.AlignCenter)
        moon.setStyleSheet("font-size:96px;color:#A7D8FF;")

        palette = QLabel("Favorites    🩵   💙   💜   🤍   ❤️")
        palette.setObjectName("Small")
        palette.setAlignment(Qt.AlignCenter)

        self.hex_input = QLineEdit()
        self.hex_input.setPlaceholderText("#A7D8FF")

        self.btn_apply = QPushButton("Apply Color")

        layout.addWidget(self.btn_back)
        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(20)
        layout.addWidget(moon)
        layout.addWidget(palette)
        layout.addWidget(self.hex_input)
        layout.addWidget(self.btn_apply)
        layout.addStretch()

        self.setLayout(layout)