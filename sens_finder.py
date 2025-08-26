import time
import math

# --- Data Collection ---

def get_user_inputs():
    """Gets hardware info from the user."""
    print("--- Hardware Setup ---")
    while True:
        try:
            dpi = int(input("Enter your mouse DPI: "))
            if dpi > 0:
                break
            else:
                print("DPI must be a positive number.")
        except ValueError:
            print("Invalid input. Please enter a number for DPI.")
            
    # In a real tool, we might try to get this automatically,
    # but for now, we'll ask the user.
    while True:
        try:
            monitor_size = float(input("Enter your monitor size in inches: "))
            if monitor_size > 0:
                break
            else:
                print("Monitor size must be a positive number.")
        except ValueError:
            print("Invalid input. Please enter a number for monitor size.")

    return dpi, monitor_size

# --- Testing Simulation (Conceptual) ---

def run_performance_tests():
    """Simulates performance tests and returns conceptual results."""
    print("\n--- Starting Performance Tests (2 minutes) ---")
    
    # In a real GUI app, this would be a visual test.
    # Here, we'll just simulate it with placeholders.
    print("Prepare for the tracking and flicking tests...")
    time.sleep(5) # Give the user time to get ready

    # Placeholder for test results. In a real app, you'd collect this data.
    # Let's imagine the user overshot targets 60% of the time.
    # And their average tracking accuracy was 75%.
    test_results = {
        "overshoot_percentage": 0.60, # 60% of flicks overshot the target
        "tracking_accuracy": 0.75     # 75% accuracy
    }
    
    print("Test complete!")
    return test_results

# --- Calculation Engine ---

def calculate_sensitivity(dpi, test_results, current_sens=0.5):
    """Calculates a new sensitivity based on test performance."""
    print("\n--- Calculating Optimal Sensitivity ---")
    
    # This is a simple starting algorithm. It can be refined.
    overshoot_bias = test_results["overshoot_percentage"] - 0.5 # Positive if overshooting, negative if undershooting
    
    # Let's define a correction factor. The more they overshoot, the more we lower the sensitivity.
    # We'll make this a simple linear adjustment for now.
    correction_factor = 1.0 - (overshoot_bias * 0.2) # The 0.2 is a tuning value
    
    new_sens = current_sens * correction_factor
    
    # Calculate eDPI
    edpi = new_sens * dpi
    
    return new_sens, edpi

# --- Main Program ---

if __name__ == "__main__":
    dpi_input, monitor_input = get_user_inputs()
    
    # We'll assume a starting sensitivity for the user to "test" with.
    # In a real tool, you might ask for their current one.
    print(f"\nFor the test, please set your Valorant sensitivity to 0.5 (this is a baseline).")
    
    results = run_performance_tests()
    
    recommended_sens, recommended_edpi = calculate_sensitivity(dpi_input, results)
    
    print("\n--- Recommended Settings ---")
    print(f"Recommended In-Game Sensitivity: {recommended_sens:.3f}")
    print(f"Recommended eDPI: {recommended_edpi:.0f}")

    if recommended_sens < 0.5:
        print("\nAnalysis: Your performance suggests a lower sensitivity for better control.")
    else:
        print("\nAnalysis: Your performance suggests a higher sensitivity might be beneficial.")