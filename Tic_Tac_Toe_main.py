from helper import draw_board, check_turn, check_win, Bot_move
import os,sys
Playing = True
# starting
while Playing:
  spots = {1:'1',2:'2',3:'3', 4:'4',5:'5',6:'6',7:'7',8:'8',9:'9'}
  turn = 0
  complete = False
  game_active = True

  os.system('cls' if os.name == 'nt' else 'clear') 
  print("--- TIC-TAC-TOE ---")
  print("1: Player vs Bot")
  print("2: Player vs Player")
  print("q: Quit Game")
    
  mode = input('Select Mode -> ')
  if mode.lower() == 'q':
     keep_playing = False
     game_active = False
     print('Exiting ...')
     sys.exit()
  else:
     if mode == '1':
        mode = 1
     else:
        mode =2

  while game_active:
    os.system('cls' if os.name == 'nt' else 'clear')
    draw_board(spots)

    is_bot_turn = (mode ==1 and turn%2 !=0)

    if is_bot_turn:
        print('Bot is thinking...')
        user = str(Bot_move(spots))
    else:
        user = input(f'Player {(turn % 2) + 1} turn: Pick your move (or q to quit) -> ')
    
    if user.lower == 'q':
        game_active = False
        keep_playing = False
        sys.exit()
    elif user.isdigit() and 0<int(user)<10:
        selection = int(user)
        if not spots[int(user)] in {"X","O"}:
            turn +=1
            spots[selection] = check_turn(turn)

            checkwin = check_win(spots)
            if checkwin:
              game_active = False
              complete = True
            elif turn >8:
              game_active = False

# end of game
  
  if Playing:
    os.system('cls' if os.name == 'nt' else 'clear')
    draw_board(spots)
    if complete:
      if turn %2 != 0:
          winner = 'player X'
      else:
          winner = 'player O'
      print(f'** {winner} Wins**') 
        
    else:
      print('-- WithDraw --')
    
    reply = input('Another round? (y/n): ')
    if reply.lower() != 'y':
        keep_playing = False
        
        print('Thanks for Playing')


