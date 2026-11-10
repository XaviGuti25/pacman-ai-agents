# multi_agents.py
# --------------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


from util import manhattan_distance
from game import Directions, Actions
from pacman import GhostRules
import random, util
from game import Agent

class ReflexAgent(Agent):
    """
    A reflex agent chooses an action at each choice point by examining
    its alternatives via a state evaluation function.

    The code below is provided as a guide.  You are welcome to change
    it in any way you see fit, so long as you don't touch our method
    headers.
    """


    def get_action(self, game_state):
        """
        You do not need to change this method, but you're welcome to.

        get_action chooses among the best options according to the evaluation function.

        Just like in the previous project, get_action takes a GameState and returns
        some Directions.X for some X in the set {NORTH, SOUTH, WEST, EAST, STOP}
        """
        # Collect legal moves and successor states
        legal_moves = game_state.get_legal_actions()

        # Choose one of the best actions
        scores = [self.evaluation_function(game_state, action) for action in legal_moves]
        best_score = max(scores)
        best_indices = [index for index in range(len(scores)) if scores[index] == best_score]
        chosen_index = random.choice(best_indices) # Pick randomly among the best

        "Add more of your code here if you want to"

        return legal_moves[chosen_index]

    def evaluation_function(self, current_game_state, action):
        """
        Design a better evaluation function here.

        The evaluation function takes in the current and proposed successor
        GameStates (pacman.py) and returns a number, where higher numbers are better.

        The code below extracts some useful information from the state, like the
        remaining food (new_food) and Pacman position after moving (new_pos).
        new_scared_times holds the number of moves that each ghost will remain
        scared because of Pacman having eaten a power pellet.

        Print out these variables to see what you're getting, then combine them
        to create a masterful evaluation function.
        """
        # Useful information you can extract from a GameState (pacman.py)
        successor_game_state = current_game_state.generate_pacman_successor(action)
        new_pos = successor_game_state.get_pacman_position()
        new_food = successor_game_state.get_food()
        new_ghost_states = successor_game_state.get_ghost_states()
        new_scared_times = [ghostState.scared_timer for ghostState in new_ghost_states]
        
        "*** YOUR CODE HERE ***"
        score = successor_game_state.get_score()

        # Closer food gives a bigger bonus
        food_list = new_food.as_list()
        if food_list:
            nearest_food = min(manhattan_distance(new_pos, food) for food in food_list)
            score += 1.0 / nearest_food

        # Heavy penalty for ending up next to (or on) an active ghost
        for ghost_state, scared_time in zip(new_ghost_states, new_scared_times):
            ghost_dist = manhattan_distance(new_pos, ghost_state.get_position())
            if scared_time == 0 and ghost_dist <= 1:
                score -= 500

        # Discourage standing still
        if action == Directions.STOP:
            score -= 10

        return score

def score_evaluation_function(current_game_state):
    """
    This default evaluation function just returns the score of the state.
    The score is the same one displayed in the Pacman GUI.

    This evaluation function is meant for use with adversarial search agents
    (not reflex agents).
    """
    return current_game_state.get_score()

class MultiAgentSearchAgent(Agent):
    """
    This class provides some common elements to all of your
    multi-agent searchers.  Any methods defined here will be available
    to the MinimaxPacmanAgent, AlphaBetaPacmanAgent & ExpectimaxPacmanAgent.

    You *do not* need to make any changes here, but you can if you want to
    add functionality to all your adversarial search agents.  Please do not
    remove anything, however.

    Note: this is an abstract class: one that should not be instantiated.  It's
    only partially specified, and designed to be extended.  Agent (game.py)
    is another abstract class.
    """

    def __init__(self, eval_fn='score_evaluation_function', depth='2'):
        super().__init__()
        self.index = 0 # Pacman is always agent index 0
        self.evaluation_function = util.lookup(eval_fn, globals())
        self.depth = int(depth) 

class MinimaxAgent(MultiAgentSearchAgent):
    """
    Your minimax agent (question 2)
    """

    def get_action(self, game_state):
        """
        Returns the minimax action from the current game_state using self.depth
        and self.evaluation_function.

        Here are some method calls that might be useful when implementing minimax.

        game_state.get_legal_actions(agent_index):
        Returns a list of legal actions for an agent
        agent_index=0 means Pacman, ghosts are >= 1

        game_state.generate_successor(agent_index, action):
        Returns the successor game state after an agent takes an action

        game_state.get_num_agents():
        Returns the total number of agents in the game

        game_state.is_win():
        Returns whether or not the game state is a winning state

        game_state.is_lose():
        Returns whether or not the game state is a losing state
        """
        "*** YOUR CODE HERE ***"
        # Track the best move found so far
        best_value, best_action = float('-inf'), None

        # Try every legal move for Pacman (agent 0)
        for action in game_state.get_legal_actions(0):
            successor = game_state.generate_successor(0, action)
            # Ghosts move next, so start the recursion with agent 1 at depth 0
            value = self.minimax(successor, 0, 1)
            # Keep the move with the highest minimax value
            if value > best_value:
                best_value, best_action = value, action

        return best_action

    def minimax(self, state, depth, agent_index):
        """
        Returns the minimax value of state.

        depth is the number of full plies (Pacman + all ghosts) already searched,
        and agent_index is the agent whose turn it is (0 = Pacman, >= 1 = ghosts).
        """
        # Stop at a terminal state or the depth limit and evaluate the state
        if state.is_win() or state.is_lose() or depth == self.depth:
            return self.evaluation_function(state)

        actions = state.get_legal_actions(agent_index)
        if not actions:
            return self.evaluation_function(state)

        # After the last ghost, control returns to Pacman one ply deeper
        next_agent = (agent_index + 1) % state.get_num_agents()
        next_depth = depth + 1 if next_agent == 0 else depth

        values = [self.minimax(state.generate_successor(agent_index, action), next_depth, next_agent)
                  for action in actions]
        # Pacman maximizes, the ghosts minimize
        return max(values) if agent_index == 0 else min(values)


class AlphaBetaAgent(MultiAgentSearchAgent):
    """
    Your minimax agent with alpha-beta pruning (question 3)
    """

    def get_action(self, game_state):
        """
        Returns the minimax action using self.depth and self.evaluation_function
        """
        "*** YOUR CODE HERE ***"
        # alpha: best value Pacman can guarantee, beta: best value the ghosts can guarantee
        alpha, beta = float('-inf'), float('inf')
        best_value, best_action = float('-inf'), None

        # The root is a max node: try every legal move for Pacman (agent 0)
        for action in game_state.get_legal_actions(0):
            successor = game_state.generate_successor(0, action)
            # Ghosts move next, so start the recursion with agent 1 at depth 0
            value = self.alphabeta(successor, 0, 1, alpha, beta)
            # Keep the move with the highest value
            if value > best_value:
                best_value, best_action = value, action
            # Later branches can be pruned against the best value found so far
            alpha = max(alpha, best_value)

        return best_action

    def alphabeta(self, state, depth, agent_index, alpha, beta):
        """
        Returns the minimax value of state, skipping branches that cannot
        change the result (alpha-beta pruning).

        depth is the number of full plies (Pacman + all ghosts) already searched,
        and agent_index is the agent whose turn it is (0 = Pacman, >= 1 = ghosts).
        alpha is the best value Pacman can already guarantee higher up the tree,
        and beta is the best value the ghosts can already guarantee.
        """
        # Stop at a terminal state or the depth limit and evaluate the state
        if state.is_win() or state.is_lose() or depth == self.depth:
            return self.evaluation_function(state)

        actions = state.get_legal_actions(agent_index)
        if not actions:
            return self.evaluation_function(state)

        # After the last ghost, control returns to Pacman one ply deeper
        next_agent = (agent_index + 1) % state.get_num_agents()
        next_depth = depth + 1 if next_agent == 0 else depth

        if agent_index == 0:
            # Max node (Pacman)
            value = float('-inf')
            for action in actions:
                successor = state.generate_successor(agent_index, action)
                value = max(value, self.alphabeta(successor, next_depth, next_agent, alpha, beta))
                # The ghosts above already have a better option, so prune
                if value > beta:
                    return value
                alpha = max(alpha, value)
            return value

        # Min node (ghost)
        value = float('inf')
        for action in actions:
            successor = state.generate_successor(agent_index, action)
            value = min(value, self.alphabeta(successor, next_depth, next_agent, alpha, beta))
            # Pacman above already has a better option, so prune
            if value < alpha:
                return value
            beta = min(beta, value)
        return value


class ExpectimaxAgent(MultiAgentSearchAgent):
    """
      Your expectimax agent (question 4)
    """

    def get_action(self, game_state):
        """
        Returns the expectimax action using self.depth and self.evaluation_function

        All ghosts should be modeled as choosing uniformly at random from their
        legal moves.
        """
        "*** YOUR CODE HERE ***"
        util.raise_not_defined()

def better_evaluation_function(current_game_state):
    """
    Your extreme ghost-hunting, pellet-nabbing, food-gobbling, unstoppable
    evaluation function (question 5).

    DESCRIPTION: <write something here so we know what you did>
    """
    "*** YOUR CODE HERE ***"
    util.raise_not_defined()
    


# Abbreviation
better = better_evaluation_function
