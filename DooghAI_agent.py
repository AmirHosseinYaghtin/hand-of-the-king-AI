import random
import copy

def find_varys(cards):
    '''
    This function finds the location of Varys on the board.

    Parameters:
        cards (list): list of Card objects

    Returns:
        varys_location (int): location of Varys
    '''

    varys = [card for card in cards if card.get_name() == 'Varys']

    varys_location = varys[0].get_location()

    return varys_location

def get_valid_moves(cards):
    '''
    This function gets the possible moves for the player.

    Parameters:
        cards (list): list of Card objects

    Returns:
        moves (list): list of possible moves
    '''

    # Get the location of Varys
    varys_location = find_varys(cards)

    # Get the row and column of Varys
    varys_row, varys_col = varys_location // 6, varys_location % 6

    moves = []

    # Get the cards in the same row or column as Varys
    for card in cards:
        if card.get_name() == 'Varys':
            continue

        row, col = card.get_location() // 6, card.get_location() % 6

        if row == varys_row or col == varys_col:
            moves.append(card.get_location())

    return moves

def find_card(cards, location):
    '''
    This function finds the card at the location.

    Parameters:
        cards (list): list of Card objects
        location (int): location of the card

    Returns:
        card (Card): card at the location
    '''

    for card in cards:
        if card.get_location() == location:
            return card

def calculate_winner(player1, player2):
    '''
    This function determines the winner of the game.

    Parameters:
        player1 (Player): player 1
        player2 (Player): player 2

    Returns:
        winner (int): 1 if player 1 wins, 2 if player 2 wins
    '''

    player1_banners = player1.get_banners()
    player2_banners = player2.get_banners()

    # Calculate the scores of the players
    player1_score = sum(player1_banners.values())
    player2_score = sum(player2_banners.values())

    if player1_score > player2_score:
        return 1
    
    elif player2_score > player1_score:
        return 2
    
    # If the scores are the same, whoever has the banner of the house with the most cards wins
    else:
        if player1_banners['Stark'] > player2_banners['Stark']:
            return 1
        
        elif player2_banners['Stark'] > player1_banners['Stark']:
            return 2
        
        elif player1_banners['Greyjoy'] > player2_banners['Greyjoy']:
            return 1
        
        elif player2_banners['Greyjoy'] > player1_banners['Greyjoy']:
            return 2
        
        elif player1_banners['Lannister'] > player2_banners['Lannister']:
            return 1
        
        elif player2_banners['Lannister'] > player1_banners['Lannister']:
            return 2
        
        elif player1_banners['Targaryen'] > player2_banners['Targaryen']:
            return 1
        
        elif player2_banners['Targaryen'] > player1_banners['Targaryen']:
            return 2
        
        elif player1_banners['Baratheon'] > player2_banners['Baratheon']:
            return 1
        
        elif player2_banners['Baratheon'] > player1_banners['Baratheon']:
            return 2
        
        elif player1_banners['Tyrell'] > player2_banners['Tyrell']:
            return 1
        
        elif player2_banners['Tyrell'] > player1_banners['Tyrell']:
            return 2
        
        elif player1_banners['Tully'] > player2_banners['Tully']:
            return 1
        
        elif player2_banners['Tully'] > player1_banners['Tully']:
            return 2
        
def set_banners(player1, player2, last_house, last_turn):
    '''
    This function sets the banners for the players.

    Parameters:
        player1 (Player): player 1
        player2 (Player): player 2
        last_house (str): house of the last chosen card
        last_turn (int): last turn of the player

    Returns:
        player1_status (dict): status of the cards for player 1
        player2_status (dict): status of the cards for player 2
    '''

    # Get the cards of the players
    player1_cards = player1.get_cards()
    player2_cards = player2.get_cards()

    # Get the banners of the players
    player1_banners = player1.get_banners()
    player2_banners = player2.get_banners()

    # Initialize the status of the cards
    player1_status = {}
    player2_status = {}

    for house in player1_cards.keys():
        # Flag to keep track of the selected player
        selected_player = None

        # The player with the more cards of a house gets the banner
        if len(player1_cards[house]) > len(player2_cards[house]):
            # Give the banner to player 1
            selected_player = 1

        elif len(player2_cards[house]) > len(player1_cards[house]):
            # Give the banner to player 2
            selected_player = 2

        # If the number of cards is the same, the player who chose the last card of that house gets the banner
        else:
            if last_house == house:
                if last_turn == 1:
                    # Give the banner to player 1
                    selected_player = 1

                else:
                    # Give the banner to player 2
                    selected_player = 2

            else: # If the last card was not of the same house
                if player1_banners[house] > player2_banners[house]: # If player 1 has more banners of the house
                    selected_player = 1
                
                elif player2_banners[house] > player1_banners[house]: # If player 2 has more banners of the house
                    selected_player = 2

        # If player 1 should get the banner
        if selected_player == 1:
            # Give the banner to player 1
            player1.get_house_banner(house)
            player2.remove_house_banner(house)

            # Set the status of the cards
            if len(player1_cards[house]) != 0:
                player1_status[house] = len(player1_cards[house]), 'Green'

            else:
                player1_status[house] = len(player1_cards[house]), 'White'

            player2_status[house] = len(player2_cards[house]), 'White'

        elif selected_player == 2:
            # Give the banner to player 2
            player1.remove_house_banner(house)
            player2.get_house_banner(house)

            # Set the status of the cards
            if len(player2_cards[house]) != 0:
                player2_status[house] = len(player2_cards[house]), 'Green'

            else:
                player2_status[house] = len(player2_cards[house]), 'White'

            player1_status[house] = len(player1_cards[house]), 'White'

        else: # If no player has the banner
            player2_status[house] = len(player2_cards[house]), 'White'
            player1_status[house] = len(player1_cards[house]), 'White'

    return player1_status, player2_status
        
def make_move(cards, move, player):
    '''
    This function makes a move for the player.

    Parameters:
        cards (list): list of Card objects
        move (int): location of the card
        player (Player): player making the move
    '''

    # Get the location of Varys
    varys_location = find_varys(cards)

    # Find the row and column of Varys
    varys_row, varys_col = varys_location // 6, varys_location % 6

    # Get the row and column of the move
    move_row, move_col = move // 6, move % 6

    # Find the selected card
    selected_card = find_card(cards, move)
    
    removing_cards = []

    # Find the cards that should be removed
    for i in range(len(cards)):
        if cards[i].get_name() == 'Varys':
            varys_index = i
            continue
        
        # If the card is between Varys and the selected card and has the same house as the selected card
        if varys_row == move_row and varys_col < move_col:
            if cards[i].get_location() // 6 == varys_row and varys_col < cards[i].get_location() % 6 < move_col and cards[i].get_house() == selected_card.get_house():
                removing_cards.append(cards[i])

                # Add the card to the player's cards
                player.add_card(cards[i])
        
        elif varys_row == move_row and varys_col > move_col:
            if cards[i].get_location() // 6 == varys_row and move_col < cards[i].get_location() % 6 < varys_col and cards[i].get_house() == selected_card.get_house():
                removing_cards.append(cards[i])

                # Add the card to the player's cards
                player.add_card(cards[i])
        
        elif varys_col == move_col and varys_row < move_row:
            if cards[i].get_location() % 6 == varys_col and varys_row < cards[i].get_location() // 6 < move_row and cards[i].get_house() == selected_card.get_house():
                removing_cards.append(cards[i])

                # Add the card to the player's cards
                player.add_card(cards[i])
        
        elif varys_col == move_col and varys_row > move_row:
            if cards[i].get_location() % 6 == varys_col and move_row < cards[i].get_location() // 6 < varys_row and cards[i].get_house() == selected_card.get_house():
                removing_cards.append(cards[i])

                # Add the card to the player's cards
                player.add_card(cards[i])
    
    # Add the selected card to the player's cards
   
    player.add_card(selected_card)

    # Set the location of Varys
    cards[varys_index].set_location(move)
        
    # Remove the cards
    for card in removing_cards:
        cards.remove(card)
    
    # Remove the selected card
    cards.remove(selected_card)

    # Return the selected card's house
    return selected_card.get_house()

def evaluate(player1,player2 ,w1 ,w2 ,w3):
    
    score1 = 0
    score2 = 0
    
    if (len(player2.get_cards()['Stark']) > 4) or ((len(player2.get_cards()['Stark']) == len(player1.get_cards()['Stark']) == 4) and player2.get_banners()['Stark'] == 1):
        score2 += (w1+1)
    elif ((5-(len(player2.get_cards()['Stark'])) == 1) and (5-(len(player1.get_cards()['Stark'])) > 1)):
        score2 += w2
    elif len(player2.get_cards()['Stark']) > len(player1.get_cards()['Stark']):
        score2 += len(player2.get_cards()['Stark']) - len(player1.get_cards()['Stark'])
    
    if len(player2.get_cards()['Greyjoy']) > 3:
        score2 += w1
    elif ((4-(len(player2.get_cards()['Greyjoy'])) == 1) and (4-(len(player1.get_cards()['Greyjoy'])) > 1)):
        score2 += w2
    elif len(player2.get_cards()['Greyjoy']) > len(player1.get_cards()['Greyjoy']):
        score2 += len(player2.get_cards()['Greyjoy']) - len(player1.get_cards()['Greyjoy'])

    
    if (len(player2.get_cards()['Lannister']) > 3) or ((len(player2.get_cards()['Lannister']) == len(player1.get_cards()['Lannister']) == 3) and player2.get_banners()['Lannister'] == 1):
        score2 += w1
    elif ((4-(len(player2.get_cards()['Lannister'])) == 1) and (4-(len(player1.get_cards()['Lannister'])) > 1)):
        score2 += w2
    elif len(player2.get_cards()['Lannister']) > len(player1.get_cards()['Lannister']):
        score2 += len(player2.get_cards()['Lannister']) - len(player1.get_cards()['Lannister'])
    
    if len(player2.get_cards()['Targaryen']) > 2:
        score2 += w1
    elif ((3-(len(player2.get_cards()['Targaryen'])) == 1) and (3-(len(player1.get_cards()['Targaryen'])) > 1)):
        score2 += w2
    elif len(player2.get_cards()['Targaryen']) > len(player1.get_cards()['Targaryen']):
        score2 += len(player2.get_cards()['Targaryen']) - len(player1.get_cards()['Targaryen'])
        
    if (len(player2.get_cards()['Baratheon']) > 2) or ((len(player2.get_cards()['Baratheon']) == len(player1.get_cards()['Baratheon']) == 2) and player2.get_banners()['Baratheon'] == 1):
        score2 += w1
    elif ((3-(len(player2.get_cards()['Baratheon'])) == 1) and (3-(len(player1.get_cards()['Baratheon'])) > 1)):
        score2 += w2
    elif len(player2.get_cards()['Baratheon']) > len(player1.get_cards()['Baratheon']):
        score2 += len(player2.get_cards()['Baratheon']) - len(player1.get_cards()['Baratheon'])
        
    if len(player2.get_cards()['Tyrell']) > 1:
        score2 += w1
    elif ((2-(len(player2.get_cards()['Tyrell'])) == 1) and (2-(len(player1.get_cards()['Tyrell'])) > 1)):
        score2 += w2    
    
    if (len(player2.get_cards()['Tully']) > 1) or ((len(player2.get_cards()['Tully']) == len(player1.get_cards()['Tully']) == 1) and player2.get_banners()['Tully'] == 1):
        score2 += w1
    
    
    
    
    
    
    if (len(player1.get_cards()['Stark']) > 4) or ((len(player1.get_cards()['Stark']) == len(player2.get_cards()['Stark']) == 4) and player1.get_banners()['Stark'] == 1):
        score1 += (w1+1)
    elif ((5-(len(player1.get_cards()['Stark'])) == 1) and (5-(len(player2.get_cards()['Stark'])) > 1)):
        score1 += w2
    elif len(player1.get_cards()['Stark']) > len(player2.get_cards()['Stark']):
        score1 += len(player1.get_cards()['Stark']) - len(player2.get_cards()['Stark'])
    
    if len(player1.get_cards()['Greyjoy']) > 3:
        score1 += w1
    elif ((4-(len(player1.get_cards()['Greyjoy'])) == 1) and (4-(len(player2.get_cards()['Greyjoy'])) > 1)):
        score1 += w2
    elif len(player1.get_cards()['Greyjoy']) > len(player2.get_cards()['Greyjoy']):
        score1 += len(player1.get_cards()['Greyjoy']) - len(player2.get_cards()['Greyjoy'])

    
    if (len(player1.get_cards()['Lannister']) > 3) or ((len(player1.get_cards()['Lannister']) == len(player2.get_cards()['Lannister']) == 3) and player1.get_banners()['Lannister'] == 1):
        score1 += w1
    elif ((4-(len(player1.get_cards()['Lannister'])) == 1) and (4-(len(player2.get_cards()['Lannister'])) > 1)):
        score1 += w2
    elif len(player1.get_cards()['Lannister']) > len(player2.get_cards()['Lannister']):
        score1 += len(player1.get_cards()['Lannister']) - len(player2.get_cards()['Lannister'])
    
    if len(player1.get_cards()['Targaryen']) > 2:
        score1 += w1
    elif ((3-(len(player1.get_cards()['Targaryen'])) == 1) and (3-(len(player2.get_cards()['Targaryen'])) > 1)):
        score1 += w2
    elif len(player1.get_cards()['Targaryen']) > len(player2.get_cards()['Targaryen']):
        score1 += len(player1.get_cards()['Targaryen']) - len(player2.get_cards()['Targaryen'])
        
    if (len(player1.get_cards()['Baratheon']) > 2) or ((len(player1.get_cards()['Baratheon']) == len(player2.get_cards()['Baratheon']) == 2) and player1.get_banners()['Baratheon'] == 1):
        score1 += w1
    elif ((3-(len(player1.get_cards()['Baratheon'])) == 1) and (3-(len(player2.get_cards()['Baratheon'])) > 1)):
        score1 += w2
    elif len(player1.get_cards()['Baratheon']) > len(player2.get_cards()['Baratheon']):
        score1 += len(player1.get_cards()['Baratheon']) - len(player2.get_cards()['Baratheon'])
        
    if len(player1.get_cards()['Tyrell']) > 1:
        score1 += w1
    elif ((2-(len(player1.get_cards()['Tyrell'])) == 1) and (2-(len(player2.get_cards()['Tyrell'])) > 1)):
        score1 += w2    
    
    if (len(player1.get_cards()['Tully']) > 1) or ((len(player1.get_cards()['Tully']) == len(player2.get_cards()['Tully']) == 1) and player1.get_banners()['Tully'] == 1):
        score1 += w1
        
    
    
    return score2 - score1

def minimax(cards, MinOrMax, player1 , player2, Depth , MaxDepth, alpha ,beta):
    if len(get_valid_moves(cards)) == 0 and ((calculate_winner(player1,player2))*2 - 3) == 1:
        #if player 1 won return -1 if player 2 won return 1
        #return (calculate_winner(player1,player2))*2 - 3
        return 70
    elif Depth == MaxDepth:
        return evaluate(player1,player2,10,6,2)
        
    
    if MinOrMax:
        MaxValue = -2
        for move in reversed(get_valid_moves(cards)):
            tempCards = copy.deepcopy(cards)
            tempPlayer1 = copy.deepcopy(player1)
            tempPlayer2 = copy.deepcopy(player2)
            selected_house = make_move(cards, move , player2)
            player1_statusi, player2_statusi = set_banners(player1, player2, selected_house, 2)
            value = minimax(cards, False, player1 , player2 , Depth + 1 , 6, alpha, beta)
            cards = tempCards
            player1 = tempPlayer1
            player2 = tempPlayer2
            MaxValue = max(MaxValue, value)
            alpha = max(alpha, MaxValue)
            if beta <= alpha:
                break
        return MaxValue
    else:
        MinValue = 2
        for move in reversed(get_valid_moves(cards)):
            tempCards = copy.deepcopy(cards)
            tempPlayer1 = copy.deepcopy(player1)
            tempPlayer2 = copy.deepcopy(player2)
            selected_house = make_move(cards, move , player1)
            player1_statusi, player2_statusi = set_banners(player1, player2, selected_house, 1)
            value = minimax(cards, True, player1, player2, Depth + 1 , 6, alpha, beta)
            cards = tempCards
            player1 = tempPlayer1
            player2 = tempPlayer2
            MinValue = min(MinValue,value)
            beta = min(beta, MinValue)
            if beta <= alpha:
                break
        return MinValue 
    
def map_number(x):
    """
    Maps numbers in the range [35, 0] to approximately [3, infinity).
    """
    if x <= 0:
        raise ValueError("Input must be greater than 0 to avoid division by zero.")
    k = 100  # Adjust scaling factor as needed
    c = 1    # Offset to avoid division by zero
    d = 3    # Lower bound for the output range
    return k / (x + c) + d
 

def get_move(cards, player1, player2):
    '''
    This function gets the move of the player.

    Parameters:
        cards (list): list of Card objects
        player1 (Player): the player
        player2 (Player): the opponent
    
    Returns:
        move (int): the move of the player
    '''
    
    dooghwin = []
    bestScore = -40
    idonkno = []
    
    for move in reversed(get_valid_moves(cards)):
        tempCards = copy.deepcopy(cards)
        tempPlayer1 = copy.deepcopy(player1)
        tempPlayer2 = copy.deepcopy(player2)
        selected_house = make_move(cards, move , player2)
        player1_statusi, player2_statusi = set_banners(player1, player2, selected_house, 2)
        Depth = int(map_number(len(cards)))
        score = minimax(cards, False, player1 , player2, 0 , Depth, -100, 100)
        cards = tempCards
        player1 = tempPlayer1
        player2 = tempPlayer2
        if score == 40:
            dooghwin.append(move)
            break
        else:
            if score > bestScore:
                bestScore = score
                idonkno.clear()
                idonkno.append(move)
    if len(dooghwin) != 0:
        return dooghwin[0]
    else:
        #return idonkno[random.randint(0,len(idonkno)-1)]
        return idonkno[0]
        
    
    #moves = get_valid_moves(cards)
    #return random.choice(moves)