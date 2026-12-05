from ursina import *

class Player(Entity):
    def __init__(self):
        super().__init__()
        self.anim_id = 0
        self.enabled = False
        self.scale = (1.2, 1.3)
        self.position = (-3.5, -0.75, 0)
        self.model = "quad"
        self.texture = r"assets\knight\idle.png"

        self.health = 10
        self.charge = 0
        self.status = "idle"

        self.idle = r"assets\knight\idle.png"
        self.defend = r"assets\knight\defend.png"
        self.attack = [
            r"assets\knight\attack\sprite_0.png",
            r"assets\knight\attack\sprite_1.png",
            r"assets\knight\attack\sprite_2.png",
            r"assets\knight\attack\sprite_3.png",
            r"assets\knight\attack\sprite_4.png"
        ]
        self.dead = [
            r"assets\knight\dead\sprite_0.png",
            r"assets\knight\dead\sprite_1.png",
            r"assets\knight\dead\sprite_2.png",
            r"assets\knight\dead\sprite_3.png",
            r"assets\knight\dead\sprite_4.png",
            r"assets\knight\dead\sprite_5.png",
            r"assets\knight\dead\sprite_6.png",
        ]
        self.special = [
            r"assets\knight\special\sprite_0.png",
            r"assets\knight\special\sprite_1.png",
            r"assets\knight\special\sprite_2.png",
            r"assets\knight\special\sprite_3.png",
        ]
        self.run = [
            r"assets\knight\run\sprite_0.png",
            r"assets\knight\run\sprite_1.png",
            r"assets\knight\run\sprite_2.png",
            r"assets\knight\run\sprite_3.png",
            r"assets\knight\run\sprite_4.png",
            r"assets\knight\run\sprite_5.png",
            r"assets\knight\run\sprite_6.png",
        ]
    
    def _begin_or_validate_anim(self, anim_id):
        if anim_id is None:
            self.anim_id += 1
            anim_id = self.anim_id
        if not self.enabled or anim_id != self.anim_id:
            return None
        return anim_id

    def on_disable(self):
        self.anim_id += 1

    def animate_attack(self, idx=0, anim_id=None):
        anim_id = self._begin_or_validate_anim(anim_id)
        if anim_id is None:
            return

        self.status = "attack"
        if idx >= len(self.attack):
            self.status = "idle"
            return

        self.texture = self.attack[idx]    
        invoke(Func(self.animate_attack, idx+1, anim_id), delay=0.1)
    
    def animate_dead(self, idx=0, anim_id=None):
        anim_id = self._begin_or_validate_anim(anim_id)
        if anim_id is None:
            return

        self.status = "dead"
        if idx >= len(self.dead):
            return
        
        self.texture = self.dead[idx]
        invoke(Func(self.animate_dead, idx+1, anim_id), delay=0.1)
    
    def animate_special(self, idx=0, anim_id=None):
        anim_id = self._begin_or_validate_anim(anim_id)
        if anim_id is None:
            return

        self.status = "special"
        if idx >= len(self.special):
            self.status = "idle"
            return

        self.texture = self.special[idx]
        invoke(Func(self.animate_special, idx+1, anim_id), delay=0.1)
    
    def animate_defend(self, continue_=True, anim_id=None):
        anim_id = self._begin_or_validate_anim(anim_id)
        if anim_id is None:
            return

        self.status = "defend"
        if continue_ == False:
            self.status = "idle"
            return
        
        self.texture = self.defend
        invoke(Func(self.animate_defend, not continue_, anim_id), delay=1)
    
    def animate_run(self, idx=0, anim_id=None):
        anim_id = self._begin_or_validate_anim(anim_id)
        if anim_id is None:
            return

        self.status = "run"
        if self.x >= -1:
            self.status = "idle"
            return
        
        self.x += 0.2
        self.texture = self.run[idx]
        idx = (idx + 1) % len(self.run)
        invoke(Func(self.animate_run, idx, anim_id), delay=0.075)

    def animate_run1(self, idx=0, on_complete=None, anim_id=None):
        anim_id = self._begin_or_validate_anim(anim_id)
        if anim_id is None:
            return

        self.status = "run"
        if self.x >= 3.5:
            self.status = "idle"
            if on_complete:
                on_complete()
            return

        self.x += 0.2
        self.texture = self.run[idx]
        idx = (idx + 1) % len(self.run)
        invoke(Func(self.animate_run1, idx, on_complete, anim_id), delay=0.075)

    def animate(self):
        if self.status == "idle":
            self.texture = self.idle
        
    def update(self):
        self.animate()

    def reset_state(self):
        self.anim_id += 1
        self.health = 10
        self.charge = 0
        self.status = "idle"
        self.enabled = True
        self.position = (-3.5, -0.75, 0)
        self.animate_run()