import random
import csv
from pathlib import Path

class td_qlearning:

  #Learning Here
  def __init__(self, directory, alpha = 0.10, gamma = 0.90):
    self.q = {}
    dir = Path(directory)
    trials = [f.name for f in dir.glob("*.csv")]
    data = []
    for trial in trials:
      with open(dir / trial, 'r') as file:
        reader = csv.reader(file)
        data.append(list(reader))
      #Data is a 2d array where each row is a row in the csv
      #And each row is [state,action]
    lastUpdate = float('inf')
    currentUpdate = float('-inf')
    convergence = False
    #while (abs(lastUpdate - currentUpdate) > 0.00000000000000000000000000001):
    #while currentUpdate != lastUpdate:
    while not convergence:
      convergence = True
      lastUpdate = currentUpdate
      currentUpdate = 0
      for trial in data:
        for i in range(len(trial) - 1):
          state, action = trial[i]
          #if state == "5/5/3/-": print("Seen")
          #train here
          #Q(s,a) <- Q(s,a) + a[R(s, a, a') + gamma * max(Q(s', a')) - Q(s,a)]
          #print(state)
          '''if state not in self.q:
            rs = self.reward(state)
            self.q[state] = {'1': rs, '2': rs, '3': rs, '-': rs}'''
          if state not in self.q:
            self.q[state] = {}
          if action not in self.q[state]:
            self.q[state][action] = self.reward(state)
          #print(state, action)
          nextState, nextAction = trial[i + 1]
          if nextState not in self.q:
            rs = self.reward(nextState)
            self.q[nextState] = {}
          if nextAction not in self.q[nextState]:
            self.q[nextState][nextAction] = self.reward(nextState)
          update = self.reward(state) + (gamma * self.q[nextState][self.policy(nextState)]) - self.q[state][action]
          lastQ = self.q[state][action]
          self.q[state][action] += alpha * update
          if lastQ != self.q[state][action]:
            convergence = False
          currentUpdate += alpha * update
      #print("Update: ", currentUpdate)
      #print(self.printQ())

    # directory is the path to a directory containing trials through state space
    # alpha is the learning rate in td-update
    # gamma is the discount factor in the Bellman equation (and hence in the td-update)
    # Return nothing
    return

  #Return learned qvalue
  def qvalue(self, state, action):
    # state is a string representation of a state
    # action is an integer representation of an action
    if state not in self.q:
      return self.reward(state)
    if action not in self.q[state]:
      return self.reward(state)
    # Return the q-value for the state-action pair
    return self.q[state][action]

  #Return learned policy
  def policy(self, state):
    # state is a string representation of a state
    if state not in self.q:
      return random.randint(1,3)
    # Return the optimal action (as an integer) under the learned policy
    return max(self.q[state], key=self.q[state].get)

  def reward(self, state):
    state = state.split('/')
    if state[3] == '-':
      return 0
    if state[3] == 'O':
      return -1 * int(state[1])
    return int(state[1])

  def updateState(self, state, action):
    stateArr = state.split('/')
    if action == '-':
      return state
    stateArr[1] = str(int(stateArr[1]) + int(action))
    stateArr[0] = str(int(stateArr[0]) - int(action))
    if stateArr[0] == '1':
      stateArr[3] = "A"
      stateArr[1] = str(int(stateArr[0]) + 1)
    if int(stateArr[0]) <= 4:
      stateArr[3] = "O"
      stateArr[1] = str(int(stateArr[0]) + int(stateArr[0]))
    return "/".join(stateArr)

  def printQ(self):
    for state, actions in self.q.items():
      print(state, ':')
      for action, value in actions.items():
        print(action, " : ", value)
