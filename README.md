# Pacman AI Agents

Classic AI techniques applied to Pacman: **search**, **adversarial search** and **reinforcement learning**. Coursework for the *Artificial Intelligence* course at Universitat Pompeu Fabra (2026), based on the UC Berkeley CS188 Pacman projects.

| Project | Folder | What we implemented |
|---|---|---|
| 1. Search | [`search/`](search) | Depth-first, breadth-first, uniform-cost and A* graph search; the corners problem and admissible heuristics for it and for eating all the food |
| 2. Multi-agent search | [`multiagent/`](multiagent) | A reflex agent with its own evaluation function, Minimax and Alpha-Beta pruning for any number of ghosts |
| 3. Reinforcement learning | [`reinforcement/`](reinforcement) | Value iteration (batch, asynchronous and prioritised sweeping), Q-learning with ε-greedy exploration and approximate Q-learning with features |

## Where the code is

| File | Content |
|---|---|
| [`search/search.py`](search/search.py) | Generic graph search: DFS, BFS, UCS and A* |
| [`search/search_agents.py`](search/search_agents.py) | Corners problem, corners and food heuristics |
| [`multiagent/multi_agents.py`](multiagent/multi_agents.py) | Reflex agent, Minimax and Alpha-Beta agents |
| [`reinforcement/value_iteration_agents.py`](reinforcement/value_iteration_agents.py) | Value iteration agents |
| [`reinforcement/q_learning_agents.py`](reinforcement/q_learning_agents.py) | Q-learning and approximate Q-learning agents |
| [`reinforcement/analysis.py`](reinforcement/analysis.py) | Parameter choices for the gridworld questions |

The rest of each folder is the course framework (game engine, graphics and autograder).

## How to run

Python 3.8+ with Tk for the graphics. From each folder:

```bash
cd search
python pacman.py -l mediumMaze -p SearchAgent -a fn=astar,heuristic=manhattan_heuristic
python autograder.py

cd ../multiagent
python pacman.py -p AlphaBetaAgent -l minimaxClassic -a depth=3

cd ../reinforcement
python gridworld.py -a value -i 100 -k 10
python pacman.py -p ApproximateQAgent -a extractor=SimpleExtractor -x 50 -n 60 -l mediumGrid
```

## Team

Xavier Gutiérrez Arnau and Martina Puentes.

## Credits

Framework: [UC Berkeley CS188 Intro to AI](https://ai.berkeley.edu) Pacman projects, adapted to Python 3 by the UPF AI course.
