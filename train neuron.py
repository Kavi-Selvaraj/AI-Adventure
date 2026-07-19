import random

# Candidate Information
knowledge = 8
problem_solving = 9
communication = 7

# Random Weights
weight_knowledge = random.uniform(-1, 1)
weight_problem = random.uniform(-1, 1)
weight_communication = random.uniform(-1, 1)

# Random Bias
bias = random.uniform(-1, 1)

# Show Random Values
print("Knowledge Weight:", weight_knowledge)
print("Problem Weight:", weight_problem)
print("Communication Weight:", weight_communication)
print("Bias:", bias)

# Weighted Sum
score = (
    knowledge * weight_knowledge +
    problem_solving * weight_problem +
    communication * weight_communication
)

# Add Bias
score = score + bias

# ReLU Activation
if score < 0:
    output = 0
else:
    output = score

# Final Output
print("\nNeuron Output:", output)