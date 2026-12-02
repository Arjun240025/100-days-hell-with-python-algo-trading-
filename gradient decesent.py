import numpy as np
import matplotlib.pyplot as plt
from sklearn.datasets import make_regression
from sklearn.linear_model import LinearRegression

# ==========================================
# 1. GENERATE SYNTHETIC DATASET
# ==========================================
# Creates a simple 2D dataset with 4 data points (samples) and 1 input feature.
# noise=80 adds random spread so the points don't fall on a perfectly straight line.
# random_state=13 ensures you get the exact same random numbers every time you run it.
X, y = make_regression(
    n_samples=4, 
    n_features=1, 
    n_informative=1, 
    n_targets=1, 
    noise=80, 
    random_state=13
)

# ==========================================
# 2. ORDINARY LEAST SQUARES (OLS) BENCHMARK
# ==========================================
# OLS finds the exact optimal line directly using linear algebra (Closed-Form Solution).
# We use this as our "ground truth" to check if our Gradient Descent reaches the right answer.
reg = LinearRegression()
reg.fit(X, y)

print(f"OLS Optimal Slope (m): {reg.coef_[0]:.2f}")       # ~78.35
print(f"OLS Optimal Intercept (b): {reg.intercept_:.2f}") # ~26.16

# ==========================================
# 3. MANUAL GRADIENT DESCENT (STEP-BY-STEP)
# ==========================================
# Line Equation: y_pred = m * X + b
# Here, we freeze the slope 'm' at the optimal value (78.35) to simplify the problem,
# and we only try to find the best y-intercept 'b' starting from a bad guess (b = 0).
m = 78.35
b = 0

# Initial prediction using our starting guess (b = 0)
y_pred_initial = ((m * X) + b).reshape(4)

# Plot the data points, the ideal OLS line, and our initial bad guess
plt.figure(figsize=(8, 5))
plt.scatter(X, y, label='Actual Data')
plt.plot(X, reg.predict(X), color='red', label='OLS (Ideal Fit)')
plt.plot(X, y_pred_initial, color='#00a65a', label='Initial Guess (b = 0)')
plt.title("Step 1: OLS vs Initial Guess")
plt.legend()
plt.show()

# --- Iteration 1 ---
# Loss Function (Sum of Squared Errors): L = sum((y - y_pred)^2) = sum((y - m*X - b)^2)
# Gradient (Derivative of Loss with respect to 'b'): dL/db = -2 * sum(y - m*X - b)
# Note: X.ravel() flattens X from a 2D column [[x1], [x2]] into a 1D array [x1, x2] to match 'y'.
loss_grad = -2 * np.sum(y - m * X.ravel() - b)

# Learning Rate (lr): Controls how big of a step we take downhill.
lr = 0.1

# Step Size: How much we need to adjust 'b'
step_size = loss_grad * lr

# Update Rule: b_new = b_old - (lr * gradient)
# We subtract because the gradient points uphill (increasing error), and we want to go downhill.
b = b - step_size
print(f"After Iteration 1 -> Gradient: {loss_grad:.2f}, New b: {b:.2f}")

# --- Iteration 2 & 3 (Continuing the manual updates) ---
# Repeating the exact same gradient calculation and update rule moves 'b' closer to ~26.16
for step in range(2, 4):
    loss_grad = -2 * np.sum(y - m * X.ravel() - b)
    step_size = loss_grad * lr
    b = b - step_size
    print(f"After Iteration {step} -> Gradient: {loss_grad:.2f}, New b: {b:.2f}")

# ==========================================
# 4. AUTOMATED GRADIENT DESCENT LOOP (EPOCHS)
# ==========================================
# Now we start from a much worse guess (b = -100) and let a loop run 100 times (epochs)
# with a smaller learning rate (0.01) to watch the line gradually climb into place.
b = -100
m = 78.35
lr = 0.01
epochs = 100

plt.figure(figsize=(8, 5))
plt.scatter(X, y, color='black', zorder=5, label='Actual Data')

for i in range(epochs):
    # 1. Calculate the slope of the error curve at current 'b'
    loss_grad = -2 * np.sum(y - m * X.ravel() - b)
    
    # 2. Take a small step in the opposite direction of the gradient
    b = b - (lr * loss_grad)
    
    # 3. Calculate the new line predictions with the updated 'b'
    y_pred = m * X + b
    
    # Plot every 10th line so the graph stays readable and shows progression
    if i % 10 == 0:
        plt.plot(X, y_pred, alpha=0.5, label=f'Epoch {i} (b={b:.1f})')

# Plot the final converged line
plt.plot(X, y_pred, color='red', linewidth=2, label=f'Final Epoch {epochs} (b={b:.2f})')
plt.title("Gradient Descent Convergence Over 100 Epochs")
plt.legend()
plt.show()
