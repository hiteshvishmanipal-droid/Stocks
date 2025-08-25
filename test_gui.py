"""
Simple test script to debug GUI issues
"""

import tkinter as tk
from tkinter import messagebox
import yfinance as yf
from datetime import datetime, timedelta

def test_basic_functionality():
    """Test basic functionality without GUI."""
    print("Testing basic stock data download...")
    
    try:
        # Test data download
        ticker = "AAPL"
        end_date = datetime.now()
        start_date = end_date - timedelta(days=365)
        
        print(f"Downloading {ticker} data...")
        data = yf.download(ticker, start=start_date.strftime('%Y-%m-%d'), 
                          end=end_date.strftime('%Y-%m-%d'), progress=False)
        
        if data.empty:
            print("❌ No data downloaded")
            return False
        
        print(f"✅ Downloaded {len(data)} days of data")
        min_price = float(data['Close'].min())
        max_price = float(data['Close'].max())
        print(f"Price range: ${min_price:.2f} - ${max_price:.2f}")
        
        # Test basic calculations
        current_price = float(data['Close'].iloc[-1])
        print(f"Current price: ${current_price:.2f}")
        
        # Test moving averages
        if len(data) >= 20:
            ma20 = data['Close'].rolling(window=20).mean()
            print(f"MA20: ${float(ma20.iloc[-1]):.2f}")
        
        print("✅ All basic functionality working!")
        return True
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

def test_gui_components():
    """Test GUI components."""
    print("\nTesting GUI components...")
    
    try:
        # Test tkinter
        root = tk.Tk()
        root.withdraw()  # Hide the window
        
        # Test matplotlib
        import matplotlib
        matplotlib.use('TkAgg')
        import matplotlib.pyplot as plt
        
        fig, ax = plt.subplots(1, 1, figsize=(6, 4))
        ax.plot([1, 2, 3], [1, 4, 2])
        ax.set_title("Test Plot")
        plt.close(fig)
        
        root.destroy()
        print("✅ GUI components working!")
        return True
        
    except Exception as e:
        print(f"❌ GUI Error: {e}")
        return False

def run_simple_gui():
    """Run a simple GUI test."""
    print("\nStarting simple GUI test...")
    
    def on_test_click():
        try:
            result_label.config(text="Testing... Please wait")
            root.update()
            
            # Test download
            data = yf.download("AAPL", start="2024-01-01", end="2024-12-31", progress=False)
            
            if not data.empty:
                price = float(data['Close'].iloc[-1])
                result_label.config(text=f"✅ Success! AAPL: ${price:.2f}")
            else:
                result_label.config(text="❌ No data received")
                
        except Exception as e:
            result_label.config(text=f"❌ Error: {str(e)[:50]}...")
    
    root = tk.Tk()
    root.title("Stock App Test")
    root.geometry("400x200")
    
    tk.Label(root, text="Stock Price App Test", font=('Arial', 16, 'bold')).pack(pady=20)
    
    test_btn = tk.Button(root, text="Test Download AAPL Data", 
                        command=on_test_click, bg='blue', fg='white',
                        font=('Arial', 12), padx=20, pady=10)
    test_btn.pack(pady=10)
    
    result_label = tk.Label(root, text="Click button to test", font=('Arial', 10))
    result_label.pack(pady=20)
    
    tk.Label(root, text="If this works, the main app should work too!", 
             font=('Arial', 8), fg='gray').pack(pady=10)
    
    root.mainloop()

if __name__ == "__main__":
    print("🧪 Stock Price Predictor - Diagnostic Test")
    print("=" * 50)
    
    # Test basic functionality
    basic_ok = test_basic_functionality()
    
    # Test GUI components
    gui_ok = test_gui_components()
    
    print("\n" + "=" * 50)
    print("📊 Test Results:")
    print(f"Basic functionality: {'✅ PASS' if basic_ok else '❌ FAIL'}")
    print(f"GUI components: {'✅ PASS' if gui_ok else '❌ FAIL'}")
    
    if basic_ok and gui_ok:
        print("\n🎉 All tests passed! The main GUI should work.")
        print("Would you like to run a simple GUI test? (y/n)")
        
        try:
            choice = input().lower().strip()
            if choice == 'y':
                run_simple_gui()
        except:
            pass
    else:
        print("\n⚠️ Some tests failed. Please check the error messages above.")
        print("\nCommon solutions:")
        print("1. Make sure you have internet connection")
        print("2. Try: pip install --upgrade yfinance matplotlib tkinter")
        print("3. Restart your terminal/command prompt")
