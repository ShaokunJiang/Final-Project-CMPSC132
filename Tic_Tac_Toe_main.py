from helper import draw_board, check_turn, check_win, Bot_move
import os,sys
import pygame
Playing = True

WIDTH, HEIGHT = 600, 600
LINE_WIDTH = 15
BOARD_ROWS, BOARD_COLS = 3, 3
SQUARE_SIZE = WIDTH // BOARD_COLS
CIRCLE_RADIUS = SQUARE_SIZE // 3
CIRCLE_WIDTH = 15
CROSS_WIDTH = 25
SPACE = SQUARE_SIZE // 4

#Colors
BG_COLOR = (33, 33, 33)
LINE_COLOR = (200, 200, 200)
CIRCLE_COLOR = (255, 82, 82)
X_COLOR = (0, 255, 255)
BUTTON_COLOR = (33, 175, 165)
TEXT_COLOR = (255, 255, 255)
QUIT_BUTTON_COLOR = (170, 57, 57)
score_x = 0
score_o = 0
score_draws = 0
# Main Menu
pvp_button = pygame.Rect(150, 150, 300, 70)
pvb_button = pygame.Rect(150, 250, 300, 70)
quit_rect = pygame.Rect(150, 350, 300, 70)

again_button = pygame.Rect(150,250,300,80)
quit_button = pygame.Rect(150,400,300,80)
pygame.init()
font = pygame.font.SysFont('Times New Roman', 32)

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('TIC TAC TOE')
screen.fill(BG_COLOR)

# Execute the drawing commands to render the four intersecting lines of the Tic-Tac-Toe grid
def draw_lines():
   # Draw two horizontal lines at the first and second square boundaries
   pygame.draw.line(screen, LINE_COLOR, (0, SQUARE_SIZE), (WIDTH, SQUARE_SIZE), LINE_WIDTH)
   pygame.draw.line(screen, LINE_COLOR, (0, 2 * SQUARE_SIZE), (WIDTH, 2 * SQUARE_SIZE), LINE_WIDTH)
   
   # Draw two vertical lines to complete the nine-square grid layout
   pygame.draw.line(screen, LINE_COLOR, (SQUARE_SIZE, 0), (SQUARE_SIZE, HEIGHT), LINE_WIDTH)
   pygame.draw.line(screen, LINE_COLOR, (2 * SQUARE_SIZE, 0), (2 * SQUARE_SIZE, HEIGHT), LINE_WIDTH)

# Render the current score statistics at the bottom of the screen for real-time tracking
def draw_scoreboard():

    score_text = font.render(f"X: {score_x}  |  Draws: {score_draws}  |  O: {score_o}", True, TEXT_COLOR)
    text_rect = score_text.get_rect(center=(WIDTH // 2, HEIGHT - 30))
    screen.blit(score_text, text_rect)

# Iterate through the board dictionary to render the appropriate 'X' or 'O' visual assets
def draw_figures(spots):
    for key, val in spots.items():
        # Map the dictionary key (1-9) to its corresponding (row, col) grid coordinates
        row = (key - 1) // 3
        col = (key - 1) % 3


        # If the spot contains an 'O', draw a circle centered within the specific grid cell
        if val == 'O':
            pygame.draw.circle(screen, CIRCLE_COLOR, (int(col * SQUARE_SIZE + SQUARE_SIZE//2), int(row * SQUARE_SIZE + SQUARE_SIZE//2)), CIRCLE_RADIUS, CIRCLE_WIDTH)
        
        # If the spot contains an 'X', draw two intersecting lines using pixel offsets for padding
        elif val == 'X':
            pygame.draw.line(screen, X_COLOR, (col * SQUARE_SIZE + SPACE, row * SQUARE_SIZE + SQUARE_SIZE - SPACE), (col * SQUARE_SIZE + SQUARE_SIZE - SPACE, row * SQUARE_SIZE + SPACE), CROSS_WIDTH)
            pygame.draw.line(screen, X_COLOR, (col * SQUARE_SIZE + SPACE, row * SQUARE_SIZE + SPACE), (col * SQUARE_SIZE + SQUARE_SIZE - SPACE, row * SQUARE_SIZE + SQUARE_SIZE - SPACE), CROSS_WIDTH)

def draw_winning_line(screen, combo):

    centers = {
        1: (100, 100), 2: (300, 100), 3: (500, 100),
        4: (100, 300), 5: (300, 300), 6: (500, 300),
        7: (100, 500), 8: (300, 500), 9: (500, 500)
    }

    start_pos = centers[combo[0]]
    end_pos = centers[combo[2]]

    pygame.draw.line(screen, (255, 0, 0), start_pos, end_pos, 15)

# starting
spots = {}
for i in range(1,10):
    value = str(i)
    spots[i] = value

turn = 0
game_over = False
mode = 1 
score_counted = False

draw_lines()
game_state = "menu"

while True:
    screen.fill(BG_COLOR)

    # Check if the game is currently in the menu state to draw the interface
    if game_state == "menu":
        pygame.draw.rect(screen, BUTTON_COLOR, pvp_button)
        pygame.draw.rect(screen, BUTTON_COLOR, pvb_button)
        pygame.draw.rect(screen, QUIT_BUTTON_COLOR, quit_rect)

        # Render the text labels for each game mode and the exit option
        pvp_text = font.render("Player vs Player", True, TEXT_COLOR)
        pvb_text = font.render("Player vs Bot", True, TEXT_COLOR)
        quit_text = font.render("Quit Game", True, TEXT_COLOR)

        # Calculate and apply the offset to center the text surfaces onto the button rectangles
        screen.blit(pvp_text, (pvp_button.x + 45, pvp_button.y + 20))
        screen.blit(pvb_text, (pvb_button.x + 65, pvb_button.y + 20))
        screen.blit(quit_text, (quit_rect.x + 85, quit_rect.y +20))

    # Transition to the gameplay state to render the board and handle match logic
    elif game_state == "playing":
        draw_lines()
        draw_figures(spots)
        draw_scoreboard()

        win_result = check_win(spots)

        # If a winning combination is found, trigger the visual winning line and stop gameplay
        if win_result:
            draw_winning_line(screen, win_result)
            game_over = True
        # checks if game is over
        if game_over:
            if not score_counted:
                if win_result:
                    winner = check_turn(turn)
                    if winner == 'X':
                        score_x += 1
                    else:
                        score_o += 1
                else:
                    score_draws += 1
                score_counted = True
            
            overlay = pygame.Surface((WIDTH, HEIGHT))
            overlay.set_alpha(150) 
            # Black
            overlay.fill((0, 0, 0)) 
            screen.blit(overlay, (0,0))

            pygame.draw.rect(screen, BUTTON_COLOR, again_button)
            pygame.draw.rect(screen, BUTTON_COLOR, quit_button)

            again_text = font.render("Try Again or Press r", True, TEXT_COLOR)
            again_text_rect = again_text.get_rect(center=again_button.center)
            screen.blit(again_text, again_text_rect)

            quit_text = font.render("Quit Game or Press q", True, TEXT_COLOR)
            quit_text_rect = quit_text.get_rect(center=quit_button.center)
            screen.blit(quit_text, quit_text_rect)


    # Iterate through all user events detected by Pygame during this frame
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        # Detect if a mouse click occurs to determine if a menu button was selected
        if event.type == pygame.MOUSEBUTTONDOWN:
            if game_state == "menu":
                if pvp_button.collidepoint(event.pos):
                    mode = 2
                    game_state = "playing"
                elif pvb_button.collidepoint(event.pos):
                    mode = 1
                    game_state = "playing"
                elif quit_rect.collidepoint(event.pos):
                    pygame.quit()
                    sys.exit()
            elif game_over:
                if again_button.collidepoint(event.pos):
                    spots = {i: str(i) for i in range(1, 10)}
                    turn = 0
                    game_over = False
                    score_counted = False
                elif quit_button.collidepoint(event.pos):
                    spots = {i: str(i) for i in range(1, 10)}
                    turn = 0
                    game_over = False
                    score_counted = False
                    score_x = 0
                    score_o = 0
                    score_draws = 0

                    game_state = "menu"
          
            # if it is playing it will check the turn and make sure to check then end of game 
            elif game_state == "playing":
                mouseX, mouseY = event.pos
                clicked_row = mouseY // SQUARE_SIZE
                clicked_col = mouseX // SQUARE_SIZE
                selection = (clicked_row * 3) + clicked_col + 1

                if spots[selection] not in ["X", "O"]:
                    turn += 1
                    spots[selection] = check_turn(turn)
                    
                    if check_win(spots):
                        game_over = True
                    elif turn >=9:
                        game_over = True
                    
                    if not game_over and mode == 1 and turn < 9:
                        bot_sel = Bot_move(spots)
                        turn += 1
                        spots[bot_sel] = check_turn(turn)
                        if check_win(spots):
                            game_over = True
                        elif turn >=9: 
                            game_over = True
        # checks if the player want to reset the game or just quit the game 
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r: 
                spots = {i: str(i) for i in range(1, 10)}
                turn = 0
                game_over = False
                score_counted = False
                screen.fill(BG_COLOR)
                draw_lines()
            elif event.key == pygame.K_q or event.key == pygame.K_ESCAPE:
                pygame.quit()
                sys.exit()


    win_result = check_win(spots)

    if win_result:
        game_over = True
    pygame.display.update()


