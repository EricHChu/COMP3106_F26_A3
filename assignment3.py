
class td_qlearning:
    def __init__(self, directory, alpha = 0.10, gamma = 0.90):
        # directory is the path to a directory containing trials through state space
        # alpha is the learning rate in td-update
        # gamma is the discount factor in the Bellman equation (and hence in the td-update)
        # Return nothing
    
    def qvalue(self, state, action):
        # state is a string representation of a state
        # action is an integer representation of an action
        # Return the q-value for the state-action pair
        return q

    def policy(self, state):
        # state is a string representation of a state
        # # Return the optimal action (as an integer) under the learned policy
        return a