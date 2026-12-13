"""
Intelligence    StudyHours    Difficulty
       \             |           /

                    Grade 
                      |
                    Pass


Conditional Probability Table 
Grade	Pass = Yes	 Pass = No
A	    0.95	     0.05
B	    0.80	     0.20
C	    0.50	     0.50
"""

from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

model = DiscreteBayesianNetwork([
    ("I", "G"),
    ("S", "G"),
    ("D", "G"),
    ("G", "P")
])

cpd_I = TabularCPD(
    "I", 2,
    [[0.7], [0.3]],
    state_names={"I": ["High", "Low"]}
)

cpd_S = TabularCPD(
    "S", 2,
    [[0.6], [0.4]],
    state_names={"S": ["Sufficient", "Insufficient"]}
)

cpd_D = TabularCPD(
    "D", 2,
    [[0.4], [0.6]],
    state_names={"D": ["Hard", "Easy"]}
)

cpd_G = TabularCPD(
    "G", 3,
    [
        [0.50, 0.80, 0.25, 0.50, 0.20, 0.45, 0.05, 0.20],
        [0.35, 0.15, 0.45, 0.35, 0.45, 0.40, 0.35, 0.50],
        [0.15, 0.05, 0.30, 0.15, 0.35, 0.15, 0.60, 0.30]
    ],
    evidence=["I", "S", "D"],
    evidence_card=[2, 2, 2],
    state_names={
        "G": ["A", "B", "C"],
        "I": ["High", "Low"],
        "S": ["Sufficient", "Insufficient"],
        "D": ["Hard", "Easy"]
    }
)

cpd_P = TabularCPD(
    "P", 2,
    [[0.95, 0.80, 0.50],
     [0.05, 0.20, 0.50]],
    evidence=["G"],
    evidence_card=[3],
    state_names={
        "P": ["Yes", "No"],
        "G": ["A", "B", "C"]
    }
)

model.add_cpds(cpd_I, cpd_S, cpd_D, cpd_G, cpd_P)

print("Model Valid:", model.check_model())

inference = VariableElimination(model)

result1 = inference.query(
    variables=["P"],
    evidence={
        "S": "Sufficient",
        "D": "Hard"
    }
)

print("\nProbability of Passing:")
print(result1)

result2 = inference.query(
    variables=["I"],
    evidence={"P": "Yes"}
)

print("\nIntelligence given Pass:")
print(result2)



#Q1: P(P=Yes|S=Sufficient,D=Hard) = 79.85%
#Q2: P(I=High|P=Yes) = 72.47%
