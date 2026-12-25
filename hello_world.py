import thumby
import random

class Texture:
    def __init__(self, width, height, array):
        self.bytes = bytearray(array)
        self.width = width
        self.height = height

textures = {
    "critter": Texture(24, 24, [0,128,192,224,248,252,126,191,63,48,176,240,240,240,112,176,63,63,190,248,240,224,192,0,
           30,63,127,127,255,254,255,255,248,248,223,235,243,234,223,255,248,248,255,255,255,127,63,15,
           0,24,28,30,206,255,255,255,127,31,31,31,63,63,31,31,63,255,255,255,254,220,28,24])
}

class Vector:
    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    def at(self, x: float, y: float):
        self.x = x
        self.y = y
        return self

class GameObject(Vector):
    def __init__(self):
        super().__init__(0, 0)
        game_objects.append(self)
        self._tickCallbacks = []
        
    def step(self, callback):
        self._tickCallbacks.append(callback)
        return self

    def destroy(self):
        game_objects.remove(self)
    
    def tick(self):
        for callback in self._tickCallbacks:
            callback(self)

    def render(self):
        return

class Sprite(GameObject):
    def __init__(self, texture: Texture):
        super().__init__()
        self.texture = texture
        self._thumbySprite = thumby.Sprite(texture.width, texture.height, texture.bytes)
    
    def render(self):
        self._thumbySprite.x = round(self.x)
        self._thumbySprite.y = round(self.y)
        thumby.display.drawSprite(self._thumbySprite)

game_objects: list[GameObject] = []

def step_jiggle(obj: GameObject):
    obj.x += -1 + random.random() * 2
    obj.y += -1 + random.random() * 2

# Set the FPS (without this call, the default fps is 30)
thumby.display.setFPS(60)

Sprite(textures["critter"]).step(step_jiggle).at(0, 0)
Sprite(textures["critter"]).step(step_jiggle).at(48, 0)
Sprite(textures["critter"]).step(step_jiggle).at(24, 25)

while(1):
    thumby.display.fill(0)

    for game_object in game_objects:
        game_object.tick()

    for game_object in game_objects:
        game_object.render()
    
    thumby.display.update()
