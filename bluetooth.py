import asyncio
from bleak import BleakClient
from config import ADDRESS, CHARACTERISTIC


class GoveeController:
    def __init__(self):
        self.address = ADDRESS
        self.char_uuid = CHARACTERISTIC
        self.client = None
        self.char = None
        self.use_response = True

    @property
    def is_connected(self):
        return self.client is not None and self.client.is_connected

    def _checksum(self, data: bytes) -> int:
        value = 0
        for byte in data:
            value ^= byte
        return value & 0xFF

    def _single_packet(self, cmd: int, payload: list[int]) -> bytes:
        frame = bytes([0x33, cmd & 0xFF]) + bytes(payload)
        frame += bytes([0] * (19 - len(frame)))
        return frame + bytes([self._checksum(frame)])

    def _scene_packet(self, scene_code: int) -> bytes:
        lo = scene_code & 0xFF
        hi = (scene_code >> 8) & 0xFF
        return self._single_packet(0x05, [0x04, lo, hi])

    async def connect(self):
        if self.is_connected and self.char is not None:
            return

        self.client = BleakClient(self.address)
        await self.client.connect()

        self.char = self.client.services.get_characteristic(self.char_uuid)

        if self.char is None:
            raise RuntimeError(f"Could not find characteristic {self.char_uuid}")

        props = set(self.char.properties or [])
        self.use_response = "write" in props

        print("Connected.")
        print("Characteristic:", self.char.uuid)
        print("Properties:", props)
        print("Using response:", self.use_response)

    async def disconnect(self):
        if self.client is not None and self.client.is_connected:
            await self.client.disconnect()

        self.client = None
        self.char = None

    async def _write(self, packet: bytes):
        if not self.is_connected or self.char is None:
            await self.connect()

        print("Sending:", packet.hex(" "))

        await self.client.write_gatt_char(
            self.char,
            packet,
            response=self.use_response
        )

        await asyncio.sleep(0.08)

    async def turn_on(self):
        await self._write(self._single_packet(0x01, [0x01]))

    async def turn_off(self):
        await self._write(self._single_packet(0x01, [0x00]))

    async def set_scene(self, scene_code: int):
        await self._write(self._scene_packet(scene_code))

    async def set_brightness(self, brightness: int):
        brightness = max(1, min(100, brightness))
        await self._write(self._single_packet(0x04, [brightness]))

    async def set_color(self, r: int, g: int, b: int):
        r = max(0, min(255, r))
        g = max(0, min(255, g))
        b = max(0, min(255, b))

        # H617A/H617E-style segmented RGB packet
        packet = self._single_packet(
            0x05,
            [
                0x15,
                0x01,
                r,
                g,
                b,
                0x00,
                0x00,
                0x00,
                0x00,
                0x00,
                0xFF,
                0x7F,
            ]
        )

        await self._write(packet)