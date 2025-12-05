import math
import pygame

# Game logic constants
HUMAN = "X"
AI = "O"
EMPTY = " "

# Pygame setup constants
WIDTH, HEIGHT = 600, 600
LINE_WIDTH = 8
BG_COLOR = (28, 170, 156)
LINE_COLOR = (23, 145, 135)
X_COLOR = (84, 84, 84)
O_COLOR = (242, 235, 211)

# cell size
CELL_SIZE = WIDTH // 3

# Game Logic (Minimax)
def check_winner(board):
    win_patterns = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),  # rows
        (0, 3, 6), (1, 4, 7), (2, 5, 8),  # columns
        (0, 4, 8), (2, 4, 6)              # diagonals
    ]

    for a, b, c in win_patterns:
        if board[a] == board[b] == board[c] != EMPTY:
            return board[a]

    if EMPTY not in board:
        return "tie"

    return None


def minimax(board, is_maximizing):
    winner = check_winner(board)
    if winner == AI:
        return 1
    if winner == HUMAN:
        return -1
    if winner == "tie":
        return 0

    if is_maximizing:
        best_score = -math.inf
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = AI
                score = minimax(board, False)
                board[i] = EMPTY
                best_score = max(best_score, score)
        return best_score
    else:
        best_score = math.inf
        for i in range(9):
            if board[i] == EMPTY:
                board[i] = HUMAN
                score = minimax(board, True)
                board[i] = EMPTY
                best_score = min(best_score, score)
        return best_score


def ai_choose_move(board):
    best_score = -math.inf
    best_move = None
    for i in range(9):
        if board[i] == EMPTY:
            board[i] = AI
            score = minimax(board, False)
            board[i] = EMPTY
            if score > best_score:
                best_score = score
                best_move = i
    return best_move


# Pygame UI Functions
def draw_grid(screen):
    # vertical lines
    pygame.draw.line(
        screen, LINE_COLOR,
        (CELL_SIZE, 0), (CELL_SIZE, HEIGHT), LINE_WIDTH
    )
    pygame.draw.line(
        screen, LINE_COLOR,
        (2 * CELL_SIZE, 0), (2 * CELL_SIZE, HEIGHT), LINE_WIDTH
    )
    # horizontal lines
    pygame.draw.line(
        screen, LINE_COLOR,
        (0, CELL_SIZE), (WIDTH, CELL_SIZE), LINE_WIDTH
    )
    pygame.draw.line(
        screen, LINE_COLOR,
        (0, 2 * CELL_SIZE), (WIDTH, 2 * CELL_SIZE), LINE_WIDTH
    )


def draw_marks(screen, board, font):
    for i, mark in enumerate(board):
        if mark != EMPTY:
            row = i // 3
            col = i % 3
            x = col * CELL_SIZE + CELL_SIZE // 2
            y = row * CELL_SIZE + CELL_SIZE // 2

            color = X_COLOR if mark == HUMAN else O_COLOR
            text_surface = font.render(mark, True, color)
            text_rect = text_surface.get_rect(center=(x, y))
            screen.blit(text_surface, text_rect)

def draw_winner_text(screen, winner, font_small):
    if winner == "tie":
        msg = "It's a tie! Press R to restart."
    else:
        msg = f"{winner} wins! Press R to restart."

    text_surface = font_small.render(msg, True, (255, 255, 255))
    text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT - 30))
    screen.blit(text_surface, text_rect)

def draw_menu(screen, title_font, font_small):
    title_text = title_font.render("Tic Tac Toe - Minimax AI", True, (255, 255, 255))
    title_rect = title_text.get_rect(center=(WIDTH // 2, HEIGHT // 3))

    line1 = font_small.render("Press 1: You go first (X)", True, (255, 255, 255))
    line2 = font_small.render("Press 2: AI goes first (O)", True, (255, 255, 255))
    line3 = font_small.render("Press ESC to quit", True, (255, 255, 255))

    line1_rect = line1.get_rect(center=(WIDTH // 2, HEIGHT // 2))
    line2_rect = line2.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 40))
    line3_rect = line3.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 80))

    screen.blit(title_text, title_rect)
    screen.blit(line1, line1_rect)
    screen.blit(line2, line2_rect)
    screen.blit(line3, line3_rect)

def get_cell_from_mouse(pos):
    x, y = pos
    col = x // CELL_SIZE
    row = y // CELL_SIZE
    if 0 <= col < 3 and 0 <= row < 3:
        return row * 3 + col
    return None


# Main game loop
def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Tic Tac Toe - Minimax AI")

    font = pygame.font.SysFont(None, 140)
    font_small = pygame.font.SysFont(None, 32)
    title_font = pygame.font.SysFont(None, 48)

    clock = pygame.time.Clock()

    board = [EMPTY] * 9
    human_turn = True    # Human starts by default
    game_over = False
    winner = None

    game_state = "menu"

    running = True
    while running:
        screen.fill(BG_COLOR)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            # Menu state
            if game_state == "menu":
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_1:
                        # Human goes first
                        board = [EMPTY] * 9
                        human_turn = True
                        game_over = False
                        winner = None
                        game_state = "playing"
                    elif event.key == pygame.K_2:
                        # AI goes first
                        board = [EMPTY] * 9
                        human_turn = False  # AI will move immediately
                        game_over = False
                        winner = None
                        game_state = "playing"

            # Playing state
            elif game_state == "playing":
                # When game is over, R returns to menu
                if event.type == pygame.KEYDOWN and game_over:
                    if event.key == pygame.K_r:
                        game_state = "menu"
                        board = [EMPTY] * 9
                        game_over = False
                        winner = None
                        human_turn = True  # default, will be set after choice

                # Human move by mouse
                if event.type == pygame.MOUSEBUTTONDOWN and not game_over and human_turn:
                    cell = get_cell_from_mouse(event.pos)
                    if cell is not None and board[cell] == EMPTY:
                        board[cell] = HUMAN
                        winner = check_winner(board)
                        if winner:
                            game_over = True
                        else:
                            human_turn = False  # now AI's turn

        # Drawing
        if game_state == "menu":
            draw_menu(screen, title_font, font_small)
        else:  # "playing"
            draw_grid(screen)
            draw_marks(screen, board, font)
            if game_over:
                draw_winner_text(screen, winner, font_small)

        # AI move (outside event loop)
        if game_state == "playing" and not human_turn and not game_over:
            ai_move = ai_choose_move(board)
            if ai_move is not None:
                board[ai_move] = AI
            winner = check_winner(board)
            if winner:
                game_over = True
            else:
                human_turn = True  # back to human

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
