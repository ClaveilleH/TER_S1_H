class Agent:
    def __init__(self, index=0):
        self.index = index

    def getAction(self, state):
        raise NotImplementedError
       

