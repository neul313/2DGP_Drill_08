from pico2d import load_image

from DRILL_08.state_machine import StateMachine


class Idle:
    def __init__(self,boy):
        self.boy = boy

    #상태에 머무르는 동안 계속 수행하는 작업
    def do(self):
        #소년에 대한 객체를 알아야한다.
        self.boy.frame = (self.boy.frame + 1) % 8

    def enter(self):
        pass
    #주의. 파이썬 내장함수와 이름이 같음.
    def exit(self):
        pass

    def draw(self):
        self.boy.image.clip_draw(self.boy.frame * 100,
                                 self.boy.action * 100
                                 ,100,100,
                                 self.boy.x, self.boy.y)


class Boy:
    def __init__(self):
        self.x, self.y = 400, 90
        self.frame = 0
        self.action = 3
        self.image = load_image('animation_sheet.png')

        self.IDLE = Idle(self)
        self.state_machine = StateMachine(self.IDLE)

    def update(self):
        #self.frame = (self.frame + 1) % 8
        self.state_machine.update()

    def handle_event(self, event):
        pass

    def draw(self):
        #self.image.clip_draw(self.frame * 100, self.action * 100, 100, 100, self.x, self.y)
        self.state_machine.draw()