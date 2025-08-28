grid = ["_", "_", "_", "_", "_", "_", " ", " ", " "]
is_game = True
player = 1
def print_grid():
    to_print = ""
    for num in range(0,9):
        if num in [2,5,8]:
            to_print += f"{grid[num]}\n"
        else:
            to_print += f"{grid[num]}|"
    print(to_print)

def check_for_winner():
    blanks = " _"
    WIN_CONDITIONS = [
    # Horizontal wins
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    # Vertical wins
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    # Diagonal wins
    (0, 4, 8), (2, 4, 6)
    ]
    for condition in WIN_CONDITIONS:
        a, b, c = condition
        if grid[a] == grid[b] == grid[c] and grid[a] not in blanks and grid[b] not in blanks and grid[c] not in blanks:
            global is_game
            is_game = False
            print(f"{grid[a]} wins!")
            
    return None

while is_game:
    try: 
        move = input("Pick a cell (1-9): ")
        move = int(move) - 1
    except Exception as e:
        print(f"{e}")
    else:
        if move > 10:
            print("Pick a number from 1-9.")
        else:
            grid[move] = "X" if player == 1 else "O"
            player = player ^ 1
            print_grid()
            check_for_winner()
    finally:
        if " " not in grid and "_" not in grid:
            is_game = False
            print("It was a tie.")

