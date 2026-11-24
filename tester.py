from assignment3 import td_qlearning
import os

path = os.getcwd()

print(path)

exampleDir = path + "/Examples/"

example1Dir = exampleDir + "Example1/"

model = td_qlearning(example1Dir)