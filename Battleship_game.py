def ship_type(ship):
  return ship[0]
  
def ship_from_input(type_inp, rotation_inp, anchor_inp):
  ship_types = {"D" : "a destroyer", "A" : "an aircraft carrier"}
  if type_inp not in ship_types:
    raise ValueError("Invalid ship type")

  sq_str = anchor_inp.split()
  (r,c) = (int(sq_str[0]), int(sq_str[1]))

  if type_inp == "D":
    if rotation_inp == "0": 
      return ("a destroyer", {(r,c), (r,c+1)}, set())
    elif rotation_inp == "90":
      return ("a destroyer", {(r,c), (r+1,c)}, set())
    elif rotation_inp == "180":
      return ("a destroyer", {(r,c), (r,c-1)}, set())  
    elif rotation_inp == "270":
      return ("a destroyer", {(r,c), (r-1,c)}, set())
    else:
      raise ValueError("Invalid rotation input")

  elif type_inp == "A":
    if rotation_inp == "0":
      return ("an aircraft carrier", {(r,c), (r,c+1), (r-1,c), (r-2,c)}, set()) 
    elif rotation_inp == "90":
      return ("an aircraft carrier", {(r,c), (r+1,c), (r, c+1), (r, c+2)}, set())
    elif rotation_inp == "180":
      return ("an aircraft carrier", {(r,c), (r,c-1), (r+1, c), (r+2, c)}, set()) 
    elif rotation_inp == "270":
      return ("an aircraft carrier", {(r,c), (r-1,c), (r, c-1), (r, c-2)}, set())
    else:
      raise ValueError("Invalid rotation input")
     
def ok_to_place_ship_at(ship, fleet):
  ship_squares = ship[1]

  for r, c in ship_squares:
    if r < 0 or r > 9 or c < 0 or c > 9:
      return False
    
    for ex_ship in fleet:
      ex_ship_squares = ex_ship[1]
      for rx, cx in ex_ship_squares:
        if (r, c) == (rx, cx):
          return False 
        elif (r == rx and abs(c - cx) ==1) or (c ==cx and abs(r - rx) ==1):
          return False
        elif abs(r - rx) < 1 and abs(c - cx) < 1:
          return False
  return True  


def is_sunk(ship):
  ship_squares = ship[1]
  hit_squares = ship[2]

  if ship[0] == "a destroyer":
    return set(ship_squares).issubset(hit_squares)
  elif ship[0] == "an aircraft carrier":
    row_counts = []
    col_counts = []
    for r, c in ship_squares:
      row_counts.append(r)
      col_counts.append(c)
    
    most_occurred_r = max(set(row_counts), key=row_counts.count)
    most_occurred_c = max(set(col_counts), key=col_counts.count)

    if col_counts.count(most_occurred_c) >= 3:
      position = "vertical"
    else:
      position = "horizontal"

    longest_part = []
    shortest_part = []

    if position == "vertical":
      for square in ship_squares:
        if square[1] == most_occurred_c:
          longest_part.append(square)
        if square[0] == most_occurred_r:
          shortest_part.append(square)
    else:
      for square in ship_squares:
        if square[0] == most_occurred_r:
          longest_part.append(square)
        if square[1] == most_occurred_c:
          shortest_part.append(square)

    if set(longest_part).issubset(hit_squares) or set(shortest_part).issubset(hit_squares) == True:
        return True
                 
  return False                

def is_water(row, column, fleet):

  for ship in fleet:
    if not is_sunk(ship):
      squares = ship[1]
      hits = ship[2]
      new_squares = squares - hits
      for r, c in new_squares:
        if (row, column) == (r, c):
          return False  

  return True

def what_hit(row, column, fleet):
  
  for ship in fleet:
      squares = ship[1]
      hits = ship[2]
      new_squares = squares - hits
      for r, c in new_squares:
        if (row, column) == (r, c):
          return ship 

  return None

def what_sunk(row, column, fleet):

  for ship in fleet:
    if not is_sunk(ship):
      squares = ship[1]
      hits = ship[2]
      check = row, column
      new_squares = squares - hits
      if ship[0] == "a destroyer":
        for r, c in new_squares:
          if (row, column) == (r, c):
            return ship
      elif ship[0] == "an aircraft carrier":
        row_counts = []
        col_counts = []
        for r, c in new_squares:
          row_counts.append(r)
          col_counts.append(c)
        
        most_occurred_r = max(set(row_counts), key=row_counts.count)
        most_occurred_c = max(set(col_counts), key=col_counts.count)

        if col_counts.count(most_occurred_c) >= 3:
          position = "vertical"
        else:
          position = "horizontal"

        longest_part = []
        shortest_part = []

        if position == "vertical":
          for square in new_squares:
            if square[1] == most_occurred_c:
              longest_part.append(square)
            if square[0] == most_occurred_r:
              shortest_part.append(square)
        else:
          for square in new_squares:
            if square[0] == most_occurred_r:
              longest_part.append(square)
            if square[1] == most_occurred_c:
              shortest_part.append(square)

        if set(longest_part).issubset(check) or set(shortest_part).issubset(check) == True:
            return ship


  return None
  

def are_unsunk_left(fleet):
  for ship in fleet:
    if not is_sunk(ship):
      return True

  return False    
  
def update_fleet(row, column, fleet):
    
    for ship in fleet:
      squares = list(ship[1])
      for square in squares:
        if (row, column) == square:
          ship[2].add((row,column))
    
    return fleet

def main():

  #Player 1
  print('Your turn Player 1. When entering a type of a ship, type "D" for destroyer and "A" for aircraft carrier (followed by Enter key).\nWhen entering rotation of a ship, type "0", "90", "180" or "270".\nWhen entering a square, first type row and then column, e.g. "6 3". Both numbers must be between 0 and 9.\n')
  fleet = []
  while True:
    new_entry = (input('Player 1, enter the type of the next ship or enter "Q" if you are done specifying the fleet: '))
    if new_entry == "Q":
        break
    rot = (input("Player 1, enter the rotation of this ship: "))
    sq = (input("Player 1, enter the square that the anchor of this ship occupies in the ocean: "))
    while True:
        ship = ship_from_input(new_entry, rot, sq)
        if ok_to_place_ship_at(ship, fleet):
          fleet.append(ship)
          break
        else:
            sq= (input("This is not a valid placement. Player 1, enter the square that the anchor of this ship occupies in the ocean: "))

  #Player 2
  print('\nYour turn Player 2. When entering a square, first type row and then column, e.g. "6 3". Both numbers must be between 0 and 9.\n')
  
  while are_unsunk_left(fleet) == True:
      sq_inp = (input("Player 2, enter the square in the ocean you fire at: "))
      sq_str = sq_inp.split()
      (r,c) = (int(sq_str[0]), int(sq_str[1]))
      if is_water(r, c, fleet):
        print("Water!")
      else:
        if what_hit(r, c, fleet)!=None:
          ship = (what_hit(r, c, fleet))
          print(f"You hit {ship[0]}!")
          fleet = update_fleet(r, c, fleet)
        if what_sunk(r, c, fleet)!=None:
          ship = (what_sunk(r, c, fleet))
          print(f"You sunk {ship[0]}!")
  else:
    print("Game over!")


if __name__ == "__main__":  main() #DO NOT MODIFY THIS LINE OR MOVE IT FROM THE END OF FILE