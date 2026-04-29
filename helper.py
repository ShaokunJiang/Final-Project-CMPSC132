
# Utilize an f-string to format the dictionary values into a 3x3 grid for console debugging
def draw_board(spots):
  board = (f'{spots[1]}|{spots[2]}|{spots[3]}\n'
          f'-----\n'
          f'{spots[4]}|{spots[5]}|{spots[6]}\n'
          f'-----\n'
          f'{spots[7]}|{spots[8]}|{spots[9]}')
  print(board)

# Apply modulo math to the turn counter to alternate between Player O (even) and Player X (odd)
def check_turn(turn):
  if turn % 2 == 0: 
    return 'O'
  else:
    return 'X'
  
# Iterate through a list of predefined tuples to see if the dictionary values at those keys match
def check_win(spots):
  win_conditions = [
        (1, 2, 3), (4, 5, 6), (7, 8, 9), 
        (1, 4, 7), (2, 5, 8), (3, 6, 9), 
        (1, 5, 9), (3, 5, 7)             
    ]
  for a, b, c in win_conditions:
      if spots[a] == spots[b] == spots[c]:
          return (a,b,c)
  return False
# Analyze the board state to prioritize winning moves, blocking the player, or taking center control
def Bot_move(spots):
  win_conditions = [
      (1, 2, 3), (4, 5, 6), (7, 8, 9), 
      (1, 4, 7), (2, 5, 8), (3, 6, 9), 
      (1, 5, 9), (3, 5, 7)             
  ]

  # First, check if the bot can complete a line of three 'O's to win the game immediately
  for a,b,c in win_conditions:
    line = [spots[a],spots[b],spots[c]]
    if line.count('O') ==2 and line.count('X') ==0:
      for index in (a,b,c):
        if spots[index] not in {'X','O'}:
          return index
  # Second, scan for player 'X' threats and return the coordinate needed to block their win
  for a, b, c in win_conditions:
      line = [spots[a], spots[b], spots[c]]
      if line.count('X') == 2 and line.count('O') == 0:
          for index in (a, b, c):
              if spots[index] not in {'X', 'O'}:
                  return index
  # Third, prioritize the center square (5) as a strategic point if it remains unoccupied
  if spots[5] == '5':
    return 5
  
  # Finally, iterate through all remaining dictionary keys to find the first available legal move
  for i in range(1,10):
    if spots[i] not in {'X', 'O'}:
      return i
    


      