# Pass this function a list of lists, and it will
# print it such that it looks like the grids in
# the exercise instructions.
def print_board(board):
    for i in range(len(board)):
        
        # This line uses some Python you haven't
        # learned yet. You'll learn about this
        # part in a future lesson:
        #
        # [str(x) for x in board[i]]
        print(" ".join([str(x) for x in board[i]]))

# Your code here...

board = []

for i in range(8):
    board.append([0] * 8)
    
    for j in range(8):
        if i % 2 == 0:
            if j % 2 == 0:
                board[i][j] = 1
            
            else:
                board[i][j] = 0
        
        else:
            if j % 2 == 0:
                board[i][j] = 0
            
            else:
                board[i][j] = 1
    
    if i > 2 and i < 5:
        board[i] = [0] * 8
        
print_board(board)