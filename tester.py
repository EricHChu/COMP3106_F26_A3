from assignment3 import td_qlearning
import os
import csv
from pathlib import Path

path = os.getcwd()

print(path)

exampleDir = path + "/Examples/"

example3Dir = exampleDir + "Example0/Trials"

example3qs = Path(exampleDir) / "Example0" / "qvalue_tests.csv"

with open(example3qs, 'r') as file:
    reader = csv.reader(file)
    qvals = list(reader)

#print(qvals)

model = td_qlearning(example3Dir)

model.printQ()

for state, action, answer in qvals:
    q = model.qvalue(state, action)
    if q != float(answer):
        print(state, action, q, answer)