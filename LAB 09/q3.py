"""
         Disease
    /    |    |  \
Fever Cough Fatigue Chills


Prior Probability
Disease	Probability: Flu = 0.3 , Cold = 0.7

Conditional Probability Tables: Fever
Disease	Yes	No
Flu  	0.9	0.1
Cold	0.5	0.5

Cough
Disease	Yes	No
Flu	    0.8	0.2
Cold	0.6	0.4

Fatigue
Disease	Yes	No
Flu	    0.7	0.3
Cold	0.3	0.7

Chills
Disease	Yes	No
Flu 	0.6	0.4
Cold	0.4	0.6

Task 1: Fever = Yes , Cough = Yes
P(Flu|Fever,Cough)

Using Bayes' theorem:
P(Flu|F,C)= P(Flu)P(F|Flu)P(C|Flu) / P(F,C)

Flu: (0.3)(0.9)(0.8)=0.216
Cold: (0.7)(0.5)(0.6)=0.21
Total: 0.216+0.21=0.426

P(Flu|F,C)= 0.216 / 0.426 = 50.70%
P(Cold|F,C)= 0.21 / 0.426 = 49.30%


Task 2
Chills = Yes
P(Flu|Fever,Cough,Chills)
Flu: (0.3)(0.9)(0.8)(0.6) = 0.1296
Cold: (0.7)(0.5)(0.6)(0.4) = 0.084
Total: 0.1296 + 0.084 = 0.2136
Flu: 0.1296 / 0.2136 = 0.6067
Cold: 0.084 / 0.2136 = 0.3933
Flu = 60.67%
Cold = 39.33%


Task 3: 
Disease = Flu
P(Fatigue=Yes|Disease=Flu)
Directly from the CPT:
P(Fatigue=Yes|Flu)=0.7

"""



from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.factors.discrete import TabularCPD
from pgmpy.inference import VariableElimination

model = DiscreteBayesianNetwork([
    ("Disease", "Fever"),
    ("Disease", "Cough"),
    ("Disease", "Fatigue"),
    ("Disease", "Chills")
])

disease = TabularCPD(
    "Disease", 2,
    [[0.3], [0.7]],
    state_names={"Disease": ["Flu", "Cold"]}
)

fever = TabularCPD(
    "Fever", 2,
    [[0.9, 0.5],
     [0.1, 0.5]],
    evidence=["Disease"],
    evidence_card=[2],
    state_names={
        "Fever": ["Yes", "No"],
        "Disease": ["Flu", "Cold"]
    }
)

cough = TabularCPD(
    "Cough", 2,
    [[0.8, 0.6],
     [0.2, 0.4]],
    evidence=["Disease"],
    evidence_card=[2],
    state_names={
        "Cough": ["Yes", "No"],
        "Disease": ["Flu", "Cold"]
    }
)

fatigue = TabularCPD(
    "Fatigue", 2,
    [[0.7, 0.3],
     [0.3, 0.7]],
    evidence=["Disease"],
    evidence_card=[2],
    state_names={
        "Fatigue": ["Yes", "No"],
        "Disease": ["Flu", "Cold"]
    }
)

chills = TabularCPD(
    "Chills", 2,
    [[0.6, 0.4],
     [0.4, 0.6]],
    evidence=["Disease"],
    evidence_card=[2],
    state_names={
        "Chills": ["Yes", "No"],
        "Disease": ["Flu", "Cold"]
    }
)

model.add_cpds(
    disease, fever, cough, fatigue, chills
)

print("Model Valid:", model.check_model())

inference = VariableElimination(model)

print("\nTask 1:")
print(inference.query(
    ["Disease"],
    evidence={"Fever": "Yes", "Cough": "Yes"}
))

print("\nTask 2:")
print(inference.query(
    ["Disease"],
    evidence={
        "Fever": "Yes",
        "Cough": "Yes",
        "Chills": "Yes"
    }
))

print("\nTask 3:")
print(inference.query(
    ["Fatigue"],
    evidence={"Disease": "Flu"}
))
