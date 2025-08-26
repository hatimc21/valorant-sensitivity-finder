# sensitivity_calculator.py

def calculate_new_sensitivity(dpi, test_results, current_sens=0.4):
    """
    Calculates a new sensitivity based on test performance.
    
    Args:
        dpi (int): The user's mouse DPI.
        test_results (dict): A dictionary containing performance metrics.
        current_sens (float): The baseline sensitivity used for the test.

    Returns:
        tuple: A tuple containing (new_sensitivity, new_edpi).
    """
    print("\n--- Calculating Optimal Sensitivity ---")
    
    # A simple algorithm: if overshoot_percentage is > 0.5, the user is overshooting.
    # We create a 'bias' to see which direction they tend to go.
    # Positive bias means overshooting, negative means undershooting.
    overshoot_bias = test_results.get("overshoot_percentage", 0.5) - 0.5
    
    # Define a correction factor. The higher the bias, the stronger the correction.
    # The '0.2' is a tuning value; a higher value means stronger sensitivity changes.
    correction_factor = 1.0 - (overshoot_bias * 0.2)
    
    new_sens = current_sens * correction_factor
    new_edpi = new_sens * dpi
    
    return new_sens, new_edpi