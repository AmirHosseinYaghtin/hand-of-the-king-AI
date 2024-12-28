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

def evaluate(player1,player2 ,w1 ,w2):
    
    score1 = 0
    score2 = 0

    lenP2Stark = len(player2.get_cards()['Stark'])
    lenP1Stark = len(player1.get_cards()['Stark'])
    lenP2Greyjoy = len(player2.get_cards()['Greyjoy'])
    lenP1Greyjoy = len(player1.get_cards()['Greyjoy'])
    lenP2Lannister = len(player2.get_cards()['Lannister'])
    lenP1Lannister = len(player1.get_cards()['Lannister'])
    lenP2Targaryen = len(player2.get_cards()['Targaryen'])
    lenP1Targaryen = len(player1.get_cards()['Targaryen'])
    lenP2Baratheon = len(player2.get_cards()['Baratheon'])
    lenP1Baratheon = len(player1.get_cards()['Baratheon'])
    lenP2Tyrell = len(player2.get_cards()['Tyrell'])
    lenP1Tyrell = len(player1.get_cards()['Tyrell'])
    lenP2Tully = len(player2.get_cards()['Tully'])
    lenP1Tully = len(player1.get_cards()['Tully'])
    
    
    
    if (lenP2Stark > 4) or ((lenP2Stark == lenP1Stark == 4) and player2.get_banners()['Stark'] == 1):
        score2 += (w1+1)
    elif ((5-(lenP2Stark) == 1) and (5-(lenP1Stark) > 1)):
        score2 += w2
    elif lenP2Stark > lenP1Stark:
        score2 += lenP2Stark - lenP1Stark
    
    if lenP2Greyjoy > 3:
        score2 += w1
    elif ((4-(lenP2Greyjoy) == 1) and (4-(lenP1Greyjoy) > 1)):
        score2 += w2
    elif lenP2Greyjoy > lenP1Greyjoy:
        score2 += lenP2Greyjoy - lenP1Greyjoy

    
    if (lenP2Lannister > 3) or ((lenP2Lannister == lenP1Lannister == 3) and player2.get_banners()['Lannister'] == 1):
        score2 += w1
    elif ((4-(lenP2Lannister) == 1) and (4-(lenP1Lannister) > 1)):
        score2 += w2
    elif lenP2Lannister > lenP1Lannister:
        score2 += lenP2Lannister - lenP1Lannister
    
    if lenP2Targaryen > 2:
        score2 += w1
    elif ((3-(lenP2Targaryen) == 1) and (3-(lenP1Targaryen) > 1)):
        score2 += w2
    elif lenP2Targaryen > lenP1Targaryen:
        score2 += lenP2Targaryen - lenP1Targaryen
        
    if (lenP2Baratheon > 2) or ((lenP2Baratheon == lenP1Baratheon == 2) and player2.get_banners()['Baratheon'] == 1):
        score2 += w1
    elif ((3-(lenP2Baratheon) == 1) and (3-(lenP1Baratheon) > 1)):
        score2 += w2
    elif lenP2Baratheon > lenP1Baratheon:
        score2 += lenP2Baratheon - lenP1Baratheon
        
    if lenP2Tyrell > 1:
        score2 += w1
    elif ((2-(lenP2Tyrell) == 1) and (2-(lenP1Tyrell) > 1)):
        score2 += w2    
    
    if (lenP2Tully > 1) or ((lenP2Tully == lenP1Tully == 1) and player2.get_banners()['Tully'] == 1):
        score2 += w1
    elif lenP2Tully == 1 and  lenP1Tully == 0:
        score2 += 3
    
    
    
    
    
    
    
    if (lenP1Stark > 4) or ((lenP1Stark == lenP2Stark == 4) and player1.get_banners()['Stark'] == 1):
        score1 += (w1+1)
    elif ((5-(lenP1Stark) == 1) and (5-(lenP2Stark) > 1)):
        score1 += w2
    elif lenP1Stark > lenP2Stark:
        score1 += lenP1Stark - lenP2Stark
    
    if lenP1Greyjoy > 3:
        score1 += w1
    elif ((4-(lenP1Greyjoy) == 1) and (4-(lenP2Greyjoy) > 1)):
        score1 += w2
    elif lenP1Greyjoy > lenP2Greyjoy:
        score1 += lenP1Greyjoy - lenP2Greyjoy

    
    if (lenP1Lannister > 3) or ((lenP1Lannister == lenP2Lannister == 3) and player1.get_banners()['Lannister'] == 1):
        score1 += w1
    elif ((4-(lenP1Lannister) == 1) and (4-(lenP2Lannister) > 1)):
        score1 += w2
    elif lenP1Lannister > lenP2Lannister:
        score1 += lenP1Lannister - lenP2Lannister
    
    if lenP1Targaryen > 2:
        score1 += w1
    elif ((3-(lenP1Targaryen) == 1) and (3-(lenP2Targaryen) > 1)):
        score1 += w2
    elif lenP1Targaryen > lenP2Targaryen:
        score1 += lenP1Targaryen - lenP2Targaryen
        
    if (lenP1Baratheon > 2) or ((lenP1Baratheon == lenP2Baratheon == 2) and player1.get_banners()['Baratheon'] == 1):
        score1 += w1
    elif ((3-(lenP1Baratheon) == 1) and (3-(lenP2Baratheon) > 1)):
        score1 += w2
    elif lenP1Baratheon > lenP2Baratheon:
        score1 += lenP1Baratheon - lenP2Baratheon
        
    if lenP1Tyrell > 1:
        score1 += w1
    elif ((2-(lenP1Tyrell) == 1) and (2-(lenP2Tyrell) > 1)):
        score1 += w2    
    
    if (lenP1Tully > 1) or ((lenP1Tully == lenP2Tully == 1) and player1.get_banners()['Tully'] == 1):
        score1 += w1
    elif lenP1Tully == 1 and  lenP2Tully == 0:
        score1 += 3
        
    
    
    return score2 - score1

def evaluate_refined(player1, player2):
        # Simple evaluation: maximize player's cards minus opponent's cards
        # return sum(len(v) for v in player1.get_cards().values()) - sum(len(v) for v in player2.get_cards().values())
        family_max_count = {'Stark': 8, 'Greyjoy': 7, 'Lannister': 6, 'Targaryen': 5, 'Baratheon': 4, 'Tyrell': 3,
                            'Tully': 2}
        p1cards = player1.get_cards()
        p2cards = player2.get_cards()
        p1banners = player1.get_banners()
        p2banners = player2.get_banners()
        p1wins = 0
        p2wins = 0
        p1close = 0
        p2close = 0
        p1p2_house_wise_card_difference = 0

        for key, (value1, value2) in zip(p1cards.keys(), zip(p1cards.values(), p2cards.values())):
            len1 = len(value1)
            len2 = len(value2)
            dist1_to_win = len1 - family_max_count[key]//2
            dist2_to_win = len2 - family_max_count[key]//2

            if dist1_to_win > 0:
                p1wins += 1
            elif dist2_to_win > 0:
                p2wins += 1

            elif dist1_to_win == dist2_to_win == 0:
                if p1banners[key] == 1:
                    p1wins += 1
                else:
                    p2wins += 1

            elif dist1_to_win == -1 and dist2_to_win < -1:
                p1close += 1
            elif dist2_to_win == -1 and dist1_to_win < -1:
                p2close += 1
            else:
                p1p2_house_wise_card_difference += (len1 - len2)

        s1 = p1wins - p2wins
        s2 = p1close - p2close
        w1 = 10
        w2 = 7

        return (s1 * w1) + (s2 * w2) + p1p2_house_wise_card_difference

def minimax(cards, MinOrMax, player1 , player2, Depth , MaxDepth, alpha ,beta):
    if len(get_valid_moves(cards)) == 0 and ((calculate_winner(player1,player2))*2 - 3) == 1:
        #if player 1 won return -1 if player 2 won return 1
        #return (calculate_winner(player1,player2))*2 - 3
        return 100
    elif Depth == MaxDepth:
        return evaluate(player1,player2,10,7)
        #return -1*evaluate_refined(player1,player2)
        
    
    if MinOrMax:
        MaxValue = -100
        #for move in reversed(get_valid_moves(cards)):
        valids = get_valid_moves(cards)
        random.shuffle(valids)
        for move in valids:
            tempCards = copy.deepcopy(cards)
            tempPlayer1 = copy.deepcopy(player1)
            tempPlayer2 = copy.deepcopy(player2)
            selected_house = make_move(cards, move , player2)
            player1_statusi, player2_statusi = set_banners(player1, player2, selected_house, 2)
            value = minimax(cards, False, player1 , player2 , Depth + 1 , MaxDepth, alpha, beta)
            cards = tempCards
            player1 = tempPlayer1
            player2 = tempPlayer2
            MaxValue = max(MaxValue, value)
            alpha = max(alpha, MaxValue)
            if beta <= alpha:
                break
        return MaxValue
    else:
        MinValue = 100
        #for move in reversed(get_valid_moves(cards)):
        valids = get_valid_moves(cards)
        random.shuffle(valids)
        for move in valids:
            tempCards = copy.deepcopy(cards)
            tempPlayer1 = copy.deepcopy(player1)
            tempPlayer2 = copy.deepcopy(player2)
            selected_house = make_move(cards, move , player1)
            player1_statusi, player2_statusi = set_banners(player1, player2, selected_house, 1)
            value = minimax(cards, True, player1, player2, Depth + 1 , MaxDepth, alpha, beta)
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
    
    temp1 = copy.deepcopy(player1)
    temp2 = copy.deepcopy(player2)
    
    player1 = temp2
    player2 = temp1
    
    dooghwin = []
    bestScore = -100
    idonkno = []
    alpha = -100
    beta = 100
    
    #for move in reversed(get_valid_moves(cards)):
    valids = get_valid_moves(cards)
    random.shuffle(valids)
    for move in valids:
        tempCards = copy.deepcopy(cards)
        tempPlayer1 = copy.deepcopy(player1)
        tempPlayer2 = copy.deepcopy(player2)
        selected_house = make_move(cards, move , player2)
        player1_statusi, player2_statusi = set_banners(player1, player2, selected_house, 2)
        Depth = int(map_number(len(cards))) - 1
        score = minimax(cards, False, player1 , player2, 0 , Depth, -100, 100)
        cards = tempCards
        player1 = tempPlayer1
        player2 = tempPlayer2
        if score == 100:
            dooghwin.append(move)
            break
        if score > bestScore:
            bestScore = score
            idonkno.clear()
            idonkno.append(move)
        bestScore = max(bestScore,score)
        alpha = max(alpha, bestScore)
        if beta <= alpha:
            break

    if len(dooghwin) != 0:
        return dooghwin[0]
    else:
        #return idonkno[random.randint(0,len(idonkno)-1)]
        return idonkno[0]
        
    
    #moves = get_valid_moves(cards)
    #return random.choice(moves)