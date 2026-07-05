import asyncio
import sys

from bluetooth import GoveeController
from config import SCENE_AMBIENT, SCENE_RGB, SCENE_FLASH, SCENE_DROP


SCENES = {
    "ambient": SCENE_AMBIENT,
    "rgb": SCENE_RGB,
    "flash": SCENE_FLASH,
    "drop": SCENE_DROP,
}


async def main():
    if len(sys.argv) < 2:
        print("No command given.")
        return

    command = sys.argv[1]
    controller = GoveeController()

    await controller.connect()

    if command == "on":
        await controller.turn_on()
    elif command == "off":
        await controller.turn_off()
    elif command == "brightness":
        value = int(sys.argv[2])
        await controller.set_brightness(value)
    elif command in SCENES:
        await controller.set_scene(SCENES[command])
    else:
        print(f"Unknown command: {command}")

    await controller.disconnect()


if __name__ == "__main__":
    asyncio.run(main())