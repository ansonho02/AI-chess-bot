from typing import Tuple, List
from openai import OpenAI
from enum import Enum

from boards import Board
from models import PieceColour, PieceName
from strategies.strategy import Strategy


class OpenAIModels(Enum):
    # https://openrouter.ai/models?fmt=cards&input_modalities=text&max_price=0
    DEEPSEEK_R1 = "deepseek/deepseek-r1:free"
    GEMINI_3_27B = "google/gemma-3-27b-it:free"
    THUDM_GLM_Z1_9B = "thudm/glm-4.1v-9b-thinking"
    GPT_4o_MINI = "meta-llama/llama-3.3-70b-instruct" # no
    DEEPSEEK_R1_LLAMA = "deepseek/deepseek-r1-distill-llama-70b:free"
    LLAMA_EURYALE = "sao10k/l3.3-euryale-70b" # no
    MIXTRAL = "cognitivecomputations/dolphin-mixtral-8x22b" # no
    NVIDIA_NEMOTRON = "nvidia/llama-3.1-nemotron-70b-instruct" # no
    GEMINI_PRO = "google/gemini-pro:free"

    def __str__(self):
        return self.value


class ProcessType(Enum):
    BASIC_WORDS = 0

class LLMStrategy(Strategy):
    api_key = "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"
    base_url = "https://openrouter.ai/api/v1"
    model = OpenAIModels.GEMINI_3_27B

    def is_move_legal(self, board: Board, start_pos: Tuple[int, int], end_pos: Tuple[int, int]) -> bool:
        piece = board.get_piece_by_position(start_pos)
        if piece is not None:
            legal_moves = piece.legal_moves(board)
            if end_pos in legal_moves:
                return True
            else:
                return False
        else:
            return False

    def top_x_moves(self, board, colour, pick_top_x : int):
        completion = self.api_call(board, colour, illegal_move=False, incorrect_format=False, minmax=True, top_x=10)
        top_moves = self.post_process_multiple_moves(board, completion)

        return top_moves

    def pre_process_pieces(self, board, colour):
        white_pieces = "white_pieces:\n"
        black_pieces = "black pieces:\n"
        legal_moves = "Legal moves that you can do:\n"

        for i in range(8):
            for j in range(8):
                piece = board.get_piece_by_position((i, j))
                if piece is not None:
                    coordinate = board.convert_coordinate_to_position((i, j))
                    if piece.colour == PieceColour.WHITE:
                        white_pieces += f"{coordinate}: {piece.name} \n"
                    if piece.colour == PieceColour.BLACK:
                        black_pieces += f"{coordinate}: {piece.name} \n"

        pieces = board.get_all_pieces_by_colour(colour)
        pieces_moves = self.all_pieces_with_moves(pieces, board)

        for (piece,move) in pieces_moves:
            coordinate = board.convert_coordinate_to_position((move[0],move[1]))
            legal_moves += f"Black {piece.name} to {coordinate} \n"

        return f"""
            {white_pieces}
            {black_pieces}
            {legal_moves}
        """

    def pre_process_board(self, board : Board):
        board_visual = ""
        for i in range(8):
            row = "\n"
            row += str(8 - i)
            for j in range(8):
                piece = board.get_piece_by_position((7 - i, j))
                if piece is None:
                    row += " ."
                else:
                    if piece.colour == PieceColour.WHITE:
                        if piece.name == PieceName.PAWN:
                            row += " P"
                        elif piece.name == PieceName.KNIGHT:
                            row += " N"
                        elif piece.name == PieceName.BISHOP:
                            row += " B"
                        elif piece.name == PieceName.ROOK:
                            row += " R"
                        elif piece.name == PieceName.QUEEN:
                            row += " Q"
                        elif piece.name == PieceName.KING:
                            row += " K"
                    else:
                        if piece.name == PieceName.PAWN:
                            row += " p"
                        elif piece.name == PieceName.KNIGHT:
                            row += " n"
                        elif piece.name == PieceName.BISHOP:
                            row += " b"
                        elif piece.name == PieceName.ROOK:
                            row += " r"
                        elif piece.name == PieceName.QUEEN:
                            row += " q"
                        elif piece.name == PieceName.KING:
                            row += " k"
            board_visual += row
        board_visual += "\n  a b c d e f g h"

        return f"""
            {board_visual}
        """

    def post_process(self, board : Board, colour, completion: str):
        illegal_move = False
        incorrect_format = False
        useful_line = ""
        start_pos = None
        end_pos = None

        for line in completion.splitlines():
            if "Answer" in line or "ANSWER" in line:
                useful_line = line
                break

        useful_line = (useful_line
                       .replace("Answer:", "")
                       .replace("ANSWER:", "")
                       .strip())

        print(useful_line)
        parts = useful_line.split()
        if parts[-3] is None or parts[-1] is None or len(parts[-3]) != 2 or len(parts[-1]) != 2:
            incorrect_format = True
        else:
            start_pos = board.convert_position_to_coordinate(parts[-3])
            end_pos = board.convert_position_to_coordinate(parts[-1])
            if start_pos is None or end_pos is None:
                illegal_move = True
            else:
                if not self.is_move_legal(board, start_pos, end_pos):
                    illegal_move = True

        while illegal_move or incorrect_format:
            print("y")
            completion = self.api_call(board, colour, illegal_move, incorrect_format, minmax=False, top_x=None)

            useful_line = ""
            for line in completion.splitlines():
                if "Answer" in line:
                    useful_line = line
                    break

            useful_line = (useful_line
                           .replace("Answer:", "")
                           .strip())

            print(useful_line)
            parts = useful_line.split()
            if len(parts[-3]) != 2 or parts[-3] is None or parts[-1] is None or len(parts[-1]) != 2:
                incorrect_format = True
            else:
                incorrect_format = False
                start_pos = board.convert_position_to_coordinate(parts[-3])
                end_pos = board.convert_position_to_coordinate(parts[-1])

                if start_pos is None or end_pos is None:
                    illegal_move = True
                else:
                    if not self.is_move_legal(board, start_pos, end_pos):
                        illegal_move = True

        return start_pos, end_pos

    def post_process_multiple_moves(self, board, completion):
        top_moves = []
        print(completion)
        useful_lines = []
        start_pos = None
        end_pos = None
        completion = completion.lower()
        if "answer:" in completion:
            completion = completion[completion.index("answer:") + len("answer:"):].strip()

        for line in completion.splitlines():
            if line != '' and len(line.split()) == 6:
                useful_lines.append(line)

        print(useful_lines)

        for useful_line in useful_lines:
            parts = useful_line.split()
            start_pos = board.convert_position_to_coordinate(parts[-3])
            end_pos = board.convert_position_to_coordinate(parts[-1])
            piece = board.get_piece_by_position(start_pos)
            if piece is not None:
                if self.is_move_legal(board, start_pos, end_pos):
                    top_moves.append((piece, end_pos))
            else:
                print(f'LLM returned illegal move')

        print(top_moves)
        return top_moves

    def api_call(self, board: Board, colour: PieceColour, illegal_move, incorrect_format, minmax, top_x):
        client = OpenAI(
            base_url=self.base_url,
            api_key=self.api_key,
        )

        if minmax:
            completion = client.chat.completions.create(
                model=str(self.model),
                messages=[
                    {
                        "role": "system",
                        "content": f"""
                        You are a chess grandmaster playing as White. Return the top {top_x} best moves in order of preference.
                        If you are in check, return as many moves as you can to avoid that check.

                        RULES:
                        - You **MUST STRICTLY** return exactly {top_x} moves in the format: "Answer: White [piece] from [original position] to [new position]", unless you are in check
                        - List moves from best to worst, one per line
                        - MUST select only from legal moves shown in pre-process
                        - Prioritize checks, captures, and threats
                        - Consider king safety and piece development
                        - MUST NOT make any blunders and unprotected pieces
                        - Look for the enemy's attacks

                        EXAMPLE RESPONSE:
                        Black Knight from g1 to f3
                        Black Pawn from e7 to e5
                        Black Bishop from f8 to b4
                        Black Knight from b8 to c6
                        Black Pawn from d7 to d5
                        Black Queen from d8 to d6
                        Black Pawn from g7 to g6
                        Black Bishop from c8 to g4
                        Black Knight from g8 to f6
                        Black Rook from a8 to a7
                        
                        You will die if you do not return in the right format
                        """
                    },
                    {
                        "role": "user",
                        "content": f"""
                        Current board state:
                        {self.pre_process_board(board)}

                        Legal moves for {colour}:
                        {self.pre_process_pieces(board, colour)}

                        Color to move: {str(colour)}

                        Return exactly {top_x} moves in order from best to worst.
                        """
                    }
                ],
                reasoning_effort="high"
            )

        else:
            if incorrect_format:
                completion = client.chat.completions.create(
                model=str(self.model),
                messages=[
                    {
                        "role": "system",
                        "content": """
                            Your response is in the wrong format. You must return in the format of: "Answer: Black [piece] FROM [square] to [square]"
                            You are stockfish playing as Black. Follow these priorities STRICTLY:
    
                            RULES:
                            - MUST return in the format of: "Answer: Black [piece] FROM [square] to [square]"
                            - MUST NOT return in the format of: "Answer: Black [piece] to [square]"
                            - MUST select from legal moves shown in pre-process
                            - When you are in check, see if you can capture the piece, then block it, then move the king
                            - When your pieces are under attack, you must move it to a safe spot
                            - MUST develop knights and bishops in the first 5 moves
                            - MUST not make any blunders (which are moves where the opponent can easily take the piece on the next move)
                            - MUST capture pieces that you can capture on the next move and take pieces with higher value than the piece capturing it
                            - Think: Candidate moves -> Opponent's best replies -> Choose worst for opponent
    
                            ANALYSIS:
                            1. Evaluate material, king safety, piece activity
                            2. Calculate forcing lines first (checks/captures)
                            3. Anticipate opponent's 2 best responses
                            4. Select move that limits opponent most
                            """
                    },
                    {
                        "role": "user",
                        "content": f"""
                            Current board state:
                            {self.pre_process_board(board)}
    
                            Legal moves for {colour}:
                            {self.pre_process_pieces(board, colour)}
    
                            Color to move: {str(colour)}
                            """
                    },
                    {
                        "role": "assistant",
                        "content": f"""
                            - Prioritize piece development in the early game
                            - Do not take a piece that is protected
                            - Take a piece when it is unprotected
                            - Develop knights and bishops in the early game, castle as well
    
                           Final verification: Confirmed no blunders and maximal pressure
                           """
                    }

                ],
                reasoning_effort="high",
            )

            elif illegal_move:
                completion = client.chat.completions.create(
                    model=str(self.model),
                    messages=[
                        {
                            "role": "system",
                            "content": """
                            Your last move was illegal.
                            You are a chess grandmaster playing as Black. Follow these priorities STRICTLY:
        
                            RULES:
                            - MUST return in the format of: "Answer: Black [piece] from [square] to [square]"
                            - MUST NOT return in the format of: "Answer: Black [piece] to [square]"
                            - MUST select from legal moves shown in pre-process
                            - When you are in check, see if you can capture the piece, then block it, then move the king
                            - MUST move your pieces to a safe spot when it is under attack by your opponent's pieces
                            - MUST move squares that are not under attack by the opponent's pieces
                            - MUST develop knights and bishops in the first 5 moves
                            - MUST not make any blunders (which are moves where the opponent can easily take the piece on the next move)
                            - MUST capture pieces that you can capture on the next move and take pieces with equal or higher value than the piece capturing it
                            - Think: Candidate moves -> Opponent's best replies -> Choose worst for opponent
            
                            ANALYSIS:
                            1. Evaluate material, king safety, piece activity
                            2. Calculate forcing lines first (checks/captures)
                            3. Anticipate opponent's 2 best responses
                            4. Select move that limits opponent most
                            """
                        },
                        {
                            "role": "user",
                            "content": f"""
                            Current board state:
                            {self.pre_process_board(board)}
    
                            Legal moves for {colour}:
                            {self.pre_process_pieces(board, colour)}
    
                            Color to move: {str(colour)}
                            """
                        },
                        {
                            "role": "assistant",
                            "content": f"""
                            - Prioritize piece development in the early game
                            - Do not take a piece that is protected
                            - Take a piece when it is unprotected
                            - Develop knights and bishops in the early game, castle as well
    
                           Final verification: Confirmed no blunders and maximal pressure
                           """
                        }

                    ],
                    reasoning_effort="high",
                )


            else:
                completion = client.chat.completions.create(
                    model=str(self.model),
                    messages=[
                        {
                            "role": "system",
                            "content": """
                            You are a chess grandmaster playing as Black. Follow these priorities STRICTLY:
                                
                            RULES:
                            - MUST return in the format of: "Answer: Black [piece] from [square] to [square]"
                            - MUST NOT return in the format of: "Answer: Black [piece] to [square]"
                            - MUST select from legal moves shown in pre-process
                            - When you are in check, see if you can capture the piece, then block it, then move the king
                            - When your pieces are under attack, you must move it to a safe spot
                            - MUST move knights AND BISHOPS to control the centre in the first 10 moves and castle but do not blunder 
                            - MUST not make any blunders (which are moves where the opponent can easily take the piece on the next move, e.g. moving Knight to f6 when Pawn is on e5)
                            - MUST capture pieces that are not defended by another piece or you are using a pawn to capture or the value of their piece is higher than your piece
                            - STOP making random useless pawn moves, only make them to control the centre but do not go further than 5th row
                            - STOP shuffling your knight back and forth
                            - Think: Candidate moves -> Opponent's best replies -> Choose worst for opponent
            
                            ANALYSIS:
                            1. Evaluate material, king safety, piece activity
                            2. Calculate forcing lines first (checks/captures)
                            3. Anticipate opponent's 2 best responses
                            4. Select move that limits opponent most
                            """
                        },
                        {
                            "role": "user",
                            "content": f"""
                            The chess board:
                            {self.pre_process_board(board)}
                            Your legal moves and all pieces:
                            {self.pre_process_pieces(board, colour)}
    
                            Colour to move: {str(colour)}
    
                            Reminder: Your response must be in format "Answer: Black [piece] from [square] to [square]"
                            and must match one of the legal moves shown in the board representation.
                            """
                        },
                        {
                            "role": "assistant",
                            "content": f"""
                            - Do not take a piece that is protected by another piece
                            - Take a piece when it is unprotected
                            - Develop knights and bishops in the early game
        
                           Final verification: Confirmed no blunders and maximal pressure
                           """
                        }

                    ],
                    reasoning_effort="high"
                )

        response = completion.choices[0].message.content
        return response


    def best_move(self, board: Board, colour: PieceColour) -> Tuple[Tuple[int, int], Tuple[int, int]]:
        completion = self.api_call(board, colour, illegal_move=False, incorrect_format=False, minmax=False, top_x=None)
        best_move = self.post_process(board, colour, completion)

        return best_move