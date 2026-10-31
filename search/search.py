# search.py
# ---------
# Licensing Information:  You are free to use or extend these projects for
# educational purposes provided that (1) you do not distribute or publish
# solutions, (2) you retain this notice, and (3) you provide clear
# attribution to UC Berkeley, including a link to http://ai.berkeley.edu.
# 
# # Attribution Information: The Pacman AI projects were developed at UC Berkeley.
# The core projects and autograders were primarily created by John DeNero
# (denero@cs.berkeley.edu) and Dan Klein (klein@cs.berkeley.edu).
# Student side autograding was added by Brad Miller, Nick Hay, and
# Pieter Abbeel (pabbeel@cs.berkeley.edu).


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in search_agents.py).
"""
import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in obj-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def get_start_state(self):
        """
        Returns the start state for the search problem.
        """
        util.raise_not_defined()

    def is_goal_state(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raise_not_defined()

    def get_successors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raise_not_defined()

    def get_cost_of_actions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raise_not_defined()


def tiny_maze_search(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

# def addSuccessors(problem, addCost=True):

class SearchNode:
    def __init__(self, parent, node_info):
        """
            parent: parent SearchNode.

            node_info: tuple with three elements => (coord, action, cost)

            coord: (x,y) coordinates of the node position

            action: Direction of movement required to reach node from
            parent node. Possible values are defined by class Directions from
            game.py

            cost: cost of reaching this node from the starting node.
        """

        self.__state = node_info[0]
        self.action = node_info[1]
        self.cost = node_info[2] if parent is None else node_info[2] + parent.cost
        self.parent = parent

    # The coordinates of a node cannot be modified, se we just define a getter.
    # This allows the class to be hashable.
    @property
    def state(self):
        return self.__state

    def get_path(self):
        path = []
        current_node = self
        while current_node.parent is not None:
            path.append(current_node.action)
            current_node = current_node.parent
        path.reverse()
        return path
    
    # Consider 2 nodes to be equal if their coordinates are equal (regardless of everything else)
    # def __eq__(self, __o: obj) -> bool:
    #     if (type(__o) is SearchNode):
    #         return self.__state == __o.__state
    #     return False

    # # def __hash__(self) -> int:
    # #     return hash(self.__state)

def depth_first_search(problem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.get_start_state())
    print("Is the start a goal?", problem.is_goal_state(problem.get_start_state()))
    print("Start's successors:", problem.get_successors(problem.get_start_state()))
    """

    frontier = util.Stack()  #LIFO: explores the deepest nodes first
    explored = set()  #prevents cycles and repeated expansions

    initial_node = SearchNode(None, (problem.get_start_state(), None, 0))
    frontier.push(initial_node)  #stores the initial node

    while not frontier.is_empty():
        node = frontier.pop()  #removes the last node added

        #skip states that were already explored
        if node.state in explored:
            continue
        explored.add(node.state)

        if problem.is_goal_state(node.state):
            return node.get_path()  #returns the actions to reach the goal

        for successor, action, cost in problem.get_successors(node.state):
            child_node = SearchNode(node, (successor, action, cost))
            frontier.push(child_node)  #adds the child to the stack
    return []  #solution not found



def breadth_first_search(problem):
    """Search the shallowest nodes in the search tree first."""
    frontier = util.Queue()  #FIFO: explores the shallowest node first
    explored = set()  #states already expanded, avoids repeating them

    initial_node = SearchNode(None, (problem.get_start_state(), None, 0))
    frontier.push(initial_node)  #start the search from the initial state

    while not frontier.is_empty():
        node = frontier.pop()  #takes the oldest node added (closest to the start)

        #skip states that were already explored
        if node.state in explored:
            continue
        explored.add(node.state)

        if problem.is_goal_state(node.state):
            return node.get_path()  #returns the actions to reach the goal

        #add all neighbours to the back of the queue, they will be explored level by level
        for successor, action, cost in problem.get_successors(node.state):
            child_node = SearchNode(node, (successor, action, cost))
            frontier.push(child_node)
    return []  #solution not found


def uniform_cost_search(problem):
    """Search the node of least total cost first."""
    frontier = util.PriorityQueue()  #expands the node with the lowest path cost g(n) first
    explored = set()  #states already expanded, avoids repeating them

    initial_node = SearchNode(None, (problem.get_start_state(), None, 0))
    frontier.push(initial_node, 0)  #the start node has cost 0

    while not frontier.is_empty():
        node = frontier.pop()  #takes the cheapest node found so far

        #skip states that were already explored
        if node.state in explored:
            continue
        explored.add(node.state)

        if problem.is_goal_state(node.state):
            return node.get_path()  #returns the actions to reach the goal

        for successor, action, cost in problem.get_successors(node.state):
            child_node = SearchNode(node, (successor, action, cost))
            #priority = total cost from the start to this successor
            frontier.push(child_node, node.cost + cost)

    return []  #solution not found


def null_heuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def a_star_search(problem, heuristic=null_heuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    frontier = util.PriorityQueue()  #expands the node with the lowest f(n) = g(n) + h(n)
    explored = set()  #states already expanded, avoids repeating them

    initial_node = SearchNode(None, (problem.get_start_state(), None, 0))
    frontier.push(initial_node, heuristic(initial_node.state, problem))  #g = 0, so f = h

    while not frontier.is_empty():
        node = frontier.pop()  #takes the most promising node (lowest f)

        #skip states that were already explored
        if node.state in explored:
            continue
        explored.add(node.state)

        if problem.is_goal_state(node.state):
            return node.get_path()  #returns the actions to reach the goal

        for successor, action, cost in problem.get_successors(node.state):
            child_node = SearchNode(node, (successor, action, cost))
            #g(n): real cost so far + h(n): estimated cost to the goal
            priority = node.cost + cost + heuristic(successor, problem)
            frontier.push(child_node, priority)

    return []  #solution not found



# Abbreviations
bfs = breadth_first_search
dfs = depth_first_search
astar = a_star_search
ucs = uniform_cost_search
