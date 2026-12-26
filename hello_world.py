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
           0,24,28,30,206,255,255,255,127,31,31,31,63,63,31,31,63,255,255,255,254,220,28,24]),
    "landscape": Texture(72, 40, [128,128,128,128,128,128,128,0,0,0,0,0,0,0,128,128,128,128,128,128,128,128,128,128,128,128,0,0,0,0,0,0,0,0,0,0,0,0,0,254,1,0,0,0,0,0,0,0,0,0,0,112,112,120,255,120,124,124,124,126,254,254,254,254,254,254,254,254,254,254,252,252,
           255,255,255,255,255,255,255,255,255,255,255,127,127,127,63,63,31,31,15,15,15,7,3,3,3,3,0,0,0,0,0,0,0,0,0,0,0,0,0,0,3,4,4,8,8,8,8,8,8,8,4,4,2,1,0,0,0,0,0,0,0,0,1,3,3,3,7,7,7,7,7,7,
           3,3,3,3,3,3,3,3,1,1,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
           224,224,224,224,224,224,224,224,224,224,224,192,192,192,192,192,192,128,128,128,128,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,
           255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,254,254,254,254,254,254,254,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,254,254,254,254,254,254,254,254,254,254,252,252,252,252,252,252,252]),
    "nsfw": Texture(72, 40, [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,128,128,192,192,128,0,0,0,0,0,0,128,224,124,191,95,47,31,7,199,255,255,159,159,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,127,191,127,175,95,
           0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,192,240,253,254,249,247,111,31,0,128,92,46,23,43,21,138,197,226,241,248,252,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,127,191,95,191,84,172,87,171,85,170,85,42,21,10,5,
           0,0,0,0,0,0,0,0,0,0,0,128,224,240,240,248,0,0,255,255,255,255,255,255,7,0,240,248,252,252,254,254,255,255,255,255,255,255,255,255,255,243,243,255,255,255,255,255,255,255,255,127,191,87,171,85,170,85,42,21,10,21,10,5,2,0,0,0,0,0,0,0,
           192,224,224,240,248,248,252,252,254,255,240,143,127,254,217,215,183,172,99,31,191,255,127,255,188,240,97,3,15,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,127,191,95,171,85,170,85,42,5,2,1,0,0,0,0,0,0,0,0,0,0,0,0,128,64,168,84,
           255,255,255,255,255,255,255,255,255,255,255,255,255,254,241,203,171,183,19,60,42,63,149,191,202,223,253,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,213,170,69,10,21,10,21,10,1,0,0,0,0,0,0,0,0,0,0,128,64,160,84,170,85,170,85,170,85]),
    "nsfw1": Texture(72, 40, [229,194,197,202,197,138,149,10,21,42,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,42,21,10,149,138,
           255,31,7,7,7,15,63,63,63,62,60,60,56,16,129,130,149,138,149,138,149,10,21,42,21,42,21,42,85,42,85,170,85,42,21,42,21,138,133,202,197,202,197,138,5,42,21,42,21,42,21,42,21,42,85,42,85,170,85,42,5,130,225,242,241,248,252,124,254,255,255,255,
           191,188,124,124,252,250,6,254,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,255,131,124,254,254,252,252,252,252,112,0,7,31,159,31,31,31,111,115,125,254,255,255,255,255,255,255,255,254,254,254,254,252,252,252,248,249,241,243,227,225,64,128,194,255,255,255,31,
           159,159,31,30,142,206,207,71,103,231,231,231,35,3,3,163,83,161,81,169,81,169,81,169,81,169,80,169,80,168,84,168,84,168,84,170,85,170,85,170,84,170,84,168,84,168,80,169,81,169,81,163,83,163,3,7,7,207,143,159,31,63,63,127,127,240,143,191,191,191,191,192,
           15,135,64,160,67,163,65,168,80,160,83,160,80,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,85,170,84,168,65,131,79,143,14,14,132,192,241,255,255,255,255,255]),
    "cherry": Texture(24, 24, [0,0,0,0,0,0,0,0,0,192,32,16,12,4,28,230,14,10,10,14,4,0,0,0,
           0,0,240,168,124,124,172,254,235,80,0,0,0,0,128,195,252,208,192,192,192,0,0,0,
           0,0,1,1,3,5,3,7,2,1,0,0,0,31,63,90,55,119,58,95,63,29,10,0]),
    "fail": Texture(24, 24, [0,0,48,120,252,252,248,240,224,192,128,0,0,128,192,224,240,248,252,252,120,48,0,0,
           0,0,0,0,0,129,195,231,255,255,255,255,255,255,255,255,231,195,129,0,0,0,0,0,
           0,0,4,10,21,43,21,11,5,3,1,0,0,1,1,3,5,11,21,43,20,8,0,0])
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
        self.visible = True
        
    def step(self, callback):
        self._tickCallbacks.append(callback)
        return self

    def destroy(self):
        game_objects.remove(self)
    
    def tick(self):
        for callback in self._tickCallbacks:
            callback(self)

    def invisible(self):
        self.visible = False
        return self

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

note_freqs = [261.63, 329.63, 440.00]
reel_speeds = [0, 0, 0]

def mk_step_reel(index: int):
    def step_reel(obj: GameObject):
        previous_y = obj.y
        obj.y += reel_speeds[index]

        if (previous_y <= 8 and obj.y > 8):
            thumby.audio.play(round(note_freqs[index]), 100)

        if (obj.y >= 40):
            obj.y -= 72
        elif (obj.y < -32):
            obj.y += 72
    return step_reel

reel_objs = [
    [
        Sprite(textures["cherry"]).step(mk_step_reel(0)).at(0, 8),
        Sprite(textures["fail"]).step(mk_step_reel(0)).at(0, -32),
    ],
    [
        Sprite(textures["cherry"]).step(mk_step_reel(1)).at(24, -32),
        Sprite(textures["fail"]).step(mk_step_reel(1)).at(24, 8),
    ],
    [
        Sprite(textures["cherry"]).step(mk_step_reel(2)).at(48, 8),
        Sprite(textures["fail"]).step(mk_step_reel(2)).at(48, -32),
    ],
]

win_obj0 = Sprite(textures["nsfw"]).invisible()
win_obj1 = Sprite(textures["nsfw1"]).invisible()

# "idle" | "run" | "stop" | "analysis" | "win"
phase = "idle"
phase_timer = -1
shown_textures: list[Texture] = [None, None, None]
matched_texture: Texture | None = None

while(1):
    phase_timer -= 1
    if (phase == "idle" and thumby.inputJustPressed()):
        phase = "run"
        
        for i in range(len(reel_speeds)):
            reel_speeds[i] = 1 + random.random() * 4

        phase_timer = 60 + random.random() * 60
    elif (phase == "run" and phase_timer <= 0):
        phase = "stop"
    elif (phase == "stop"):
        stopped_count = 0
        for i in range(len(reel_speeds)):
            if (reel_speeds[i] <= 0):
                stopped_count += 1 
                continue
            if (reel_speeds[i] < 1):
                for obj in reel_objs[i]:
                    if abs(obj.y - 8) < 1:
                        shown_textures[i] = obj.texture
                        reel_speeds[i] = 0
                        break
            if reel_speeds[i] != 0:
                reel_speeds[i] = max(0.9, reel_speeds[i] - 0.3)
        if stopped_count == 3:
            phase = "analysis"
    elif (phase == "analysis"):
        matched_texture = shown_textures[0]
        for i in range(len(shown_textures)):
            if shown_textures[i] != matched_texture:
                matched_texture = None

        if matched_texture is None:
            phase = "idle"
        else:
            phase = "win"
            phase_timer = 70
    elif (phase == "win"):
        if (phase_timer <= 0):
            win_obj0.visible = False
            win_obj1.visible = False
            phase = "idle"
        elif (phase_timer <= 60):
            win_obj0.visible = matched_texture == textures["cherry"]
            win_obj1.visible = matched_texture == textures["fail"]


    thumby.display.fill(0)

    for game_object in game_objects:
        game_object.tick()

    for game_object in game_objects:
        if game_object.visible:
            game_object.render()
    
    thumby.display.update()
