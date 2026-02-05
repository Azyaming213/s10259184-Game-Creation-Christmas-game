map = [[' ', 'T', ' ', ' ', ' '],
              [' ', ' ', ' ', ' ', ' '],
              [' ', ' ', ' ', ' ', ' '],
              [' ', ' ', ' ', ' ', ' ']]

def frame():
    print("+---+---+---+---+---+")

def draw_line(line_coord):
    line_str = ""
    for position in line_coord:
        if position == 'T':
            line_str += "| T "
        else:
            line_str += "|   "
    line_str += "|\n"
    print(line_str, end="")
    frame()

def calculate_size(data):
    return len(data)

def find_T_position(board):
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] == 'T':
                return i, j

def move_T(board, direction):
    x, y = find_T_position(board)
    if direction == 'w' and x > 0:
        board[x][y] = ' '
        board[x-1][y] = 'T'
    elif direction == 's' and x < len(board) - 1:
        board[x][y] = ' '
        board[x+1][y] = 'T'
    elif direction == 'a' and y > 0:
        board[x][y] = ' '
        board[x][y-1] = 'T'
    elif direction == 'd' and y < len(board[0]) - 1:
        board[x][y] = ' '
        board[x][y+1] = 'T'
    else:
        print("Sorry, you are not allowed to move that way")

frame()
for line in map:
    draw_line(line)
while True:
    direction = input("Enter your direction or Q to quit: ").lower()
    if direction == 'q':
        print("Bye-bye!")
        break
    move_T(map, direction)
    frame()
    for line in map:
        draw_line(line)

