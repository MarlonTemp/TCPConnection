class Game:
    def __init__(self):
        self.board = [' ' for i in range(9)]
        self.xTurn = True
    
    def setSquare(self, square):
        if self.board[square] != ' ':
            return False
        if self.xTurn:
            self.board[square] = 'X'
        else:
            self.board[square] = 'O'
        self.xTurn = not self.xTurn
        return True
    
    def stringBoard(self):
        return (f"{self.board[0]} | {self.board[1]} | {self.board[2]}\n=========\n{self.board[3]} | {self.board[4]} | {self.board[5]}\n=========\n{self.board[6]} | {self.board[7]} | {self.board[8]}")
    
    def checkWin(self):
        if self.board[0] == self.board[4] == self.board[8] != ' ':
            return self.board[0]
        if self.board[2] == self.board[4] == self.board[6] != ' ':
            return self.board[2]
        for i in range(3):
            if self.board[i] == self.board[i+3] == self.board[i+6] != ' ':
                return self.board[i]
        for i in range(3):
            if self.board[i*3] == self.board[i*3+1] == self.board[i*3+2] != ' ':
                return self.board[i*3]
            
    def checkTie(self):
        for i in range(9):
            if self.board[i] == ' ':
                return False
        return True
    
    def getTurn(self):
        if self.xTurn:
            return 'X'
        else:
            return 'O'