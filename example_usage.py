"""
Example usage of the Stock Price Predictor

This script demonstrates how to use the stock price prediction program
with predefined parameters instead of interactive input.
"""

import sys
import os
from unittest.mock import patch
from stock_price_predictor import main

def run_example_prediction():
    """
    Run an example prediction with predefined inputs.
    """
    # Example inputs: Apple stock from 2020 to 2023
    example_inputs = ['AAPL', '2020-01-01', '2023-12-31']
    
    print("Running example prediction with the following parameters:")
    print(f"Stock Ticker: {example_inputs[0]}")
    print(f"Start Date: {example_inputs[1]}")
    print(f"End Date: {example_inputs[2]}")
    print("-" * 50)
    
    # Mock the input function to provide predefined values
    with patch('builtins.input', side_effect=example_inputs):
        try:
            main()
        except Exception as e:
            print(f"Error running prediction: {e}")
            print("Make sure all required packages are installed:")
            print("pip install -r requirements.txt")

def run_multiple_examples():
    """
    Run predictions for multiple stocks.
    """
    examples = [
        ['AAPL', '2021-01-01', '2023-12-31'],  # Apple
        ['GOOGL', '2021-01-01', '2023-12-31'], # Google
        ['TSLA', '2021-01-01', '2023-12-31'],  # Tesla
    ]
    
    for i, inputs in enumerate(examples, 1):
        print(f"\n{'='*60}")
        print(f"EXAMPLE {i}: {inputs[0]} Stock Prediction")
        print(f"{'='*60}")
        
        with patch('builtins.input', side_effect=inputs):
            try:
                main()
                input("\nPress Enter to continue to next example...")
            except Exception as e:
                print(f"Error with {inputs[0]}: {e}")
                continue

if __name__ == "__main__":
    print("Stock Price Predictor - Example Usage")
    print("=" * 40)
    
    choice = input("Choose an option:\n1. Single example (AAPL)\n2. Multiple examples\n3. Exit\nEnter choice (1-3): ")
    
    if choice == '1':
        run_example_prediction()
    elif choice == '2':
        run_multiple_examples()
    elif choice == '3':
        print("Goodbye!")
    else:
        print("Invalid choice. Please run again and select 1, 2, or 3.")
