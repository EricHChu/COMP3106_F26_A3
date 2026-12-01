from assignment3 import td_qlearning
import os
import csv
from pathlib import Path

path = os.getcwd()

for i in range(4):
    print("-----------------Example" + str(i) + "-------------------")

    exampleDir = path + "/Examples/Example" + str(i) + "/"

    exampleTrialsDir = exampleDir + "Trials"

    exampleQs = Path(exampleDir) / "qvalue_tests.csv"

    examplePs = Path(exampleDir) / "policy_tests.csv"

    with open(exampleQs, 'r') as file:
        reader = csv.reader(file)
        qvals = list(reader)

    with open(examplePs, 'r') as file:
        reader = csv.reader(file)
        ps = list(reader)

    model = td_qlearning(exampleTrialsDir)

    #model.printQ()

    print("------- Q-Value Errors:")

    for state, action, answer in qvals:
        q = model.qvalue(state, action)
        if q != float(answer):
            print(state, action, q, answer)

    print("------- Policy Errors:")

    for state, answer in ps:
        policy = model.policy(state)
        if type(policy) != int:
            print("what")
        if str(policy) != answer:
            print(state, policy, answer)