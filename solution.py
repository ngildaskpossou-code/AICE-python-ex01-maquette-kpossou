def solution(board):
    n = len(board)
    f_total = sum([sum(i) for i in board])*6
    f_acc = 0

    #COMPTAGE SUR LES LIGNES
    for i in range(n):
        for j in range(len(board[i])-1):
            f_acc += min(board[i][j], board[i][j+1])

    #COMPTAGE SUR LES COLONES 
    for i in range(n-1):
        for j in range(len(board[i])):
            f_acc += min(board[i][j], board[i+1][j])

    #COMPTAGE SUR LES HAUTEURS
    for i in range(n):
        for j in range(len(board[i])):
            f_acc += max(0, board[i][j])

    f_libre = f_total - f_acc*2

    return f_libre
