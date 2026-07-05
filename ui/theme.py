WINDOW_BACKGROUND = "#070B12"
SIDEBAR = "#0A0E16"
PRIMARY = "#A7D8FF"
TEXT = "#EAF3FF"
TEXT_DIM = "#7F8DA3"
TEXT_FAINT = "#657287"
SEPARATOR = "#172033"
HOVER = "rgba(167,216,255,18)"


APP_STYLE = f"""
QWidget {{
    background: {WINDOW_BACKGROUND};
    color: {TEXT};
    font-family: Segoe UI;
}}

QLabel {{
    background: transparent;
    border: none;
}}

QLabel#Title {{
    font-size: 34px;
    font-weight: 700;
}}

QLabel#Subtitle {{
    font-size: 12px;
    color: {TEXT_DIM};
    letter-spacing: 2px;
}}

QLabel#Status {{
    font-size: 15px;
    color: {PRIMARY};
    font-weight: 600;
}}

QLabel#Section {{
    color: #BFE6FF;
    font-size: 19px;
    font-weight: 500;
}}

QLabel#Small {{
    color: {TEXT_DIM};
    font-size: 13px;
}}

QPushButton {{
    background: transparent;
    border: 1px solid transparent;
    border-radius: 10px;
    padding: 8px;
    color: {TEXT};
    font-size: 14px;
}}

QPushButton:hover {{
    border: 1px solid {PRIMARY};
    background: {HOVER};
    color: {PRIMARY};
}}

QPushButton:pressed {{
    background: {PRIMARY};
    color: {WINDOW_BACKGROUND};
}}

QSlider::groove:horizontal {{
    height: 5px;
    background: #1B2538;
    border-radius: 3px;
}}

QSlider::handle:horizontal {{
    background: {PRIMARY};
    width: 16px;
    height: 16px;
    margin: -6px 0;
    border-radius: 8px;
}}

QSlider::sub-page:horizontal {{
    background: {PRIMARY};
    border-radius: 3px;
}}
"""