from PySide6.QtWidgets import QWidget
from PySide6.QtWidgets import QPushButton
from PySide6.QtWidgets import QLabel
from PySide6.QtWidgets import QVBoxLayout
from PySide6.QtCore import Qt


class Sidebar(QWidget):

    def __init__(self):
        super().__init__()

        self.setFixedWidth(92)

        self.setStyleSheet("""
        QWidget{
            background:#0A0E16;
            border-right:1px solid #182233;
        }

        QLabel{
            color:#A7D8FF;
            font-size:34px;
            background:transparent;
            border:none;
        }

        QPushButton{
            background:transparent;
            border:none;
            border-radius:12px;
            color:#DCEBFF;
            padding:12px;
            font-size:20px;
        }

        QPushButton:hover{
            background:rgba(167,216,255,18);
        }
        """)

        layout = QVBoxLayout()

        layout.setContentsMargins(0,25,0,25)

        layout.setAlignment(Qt.AlignTop)

        self.logo = QLabel("☾")
        self.logo.setAlignment(Qt.AlignCenter)

        layout.addWidget(self.logo)

        layout.addSpacing(40)

        self.home = QPushButton("🏠")
        self.colors = QPushButton("🎨")
        self.music = QPushButton("🎵")
        self.settings = QPushButton("⚙")

        layout.addWidget(self.home)
        layout.addWidget(self.colors)
        layout.addWidget(self.music)

        layout.addStretch()

        layout.addWidget(self.settings)

        self.setLayout(layout)