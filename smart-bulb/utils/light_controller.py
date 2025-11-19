import asyncio
from pywizlight import wizlight, PilotBuilder
from pywizlight.exceptions import WizLightConnectionError

class LightController:
    def __init__(self, light_ip):
        self.light = wizlight(light_ip)
        self.light.TIMEOUT = 5
    
    async def set_green(self):
        try:
            await self.light.turn_on(PilotBuilder(rgb=(0, 255, 0)))
        except WizLightConnectionError:
            raise
    
    async def set_yellow(self):
        try:
            await self.light.turn_on(PilotBuilder(rgb=(255, 255, 0)))
        except WizLightConnectionError:
            raise
    
    async def set_red(self):
        try:
            await self.light.turn_on(PilotBuilder(rgb=(255, 0, 0)))
        except WizLightConnectionError:
            raise
    
    async def turn_off(self):
        try:
            await self.light.turn_off()
        except WizLightConnectionError:
            raise
    
    async def blink_red(self, duration_seconds):
        iterations = int(duration_seconds / 2)
        for _ in range(iterations):
            try:
                await self.light.turn_on(PilotBuilder(rgb=(255, 0, 0)))
                await asyncio.sleep(0.5)
                await self.light.turn_off()
                await asyncio.sleep(0.5)
            except WizLightConnectionError:
                raise
