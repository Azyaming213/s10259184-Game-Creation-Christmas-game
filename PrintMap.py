

map =        [[' ', 'T', ' ', ' ', ' '],
              [' ', ' ', ' ', ' ', ' '],
              [' ', ' ', ' ', ' ', ' '],
              [' ', ' ', ' ', ' ', ' ']]

def frame():
    print("+---+---+---+---+---+")

def draw_line(line_coord):
    line_str = ""
    for cell in line_coord:
        if cell == 'T':
            line_str += "| T "
        else:
            line_str += "|   "
    line_str += "|\n"
    print(line_str, end="")
    frame()

def calculate_size(data):
    return len(data)

frame()
for line in map:
    draw_line(line)