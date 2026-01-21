# search.py
# ---------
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


"""
In search.py, you will implement generic search algorithms which are called by
Pacman agents (in searchAgents.py).
"""

import util

class SearchProblem:
    """
    This class outlines the structure of a search problem, but doesn't implement
    any of the methods (in object-oriented terminology: an abstract class).

    You do not need to change anything in this class, ever.
    """

    def getStartState(self):
        """
        Returns the start state for the search problem.
        """
        util.raiseNotDefined()

    def isGoalState(self, state):
        """
          state: Search state

        Returns True if and only if the state is a valid goal state.
        """
        util.raiseNotDefined()

    def getSuccessors(self, state):
        """
          state: Search state

        For a given state, this should return a list of triples, (successor,
        action, stepCost), where 'successor' is a successor to the current
        state, 'action' is the action required to get there, and 'stepCost' is
        the incremental cost of expanding to that successor.
        """
        util.raiseNotDefined()

    def getCostOfActions(self, actions):
        """
         actions: A list of actions to take

        This method returns the total cost of a particular sequence of actions.
        The sequence must be composed of legal moves.
        """
        util.raiseNotDefined()


def tinyMazeSearch(problem):
    """
    Returns a sequence of moves that solves tinyMaze.  For any other maze, the
    sequence of moves will be incorrect, so only use this for tinyMaze.
    """
    from game import Directions
    s = Directions.SOUTH
    w = Directions.WEST
    return  [s, s, w, s, w, w, s, w]

def depthFirstSearch(problem: SearchProblem):
    """
    Search the deepest nodes in the search tree first.

    Your search algorithm needs to return a list of actions that reaches the
    goal. Make sure to implement a graph search algorithm.

    To get started, you might want to try some of these simple commands to
    understand the search problem that is being passed in:

    print("Start:", problem.getStartState())
    print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    """
    # "*** YOUR CODE HERE ***"
    from util import Stack
    stack = Stack()
    stack.push( (problem.getStartState(),[]) )
    visited = set()
    while not stack.isEmpty():
        current_state = stack.pop()
        if current_state[0] not in visited:
            visited.add(current_state[0])
            if problem.isGoalState(current_state[0]):
                return current_state[1]
            for successor in problem.getSuccessors(current_state[0]):
                new_actions = current_state[1]+[successor[1]]
                stack.push((successor[0], new_actions))
    # actions = []
    # print(stack.pop())
    # print("Start:", problem.getStartState())
    # print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    # print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    # util.raiseNotDefined()

def breadthFirstSearch(problem: SearchProblem):
    """Search the shallowest nodes in the search tree first."""
    # "*** YOUR CODE HERE ***"
    from util import Queue
    queue = Queue()
    queue.push( (problem.getStartState(),[]) )
    visited = set()
    while not queue.isEmpty():
        current_state, actions = queue.pop()
        if current_state not in visited:
            visited.add(current_state)
            if problem.isGoalState(current_state):
                return actions
            for successor in problem.getSuccessors(current_state):
                new_actions = actions+[successor[1]]
                queue.push((successor[0], new_actions))
    # util.raiseNotDefined()

def uniformCostSearch(problem: SearchProblem):
    """Search the node of least total cost first."""
    # "*** YOUR CODE HERE ***"
    # print("Start's successors:", problem.getSuccessors(problem.getStartState()))

    from util import PriorityQueue
    p_queue = PriorityQueue()
    p_queue.push( (problem.getStartState(),[],0) , 0 )
    visited = dict()
    
    while not p_queue.isEmpty():
        current_state, actions, costs = p_queue.pop()
        # print("Visiting:", current_state, "with cost:", costs)
        # break
        # if current_state not in visited or  costs < visited[current_state]:
        if current_state not in visited or costs < visited[current_state]:
            if problem.isGoalState(current_state):
                return actions
            visited[current_state] = costs
            for successor, action, cost in problem.getSuccessors(current_state):
                new_actions = actions + [action]
                new_cost = costs + cost
                p_queue.push((successor, new_actions, new_cost), new_cost)
    #         return actions
    #     # if current_state in visited and visited[current_state] <= costs:
    #     #     continue
    #     if current_state not in visited or costs < visited[current_state]:
    #         if costs >= visited[current_state]:
    #             continue
    #         visited[current_state] = costs
    #         for successor, action, cost in problem.getSuccessors(current_state):
    #             new_actions = actions + [action]
    #             new_cost = costs + cost
    #             p_queue.push((successor, new_actions, new_cost), new_cost)
    # print("Is the start a goal?", problem.isGoalState(problem.getStartState()))
    # print("Start's successors:", problem.getSuccessors(problem.getStartState()))
    # util.raiseNotDefined()

def nullHeuristic(state, problem=None):
    """
    A heuristic function estimates the cost from the current state to the nearest
    goal in the provided SearchProblem.  This heuristic is trivial.
    """
    return 0

def aStarSearch(problem: SearchProblem, heuristic=nullHeuristic):
    """Search the node that has the lowest combined cost and heuristic first."""
    # "*** YOUR CODE HERE ***"
    from util import PriorityQueue
    p_queue = PriorityQueue()
    start_state = problem.getStartState()
    heuristic_value = heuristic(start_state, problem)
    p_queue.push((start_state,[],0) , heuristic_value)
    visited = dict()
    while not p_queue.isEmpty():
        current_state, actions, costs = p_queue.pop()
        if current_state not in visited or costs < visited[current_state]:
            if problem.isGoalState(current_state):
                return actions
            visited[current_state] = costs
            for successor, action, cost in problem.getSuccessors(current_state):
                new_actions = actions + [action]
                new_cost = costs + cost
                h = heuristic(successor, problem)
                f = new_cost + h
                p_queue.push((successor, new_actions, new_cost), f)
    # util.raiseNotDefined()


# Abbreviations
bfs = breadthFirstSearch
dfs = depthFirstSearch
astar = aStarSearch
ucs = uniformCostSearch
