import asyncio
from bleak import BleakClient
from config import ADDRESS, CHARACTERISTIC


def checksum(data: bytes) -> int:
    value = 0
    for b in data:
        value ^= b
    return value & 0xFF


def packet(cmd: int, payload: list[int]) -> bytes:
    frame = bytes([0x33, cmd]) + bytes(payload)
    frame += bytes([0] * (19 - len(frame)))
    return frame + bytes([checksum(frame)])


async def main():
    p = packet(0x05, [0x02, 0, 255, 0, 0xFF])

    print("Sending:")
    print(p.hex(" "))

    async with BleakClient(ADDRESS) as client:
        await client.write_gatt_char(
            CHARACTERISTIC,
            p,
            response=True
        )

        await asyncio.sleep(1)


if __name__ == "__main__":
    asyncio.run(main())