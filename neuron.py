# -----------------------------
# Our First Artificial Neuron
# -----------------------------

# Candidate scores (Inputs)
knowledge = 8
problem_solving = 9
communication = 7

# Weights (Importance)
weight_knowledge = 0.9
weight_problem = 0.8
weight_communication = 0.5

# Bias
bias = -5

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

# Result
print("Neuron Output:", output)