import random
import csv
from pathlib import Path

class td_qlearning:
  
    #Learning Here
    def __init__(self, directory, alpha = 0.10, gamma = 0.90):
        self.q = {}
        dir = Path(directory)
        trials = [f.name for f in dir.glob("*.csv")]
        for trial in trials:
            with open(dir / trial, 'r') as file:
                reader = csv.reader(file)
                data = list(reader)
        
            #Data is a 2d array where each row is a row in the csv
            #And each row is [state,action]
            for state, action in data:
                #train here
                pass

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
            return 0
        
        if action not in self.q[state]:
            return 0
        
        # Return the q-value for the state-action pair
        return self.q[state][action]

    #Return learned policy
    def policy(self, state):
        # state is a string representation of a state
        if state not in self.q:
            return random.randint(1,3)
        # Return the optimal action (as an integer) under the learned policy
        
        return max(self.q[state], key=self.q[state].get)
