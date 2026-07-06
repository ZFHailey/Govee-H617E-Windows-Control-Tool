import sys
from pathlib import Path

from PySide6.QtCore import QUrl
from PySide6.QtGui import QGuiApplication
from PySide6.QtQml import QQmlApplicationEngine

from bluetooth_manager import BluetoothManager


def main():
    app = QGuiApplication(sys.argv)

    engine = QQmlApplicationEngine()
    bluetooth = BluetoothManager()

    engine.rootContext().setContextProperty("bluetooth", bluetooth)

    qml_file = Path(__file__).parent / "qml" / "Main.qml"
    engine.load(QUrl.fromLocalFile(str(qml_file)))

    if not engine.rootObjects():
        sys.exit(-1)

    sys.exit(app.exec())


if __name__ == "__main__":
    main()