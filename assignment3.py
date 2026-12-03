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
      #Data is a list of 2d arrays where each row in the array is a row in the csv
      #And each row is of the form [state,action]

    convergence = False
    iter = 0
    while not convergence and iter < 10000:
      iter += 1
      oldQ = {}
      convergence = True

      #Train all trials
      for trial in data:

        #Train each state/action in the trial
        for i in range(len(trial) - 1):
          state, action = trial[i]

          #Add initial Q(s, a) = r(s)
          if state not in self.q:
            self.q[state] = {}
          if action not in self.q[state]:
            self.q[state][action] = self.reward(state)

          #Add initial Q(s', a') = r(s)
          # Test case q-values suggest the data is trained without initializing all possible a' for s', so it is trained that way
          # Some q-values are negative in the test cases but they are 0 when all a' are initialized to r(s')
          # This is due to the policy always being best at 0 (an action that doesn't lead to losing) but is actually an unseen state
          nextState, nextAction = trial[i + 1]
          if nextState not in self.q:
            self.q[nextState] = {}
          if nextAction not in self.q[nextState]:
            self.q[nextState][nextAction] = self.reward(nextState)

          #Update Q(s,a)
          #Q(s,a) <- Q(s,a) + a[R(s, a, a') + gamma * max(Q(s', a')) - Q(s,a)]
          update = self.reward(state) + (gamma * self.q[nextState][str(self.policy(nextState))]) - self.q[state][action]
          if state not in oldQ:
            oldQ[state] = {}
          if action not in oldQ[state]:
            oldQ[state][action] = self.q[state][action]
          self.q[state][action] += alpha * update

      for state, actions in self.q.items():
        if state not in oldQ:
          coinsLeft = int(state.split('/')[0])
          if coinsLeft != 0:
            convergence = False
            print("STATE NOT FOUND: ", state)
            break
          continue
        for action, qval in actions.items():
          if action not in oldQ[state]:
            convergence = False
            break
          elif qval != oldQ[state][action]:
            convergence = False
            break
        if convergence == False:
          break

    # directory is the path to a directory containing trials through state space
    # alpha is the learning rate in td-update
    # gamma is the discount factor in the Bellman equation (and hence in the td-update)
    # Return nothing
    return

  # Return learned qvalue
  # For Unseen States/Action Pairs: Returns the r(s) of the state
  # The provided Example 0-3 test cases pass with this instead of returning 0/None
  def qvalue(self, state, action):
    # state is a string representation of a state
    # action is an integer representation of an action
    if state not in self.q:
      return self.reward(state)
    if str(action) not in self.q[state]:
      return self.reward(state)
    # Return the q-value for the state-action pair
    return self.q[state][str(action)]

  # Return learned policy
  # For Unseen States/Action Pairs: Returns the highest valid move
  # The provided Example 0-3 test cases assert that the return of an unseen state is the highest valid move
  # Additionally, unseen states are not initialized, so their q-values cannot be considered when finding the policy
  #   - The test cases are true when unseen states have no q-value?? so thats how I implemented it
  def policy(self, state):
    # state is a string representation of a state
    stateArr = state.split('/')
    if state not in self.q:
      return min(3, int(stateArr[0]))
    # Return the optimal action (as an integer) under the learned policy
    policy = max(self.q[state], key=self.q[state].get)
    if policy == '-':
      return '-'
    return int(policy)

  def reward(self, state):
    state = state.split('/')
    if state[3] == '-':
      return 0
    if state[3] == 'O':
      return -1 * int(state[1])
    return int(state[1])

  def printQ(self):
    for state, actions in self.q.items():
      print(state, ':')
      for action, value in actions.items():
        print(action, " : ", value)
