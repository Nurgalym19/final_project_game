class GameEntity:
    def __init__(self, name):
        self.name = name


class Player(GameEntity):
    def __init__(self, name, symbol):
        super().__init__(name)
        self.symbol = symbol