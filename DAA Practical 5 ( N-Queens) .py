def isSafe(board,row,col,n):

    for i in range(row):
        if board[i][col]==1:
            return False
        
    i,j=row,col
    while i>=0 and j>=0:
        if board[i][j]==1:
            return False
        i-=1
        j-=1
    
    i,j=row,col
    while i>=0 and j<n:
        if board[i][j]==1:
            return False
        i-=1
        j+=1
    
    return True


def Nqueen(board,row,n):
    if row==n:
        return True

    
    for col in range(n):
        if(isSafe(board,row,col,n)):
            board[row][col]=1

            if Nqueen(board,row+1,n):
                return True
            
            board[row][col]=0
    

def printBoard(board, n):
    for i in range(n):
        for j in range(n):
            if board[i][j] == 1:
                print("Q", end=" ")
            else:
                print(".", end=" ")
        print()
n=4
board=[[ 0 for _ in range(n)] for _ in range(n)]

if(Nqueen(board,0,n)):
    printBoard(board,n)