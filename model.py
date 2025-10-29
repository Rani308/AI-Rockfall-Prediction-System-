# AI-Based Rockfall Prediction and Alert System Prototype
print("⛏️ AI-Based Rockfall Prediction and Alert System for Open-Pit Mines ⛏️")
print("-----------------------------------------------------------")

# Get input data from user (simulating sensor readings)
vibration = float(input("Enter Vibration Level (0.0 - 2.0): "))
tilt = float(input("Enter Tilt Angle (0.0 - 1.5): "))
rainfall = float(input("Enter Rainfall (mm): "))

# Simple AI logic for prediction
risk_score = (vibration * 0.4) + (tilt * 0.4) + (rainfall / 150)

# Determine risk level
if risk_score > 1.2:
    risk = "HIGH ⚠️"
    action = "Evacuate immediately! Inspect slope!"
elif risk_score > 0.7:
    risk = "MEDIUM ⚡"
    action = "Monitor area closely. Restrict equipment."
else:
    risk = "LOW ✅"
    action = "Safe condition. Continue operations."

# Display result
print("\n--- Rockfall Risk Prediction Result ---")
print(f"Vibration: {vibration}")
print(f"Tilt: {tilt}")
print(f"Rainfall: {rainfall} mm")
print(f"Predicted Risk Level: {risk}")
print(f"Suggested Action: {action}")
print("----------------------------------------")
