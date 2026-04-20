# 12-m
class Light:
    def __init__(self, state):
        self.stste = state

    def status(self):
        if self.stste == True:
            print("Chiroq yoniq")
        else:
            print("Chiroq ochiq")


l1 = Light(True)
l1.status()

l2 = Light(False)
l2.status()
