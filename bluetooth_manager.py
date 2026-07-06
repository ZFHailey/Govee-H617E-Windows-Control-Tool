from PySide6.QtCore import QObject, Signal, Slot
import asyncio
import threading
import traceback

from bluetooth import GoveeController


class BluetoothManager(QObject):
    statusChanged = Signal(str)

    def __init__(self):
        super().__init__()
        self.controller = GoveeController()
        self.loop = asyncio.new_event_loop()

        threading.Thread(target=self._run_loop, daemon=True).start()

    def _run_loop(self):
        asyncio.set_event_loop(self.loop)
        self.loop.run_forever()

    def run(self, coro):
        asyncio.run_coroutine_threadsafe(coro, self.loop)

    @Slot()
    def turnOn(self):
        print("QML called turnOn")
        self.statusChanged.emit("● Working")

        async def task():
            try:
                await self.controller.turn_on()
                self.statusChanged.emit("● Connected")
            except Exception:
                traceback.print_exc()
                self.statusChanged.emit("● Failed")

        self.run(task())

    @Slot()
    def turnOff(self):
        print("QML called turnOff")
        self.statusChanged.emit("● Working")

        async def task():
            try:
                await self.controller.turn_off()
                self.statusChanged.emit("● Connected")
            except Exception:
                traceback.print_exc()
                self.statusChanged.emit("● Failed")

        self.run(task())

    @Slot(int)
    def setBrightness(self, value):
        print(f"QML called setBrightness: {value}")

        async def task():
            try:
                await self.controller.set_brightness(value)
                self.statusChanged.emit("● Connected")
            except Exception:
                traceback.print_exc()
                self.statusChanged.emit("● Failed")

        self.run(task())

    @Slot(int)
    def setScene(self, scene_code):
        print(f"QML called setScene: {scene_code}")
        self.statusChanged.emit("● Working")

        async def task():
            try:
                await self.controller.set_scene(scene_code)
                self.statusChanged.emit("● Connected")
            except Exception:
                traceback.print_exc()
                self.statusChanged.emit("● Failed")

        self.run(task())

    @Slot(int, int, int)
    def setColor(self, r, g, b):
        print(f"QML called setColor: r={r}, g={g}, b={b}")
        self.statusChanged.emit("● Setting color")

        async def task():
            try:
                await self.controller.set_color(r, g, b)
                print("Color sent successfully.")
                self.statusChanged.emit("● Connected")
            except Exception:
                traceback.print_exc()
                self.statusChanged.emit("● Failed")

        self.run(task())