import asyncio
from bleak import BleakClient
from config import ADDRESS, CHARACTERISTIC


class GoveeController:
    def __init__(self):
        self.address = ADDRESS
        self.char = CHARACTERISTIC
        self.client = None

    @property
    def is_connected(self) -> bool:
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
        if self.is_connected:
            return

        self.client = BleakClient(self.address)
        await self.client.connect()

    async def disconnect(self):
        if self.client is not None and self.client.is_connected:
            await self.client.disconnect()

        self.client = None

    async def turn_on(self):
        if not self.is_connected:
            await self.connect()

        packet = self._single_packet(0x01, [0x01])
        await self.client.write_gatt_char(self.char, packet, response=True)
        await asyncio.sleep(0.3)

    async def turn_off(self):
        if not self.is_connected:
            await self.connect()

        packet = self._single_packet(0x01, [0x00])
        await self.client.write_gatt_char(self.char, packet, response=True)
        await asyncio.sleep(0.3)

    async def set_scene(self, scene_code: int):
        if not self.is_connected:
            await self.connect()

        packet = self._scene_packet(scene_code)
        await self.client.write_gatt_char(self.char, packet, response=True)
        await asyncio.sleep(0.3)

    async def set_brightness(self, brightness: int):
        if not self.is_connected:
            await self.connect()

        brightness = max(1, min(100, brightness))
        packet = self._single_packet(0x04, [brightness])
        await self.client.write_gatt_char(self.char, packet, response=True)
        await asyncio.sleep(0.3)