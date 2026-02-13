from socket import *
from xo import Game

class Player:
    def __init__(self, name, socket):
        self.name = name
        self.socket = socket

    def getName(self):
        return self.name
    
    def getSocket(self):
        return self.socket
    
class GameLobby: # waiting room for other players. Once there are two players, starts game
    pass

class GameInfo: # Info about a game
    def __init__(self, game : Game, player1 : Player, player2 : Player, id, password):
        self.game = game
        self.player1 = player1
        self.player2 = player2
        self.id = id
        self.password = password

class GameManager: # manages all games
    def __init__(self):
        self.games = []
    
    def createGame(self, player1 : Player, player2 : Player, id, password):
        game = Game()
        gameInfo = GameInfo(game, player1, player2, id, password)
        self.games.append(gameInfo)
    
    def getGame(self, id):
        for game in self.games:
            if game.id == id:
                return game
        return None
    
    


serverPort = 12000
serverSocket = socket(AF_INET,SOCK_STREAM)
serverSocket.bind(('',serverPort))
serverSocket.listen(1)
print('The server is ready to receive')
connectionSocket, addr = serverSocket.accept()
while True:
    
    print(connectionSocket)
    print('Connected by', addr)
    sentence = connectionSocket.recv(1024).decode()
    capitalizedSentence = sentence.upper()
    connectionSocket.send(capitalizedSentence.encode())