import math
import copy
from main import get_possible_moves, make_move, find_varys, find_card, set_banners


class HandOfTheKingAgent:
    def __init__(self, depth=6):
        self.max_depth = depth  # Depth for minimax

    def simulate_move(self, board, move, player):
        varys_location = find_varys(board)
        varys_row, varys_col = varys_location // 6, varys_location % 6
        move_row, move_col = move // 6, move % 6

        new_board = copy.deepcopy(board)
        new_player = copy.deepcopy(player)
        selected_card = find_card(new_board, move)

        removing_cards = []

        # Find the cards that should be removed
        for i in range(len(new_board)):
            if new_board[i].get_name() == 'Varys':
                varys_index = i
                continue

            # If the card is between Varys and the selected card and has the same house as the selected card
            if varys_row == move_row and varys_col < move_col:
                if new_board[i].get_location() // 6 == varys_row and varys_col < new_board[i].get_location() % 6 < move_col and \
                        new_board[i].get_house() == selected_card.get_house():
                    removing_cards.append(new_board[i])

                    # Add the card to the player's cards
                    player.add_card(new_board[i])

            elif varys_row == move_row and varys_col > move_col:
                if new_board[i].get_location() // 6 == varys_row and move_col < new_board[i].get_location() % 6 < varys_col and \
                        new_board[i].get_house() == selected_card.get_house():
                    removing_cards.append(new_board[i])

                    # Add the card to the player's cards
                    player.add_card(new_board[i])

            elif varys_col == move_col and varys_row < move_row:
                if new_board[i].get_location() % 6 == varys_col and varys_row < new_board[i].get_location() // 6 < move_row and \
                        new_board[i].get_house() == selected_card.get_house():
                    removing_cards.append(new_board[i])

                    # Add the card to the player's cards
                    player.add_card(new_board[i])

            elif varys_col == move_col and varys_row > move_row:
                if new_board[i].get_location() % 6 == varys_col and move_row < new_board[i].get_location() // 6 < varys_row and \
                        new_board[i].get_house() == selected_card.get_house():
                    removing_cards.append(new_board[i])

                    # Add the card to the player's cards
                    new_player.add_card(new_board[i])

        # Add the selected card to the player's cards
        new_player.add_card(selected_card)

        # Set the location of Varys
        new_board[varys_index].set_location(move)

        # Remove the cards
        for card in removing_cards:
            new_board.remove(card)

        # Remove the selected card
        new_board.remove(selected_card)

        # Return the results
        return new_board, new_player, selected_card.get_house()

    def evaluate(self, player1, player2):
        # Simple evaluation: maximize player's cards minus opponent's cards
        # return sum(len(v) for v in player1.get_cards().values()) - sum(len(v) for v in player2.get_cards().values())
        family_max_count = {'Stark': 8, 'Greyjoy': 7, 'Lannister': 6, 'Targaryen': 5, 'Baratheon': 4, 'Tyrell': 3, 'Tully': 2}
        p1cards = player1.get_cards()
        p1cards_count = 0
        p1wins = 0
        p2cards = player2.get_cards()
        p2cards_count = 0
        p2wins = 0

        for k, v in zip(p1cards.keys(), p1cards.values()):
            p1cards_count += len(v)
            if len(v) > family_max_count[k] // 2:
                p1wins += 1

        for k, v in zip(p2cards.keys(), p2cards.values()):
            p2cards_count += len(v)
            if len(v) > family_max_count[k] // 2:
                p2wins += 1

        s1 = p1cards_count - p2cards_count
        s2 = sum(player1.get_banners().values()) - sum(player2.get_banners().values())
        s3 = p1wins - p2wins

        return s1 + (3 * s2) + (1 * s3)

    def evaluate_amir(self, player1, player2):
        w1, w2, w3 = 10, 6, 0
        score1 = 0
        score2 = 0

        if (len(player2.get_cards()['Stark']) > 4) or (
                (len(player2.get_cards()['Stark']) == len(player1.get_cards()['Stark']) == 4) and
                player2.get_banners()['Stark'] == 1):
            score2 += (w1 + 1)
        elif ((5 - (len(player2.get_cards()['Stark'])) == 1) and (5 - (len(player1.get_cards()['Stark'])) > 1)):
            score2 += w2
        elif len(player2.get_cards()['Stark']) > len(player1.get_cards()['Stark']):
            score2 += len(player2.get_cards()['Stark']) - len(player1.get_cards()['Stark'])

        if len(player2.get_cards()['Greyjoy']) > 3:
            score2 += w1
        elif ((4 - (len(player2.get_cards()['Greyjoy'])) == 1) and (4 - (len(player1.get_cards()['Greyjoy'])) > 1)):
            score2 += w2
        elif len(player2.get_cards()['Greyjoy']) > len(player1.get_cards()['Greyjoy']):
            score2 += len(player2.get_cards()['Greyjoy']) - len(player1.get_cards()['Greyjoy'])

        if (len(player2.get_cards()['Lannister']) > 3) or (
                (len(player2.get_cards()['Lannister']) == len(player1.get_cards()['Lannister']) == 3) and
                player2.get_banners()['Lannister'] == 1):
            score2 += w1
        elif ((4 - (len(player2.get_cards()['Lannister'])) == 1) and (
                4 - (len(player1.get_cards()['Lannister'])) > 1)):
            score2 += w2
        elif len(player2.get_cards()['Lannister']) > len(player1.get_cards()['Lannister']):
            score2 += len(player2.get_cards()['Lannister']) - len(player1.get_cards()['Lannister'])

        if len(player2.get_cards()['Targaryen']) > 2:
            score2 += w1+3
        elif ((3 - (len(player2.get_cards()['Targaryen'])) == 1) and (
                3 - (len(player1.get_cards()['Targaryen'])) > 1)):
            score2 += w2
        elif len(player2.get_cards()['Targaryen']) > len(player1.get_cards()['Targaryen']):
            score2 += len(player2.get_cards()['Targaryen']) - len(player1.get_cards()['Targaryen'])

        if (len(player2.get_cards()['Baratheon']) > 2) or (
                (len(player2.get_cards()['Baratheon']) == len(player1.get_cards()['Baratheon']) == 2) and
                player2.get_banners()['Baratheon'] == 1):
            score2 += w1+3
        elif ((3 - (len(player2.get_cards()['Baratheon'])) == 1) and (
                3 - (len(player1.get_cards()['Baratheon'])) > 1)):
            score2 += w2
        elif len(player2.get_cards()['Baratheon']) > len(player1.get_cards()['Baratheon']):
            score2 += len(player2.get_cards()['Baratheon']) - len(player1.get_cards()['Baratheon'])

        if len(player2.get_cards()['Tyrell']) > 1:
            score2 += w1+4
        elif ((2 - (len(player2.get_cards()['Tyrell'])) == 1) and (2 - (len(player1.get_cards()['Tyrell'])) > 1)):
            score2 += w2

        if (len(player2.get_cards()['Tully']) > 1) or (
                (len(player2.get_cards()['Tully']) == len(player1.get_cards()['Tully']) == 1) and
                player2.get_banners()['Tully'] == 1):
            score2 += w1+5

        if (len(player1.get_cards()['Stark']) > 4) or (
                (len(player1.get_cards()['Stark']) == len(player2.get_cards()['Stark']) == 4) and
                player1.get_banners()['Stark'] == 1):
            score1 += (w1 + 1)
        elif ((5 - (len(player1.get_cards()['Stark'])) == 1) and (5 - (len(player2.get_cards()['Stark'])) > 1)):
            score1 += w2
        elif len(player1.get_cards()['Stark']) > len(player2.get_cards()['Stark']):
            score1 += len(player1.get_cards()['Stark']) - len(player2.get_cards()['Stark'])

        if len(player1.get_cards()['Greyjoy']) > 3:
            score1 += w1
        elif ((4 - (len(player1.get_cards()['Greyjoy'])) == 1) and (4 - (len(player2.get_cards()['Greyjoy'])) > 1)):
            score1 += w2
        elif len(player1.get_cards()['Greyjoy']) > len(player2.get_cards()['Greyjoy']):
            score1 += len(player1.get_cards()['Greyjoy']) - len(player2.get_cards()['Greyjoy'])
        if (len(player1.get_cards()['Lannister']) > 3) or (
                (len(player1.get_cards()['Lannister']) == len(player2.get_cards()['Lannister']) == 3) and
                player1.get_banners()['Lannister'] == 1):
            score1 += w1
        elif ((4 - (len(player1.get_cards()['Lannister'])) == 1) and (4 - (len(player2.get_cards()['Lannister'])) > 1)):
            score1 += w2
        elif len(player1.get_cards()['Lannister']) > len(player2.get_cards()['Lannister']):
            score1 += len(player1.get_cards()['Lannister']) - len(player2.get_cards()['Lannister'])

        if len(player1.get_cards()['Targaryen']) > 2:
            score1 += w1+3
        elif ((3 - (len(player1.get_cards()['Targaryen'])) == 1) and (3 - (len(player2.get_cards()['Targaryen'])) > 1)):
            score1 += w2
        elif len(player1.get_cards()['Targaryen']) > len(player2.get_cards()['Targaryen']):
            score1 += len(player1.get_cards()['Targaryen']) - len(player2.get_cards()['Targaryen'])

        if (len(player1.get_cards()['Baratheon']) > 2) or (
                (len(player1.get_cards()['Baratheon']) == len(player2.get_cards()['Baratheon']) == 2) and
                player1.get_banners()['Baratheon'] == 1):
            score1 += w1+3
        elif ((3 - (len(player1.get_cards()['Baratheon'])) == 1) and (3 - (len(player2.get_cards()['Baratheon'])) > 1)):
            score1 += w2
        elif len(player1.get_cards()['Baratheon']) > len(player2.get_cards()['Baratheon']):
            score1 += len(player1.get_cards()['Baratheon']) - len(player2.get_cards()['Baratheon'])

        if len(player1.get_cards()['Tyrell']) > 1:
            score1 += w1+4
        elif ((2 - (len(player1.get_cards()['Tyrell'])) == 1) and (2 - (len(player2.get_cards()['Tyrell'])) > 1)):
            score1 += w2

        if (len(player1.get_cards()['Tully']) > 1) or (
                (len(player1.get_cards()['Tully']) == len(player2.get_cards()['Tully']) == 1) and player1.get_banners()[
            'Tully'] == 1):
            score1 += w1+5

        return -(score2 - score1)

    def evaluate_refined(self, player1, player2):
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
            dist1_to_win = len1 - (family_max_count[key]//2)  # - (1 * len1 % 2)
            dist2_to_win = len2 - (family_max_count[key]//2)  # - (1 * len1 % 2)

            if dist1_to_win > 0:
                p1wins += 1
            elif dist2_to_win > 0:
                p2wins += 1

            elif dist1_to_win == dist2_to_win == 0 and family_max_count[key] % 2 == 0:
                if p1banners[key] == 1:
                    p1wins += 1
                else:
                    p2wins += 1

            elif (family_max_count[key] % 2 == 0 and dist1_to_win == -1 and dist2_to_win < -1) or (
                    family_max_count[key] % 2 == 1 and dist1_to_win == 0 and dist2_to_win < 0):
                p1close += 1
            elif (family_max_count[key] % 2 == 0 and dist2_to_win == -1 and dist1_to_win < -1) or (
                    family_max_count[key] % 2 == 1 and dist2_to_win == 0 and dist1_to_win < 0):
                p2close += 1
            else:
                p1p2_house_wise_card_difference += (len1 - len2)

        s1 = p1wins - p2wins
        s2 = p1close - p2close
        w1 = 10
        w2 = 7

        return (s1 * w1) + (s2 * w2) + p1p2_house_wise_card_difference

    def minimax(self, board, player1, player2, depth, is_maximizing, alpha, beta):
        if depth == 0 or len(get_possible_moves(board)) == 0:
            return self.evaluate_refined(player1, player2), None
            # return self.evaluate(player1, player2), None
            # return self.evaluate_amir(player1, player2), None

        best_move = None
        if is_maximizing:
            max_eval = -math.inf
            for move in reversed(get_possible_moves(board)): # reversed
                new_board, new_player, last_house = self.simulate_move(board, move, player1)
                _, _ = set_banners(new_player, player2, last_house, 1)
                eval, _ = self.minimax(
                    new_board, new_player, player2, depth - 1, False, alpha, beta
                )
                if eval > max_eval:
                    max_eval = eval
                    best_move = move
                alpha = max(alpha, eval)
                if beta <= alpha:
                    break
            return max_eval, best_move

        else:
            min_eval = math.inf
            for move in reversed(get_possible_moves(board)): # reversed
                new_board, new_player, last_house = self.simulate_move(board, move, player2)
                _, _ = set_banners(player1, new_player, last_house, 2)
                eval, _ = self.minimax(
                    new_board, player1, new_player, depth - 1, True, alpha, beta
                )
                if eval < min_eval:
                    min_eval = eval
                    best_move = move
                beta = min(beta, eval)
                if beta <= alpha:
                    break
            return min_eval, best_move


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


def map_number_more_linear(x, a=0.1, b=3, c=20, d=1):
    return a * (35 - x) + b + c / (x + d)


def get_move(cards, player1, player2):
    number_of_in_game_cards = len(cards)
    # depth = int(map_number(number_of_in_game_cards))
    depth = int(map_number_more_linear(number_of_in_game_cards))
    hand_of_the_king = HandOfTheKingAgent(depth)
    _, best_move = hand_of_the_king.minimax(cards, player1, player2, hand_of_the_king.max_depth, True, -9999, 9999)
    return best_move
