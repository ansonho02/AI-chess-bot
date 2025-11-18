class Board:
    def __init__(self):
        self.grid = [[2, 0, 0, 0, 7, 0, 0, 3, 4],
                     [0, 8, 0, 2, 0, 0, 0, 7, 1],
                     [0, 7, 0, 3, 0, 0, 0, 0, 6],
                     [0, 2, 1, 8, 6, 9, 3, 0, 0],
                     [0, 0, 0, 5, 0, 0, 0, 0, 2],
                     [0, 0, 5, 4, 2, 7, 1, 0, 8],
                     [0, 0, 0, 7, 0, 0, 0, 0, 0],
                     [0, 9, 0, 6, 0, 0, 0, 1, 0],
                     [0, 5, 0, 0, 4, 0, 0, 8, 0],
                     ]


    def is_valid(self, row, col, num):

        for x in range(9):
            if self.grid[row][x] == num:
                return False

        for x in range(9):
            if self.grid[x][col] == num:
                return False

        initial_row = row - row % 3
        initial_col = col - col % 3
        for i in range(3):
            for j in range(3):
                if self.grid[i+initial_row][j+initial_col] == num:
                    return False
        return True


def rec(board):

    for i in range(9):
        for j in range(9):
            if board.grid[i][j] == 0:
                for num in range(1, 10):
                    if board.is_valid(i, j, num):
                        board.grid[i][j] = num
                        if rec(board):
                            return True
                        board.grid[i][j] = 0
                return False
    return True

def print_board(board):

    for i in range(0, 9, 1):
        row = []
        for j in range(0, 9, 1):
            row.append(int(board.grid[i][j]))
        print(row)

def game():
    board = Board()
    print_board(board)
    print("-----------")

    if rec(board):
        print_board(board)
    else:
        print("No solution.")

if __name__ == "__main__":
    game()

    # possible_moves = board.get_moves()
    # all_results = []
    #
    # for move in possible_moves:
    #     board.grid[move[0]][move[1]] = turn
    #
    #     if check_solved(board):
    #         return True, moves_done + 1, move
    #
    #     next_turn = board.zero()
    #     solvable, total_moves, best_next_move = rec(board, next_turn, moves_done + 1)
    #     all_results.append((solvable, total_moves, move))
    #
    #     board.grid[move[0]][move[1]] = 0
    #
    #     best_result = None
    #
    #     for result in all_results:
    #         if best_result is None:
    #             best_result = result
    #         else:
    #             (best_res_solvable, best_res_total_moves, best_res_move) = best_result
    #             (solvable, total_moves, move) = result
    #             if solvable and not best_res_solvable:
    #                 best_result = result
    #             elif solvable and best_res_solvable:
    #                 if total_moves < best_res_total_moves:
    #                     best_result = result
    #
    #     best_res_solvable, best_res_total_moves, best_res_move = best_result
    #     return best_res_solvable, best_res_total_moves, best_res_move

# valid_position = False
# while not valid_position:
#     row = int(input("Which row do you what to change "))
#     column = int(input("Which column do you what to change "))
#     if (1 <= row <= 9) and (1 <= column <= 9):
#         row -= 1
#         column -= 1
#         current_position = (row,column)
#
#         if board.grid[current_position[0]][current_position[1]] == 0:
#             valid_position = True
#         else:
#             print("There is a number in this square")
#
#     else:
#         print("You must input a square on the board.")
#
# change = int(input("What number do you want to change it to? "))
#
# if change:
#     board.grid[current_position[0]][current_position[1]] = change