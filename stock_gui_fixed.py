"""
Stock Price Prediction Desktop GUI - FIXED VERSION
A beautiful tkinter interface for stock analysis and prediction
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import pandas as pd
import numpy as np
import yfinance as yf

# Set matplotlib backend before importing pyplot
import matplotlib
matplotlib.use('TkAgg')  # Use TkAgg backend for tkinter compatibility
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

from sklearn.preprocessing import MinMaxScaler
from datetime import datetime, timedelta
import threading
import warnings
warnings.filterwarnings('ignore')

# Set matplotlib style for better appearance
plt.style.use('default')
plt.rcParams['figure.facecolor'] = 'white'
plt.rcParams['axes.facecolor'] = 'white'

class StockPredictorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("📈 Stock Price Predictor - FIXED")
        self.root.geometry("1200x800")
        self.root.configure(bg='#f0f0f0')
        
        # Variables
        self.stock_data = None
        self.currency = "$"
        
        self.setup_ui()
    
    def get_currency_symbol(self, ticker):
        """Get appropriate currency symbol based on ticker."""
        if '.NS' in ticker or '.BO' in ticker:  # Indian stocks
            return '₹'
        elif '.L' in ticker:  # UK stocks
            return '£'
        elif '.DE' in ticker:  # German stocks
            return '€'
        elif '.T' in ticker:  # Japanese stocks
            return '¥'
        else:  # US and other stocks
            return '$'
    
    def safe_float(self, value):
        """Safely convert pandas Series or scalar to float."""
        try:
            if hasattr(value, 'iloc'):
                return float(value.iloc[0])
            else:
                return float(value)
        except:
            return 0.0
    
    def setup_ui(self):
        """Setup the user interface."""
        # Title
        title_frame = tk.Frame(self.root, bg='#2E86AB', height=80)
        title_frame.pack(fill='x', padx=10, pady=5)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(title_frame, text="📈 Stock Price Predictor (Fixed)", 
                              font=('Arial', 24, 'bold'), fg='white', bg='#2E86AB')
        title_label.pack(expand=True)
        
        # Main container
        main_frame = tk.Frame(self.root, bg='#f0f0f0')
        main_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Left panel for inputs
        left_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        left_frame.pack(side='left', fill='y', padx=(0, 5))
        
        # Input section
        input_frame = tk.LabelFrame(left_frame, text="📊 Stock Selection", 
                                   font=('Arial', 12, 'bold'), bg='white', fg='#2E86AB')
        input_frame.pack(fill='x', padx=10, pady=10)
        
        # Stock ticker
        tk.Label(input_frame, text="Stock Ticker:", font=('Arial', 10), bg='white').pack(anchor='w', padx=5, pady=2)
        self.ticker_var = tk.StringVar(value="AAPL")
        ticker_frame = tk.Frame(input_frame, bg='white')
        ticker_frame.pack(fill='x', padx=5, pady=2)
        
        self.ticker_entry = tk.Entry(ticker_frame, textvariable=self.ticker_var, font=('Arial', 10))
        self.ticker_entry.pack(side='left', fill='x', expand=True)
        
        # Comprehensive stock list with BSE stocks
        bse_stocks = [
            # BSE IT Stocks
            "TCS.BO", "INFY.BO", "WIPRO.BO", "HCLTECH.BO", "TECHM.BO", "LTI.BO", "MINDTREE.BO",
            "MPHASIS.BO", "COFORGE.BO", "LTTS.BO", "PERSISTENT.BO", "CYIENT.BO",

            # BSE Banking & Finance
            "HDFCBANK.BO", "ICICIBANK.BO", "SBIN.BO", "KOTAKBANK.BO", "AXISBANK.BO",
            "INDUSINDBK.BO", "FEDERALBNK.BO", "BANDHANBNK.BO", "IDFCFIRSTB.BO", "PNB.BO",
            "BANKBARODA.BO", "CANBK.BO", "UNIONBANK.BO", "INDIANB.BO",

            # BSE Conglomerates & Heavy Industries
            "RELIANCE.BO", "ADANIPORTS.BO", "ADANIENT.BO", "TATAMOTORS.BO", "TATAPOWER.BO",
            "TATASTEEL.BO", "JSWSTEEL.BO", "HINDALCO.BO", "VEDL.BO", "COALINDIA.BO",
            "NTPC.BO", "POWERGRID.BO", "ONGC.BO", "IOC.BO", "BPCL.BO", "GAIL.BO",

            # BSE FMCG & Consumer
            "HINDUNILVR.BO", "ITC.BO", "NESTLEIND.BO", "BRITANNIA.BO", "DABUR.BO",
            "MARICO.BO", "GODREJCP.BO", "COLPAL.BO", "PGHH.BO", "VBL.BO",

            # BSE Pharma & Healthcare
            "SUNPHARMA.BO", "DRREDDY.BO", "CIPLA.BO", "DIVISLAB.BO", "BIOCON.BO",
            "LUPIN.BO", "CADILAHC.BO", "AUROPHARMA.BO", "TORNTPHARM.BO", "GLENMARK.BO",

            # BSE Auto
            "MARUTI.BO", "HYUNDAI.BO", "M&M.BO", "BAJAJ-AUTO.BO", "TVSMOTOR.BO",
            "HEROMOTOCO.BO", "EICHERMOT.BO", "ASHOKLEY.BO", "BHARATFORG.BO",

            # BSE Telecom & Media
            "BHARTIARTL.BO", "IDEA.BO", "RCOM.BO", "ZEEL.BO", "SUNTV.BO",

            # BSE Real Estate & Infrastructure
            "DLF.BO", "GODREJPROP.BO", "OBEROIRLTY.BO", "PRESTIGE.BO", "BRIGADE.BO",
            "L&TFH.BO", "IBREALEST.BO",

            # BSE Retail & E-commerce
            "DMART.BO", "TRENT.BO", "SHOPERSTOP.BO", "ADITYADB1.BO", "FRETAIL.BO"
        ]

        nse_stocks = [
            # NSE IT Stocks
            "TCS.NS", "INFY.NS", "WIPRO.NS", "HCLTECH.NS", "TECHM.NS", "LTI.NS", "MINDTREE.NS",

            # NSE Banking
            "HDFCBANK.NS", "ICICIBANK.NS", "SBIN.NS", "KOTAKBANK.NS", "AXISBANK.NS",

            # NSE Large Cap
            "RELIANCE.NS", "TATAMOTORS.NS", "ITC.NS", "HINDUNILVR.NS", "MARUTI.NS"
        ]

        us_stocks = ["AAPL", "GOOGL", "MSFT", "TSLA", "AMZN", "NVDA", "META", "NFLX"]

        # Combine all stocks
        all_stocks = ["--- BSE STOCKS ---"] + sorted(bse_stocks) + \
                    ["--- NSE STOCKS ---"] + sorted(nse_stocks) + \
                    ["--- US STOCKS ---"] + sorted(us_stocks)

        self.stock_combo = ttk.Combobox(ticker_frame, values=all_stocks, width=15, height=20)
        self.stock_combo.pack(side='right', padx=(5, 0))
        self.stock_combo.bind('<<ComboboxSelected>>', self.on_stock_select)
        
        # Date inputs
        tk.Label(input_frame, text="Start Date:", font=('Arial', 10), bg='white').pack(anchor='w', padx=5, pady=(10, 2))
        self.start_date_var = tk.StringVar(value=(datetime.now() - timedelta(days=365)).strftime('%Y-%m-%d'))
        self.start_date_entry = tk.Entry(input_frame, textvariable=self.start_date_var, font=('Arial', 10))
        self.start_date_entry.pack(fill='x', padx=5, pady=2)
        
        tk.Label(input_frame, text="End Date:", font=('Arial', 10), bg='white').pack(anchor='w', padx=5, pady=(10, 2))
        self.end_date_var = tk.StringVar(value=datetime.now().strftime('%Y-%m-%d'))
        self.end_date_entry = tk.Entry(input_frame, textvariable=self.end_date_var, font=('Arial', 10))
        self.end_date_entry.pack(fill='x', padx=5, pady=2)
        
        # Analyze button
        self.analyze_btn = tk.Button(input_frame, text="🔍 Analyze Stock", 
                                    command=self.analyze_stock, bg='#2E86AB', fg='white',
                                    font=('Arial', 12, 'bold'), relief='raised', bd=3)
        self.analyze_btn.pack(fill='x', padx=5, pady=15)
        
        # Results section
        results_frame = tk.LabelFrame(left_frame, text="📈 Analysis Results", 
                                     font=('Arial', 12, 'bold'), bg='white', fg='#2E86AB')
        results_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        self.results_text = scrolledtext.ScrolledText(results_frame, height=15, font=('Courier', 9))
        self.results_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Right panel for chart
        right_frame = tk.Frame(main_frame, bg='white', relief='raised', bd=2)
        right_frame.pack(side='right', fill='both', expand=True, padx=(5, 0))
        
        chart_frame = tk.LabelFrame(right_frame, text="📊 Stock Chart", 
                                   font=('Arial', 12, 'bold'), bg='white', fg='#2E86AB')
        chart_frame.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Matplotlib figure
        self.fig, (self.ax1, self.ax2) = plt.subplots(2, 1, figsize=(8, 6), facecolor='white')
        self.canvas = FigureCanvasTkAgg(self.fig, chart_frame)
        self.canvas.get_tk_widget().pack(fill='both', expand=True, padx=5, pady=5)
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready to analyze stocks...")
        status_bar = tk.Label(self.root, textvariable=self.status_var, relief='sunken', 
                             anchor='w', bg='#e0e0e0', font=('Arial', 9))
        status_bar.pack(side='bottom', fill='x')
    
    def on_stock_select(self, event):
        """Handle stock selection from dropdown."""
        selected = self.stock_combo.get()
        # Ignore separator lines
        if not selected.startswith("---"):
            self.ticker_var.set(selected)
    
    def update_status(self, message):
        """Update status bar."""
        self.status_var.set(message)
        self.root.update()
    
    def analyze_stock(self):
        """Analyze the selected stock."""
        # Disable button during analysis
        self.analyze_btn.config(state='disabled', text="Analyzing...")
        
        # Run analysis in a separate thread to prevent GUI freezing
        thread = threading.Thread(target=self._analyze_stock_thread)
        thread.daemon = True
        thread.start()
    
    def _analyze_stock_thread(self):
        """Thread function for stock analysis."""
        try:
            ticker = self.ticker_var.get().upper().strip()
            start_date = self.start_date_var.get()
            end_date = self.end_date_var.get()
            
            if not ticker:
                self.root.after(0, lambda: messagebox.showerror("Error", "Please enter a stock ticker symbol."))
                self._reset_button()
                return
            
            # Validate dates
            try:
                datetime.strptime(start_date, '%Y-%m-%d')
                datetime.strptime(end_date, '%Y-%m-%d')
            except ValueError:
                self.root.after(0, lambda: messagebox.showerror("Error", "Please enter valid dates in YYYY-MM-DD format."))
                self._reset_button()
                return
            
            self.update_status(f"Downloading data for {ticker}...")
            self.currency = self.get_currency_symbol(ticker)
            
            # Download data with error handling
            try:
                data = yf.download(ticker, start=start_date, end=end_date, progress=False)
            except Exception as download_error:
                self.root.after(0, lambda: messagebox.showerror("Download Error", f"Failed to download data: {str(download_error)}"))
                self.update_status("Download failed")
                self._reset_button()
                return
            
            if data is None or data.empty:
                self.root.after(0, lambda: messagebox.showerror("Error", f"No data found for ticker {ticker}. Please check the ticker symbol and date range."))
                self.update_status("No data found")
                self._reset_button()
                return
            
            # Check if we have enough data
            if len(data) < 10:
                self.root.after(0, lambda: messagebox.showwarning("Warning", f"Very limited data available ({len(data)} days). Analysis may be inaccurate."))
            
            self.stock_data = data
            self.update_status("Analyzing data...")
            
            # Perform analysis in main thread to avoid GUI issues
            self.root.after(0, lambda: self._complete_analysis(ticker))
            
        except Exception as e:
            error_msg = f"An error occurred: {str(e)}"
            self.root.after(0, lambda: messagebox.showerror("Error", error_msg))
            self.update_status("Error occurred during analysis")
            self._reset_button()
    
    def _reset_button(self):
        """Reset the analyze button."""
        self.root.after(0, lambda: self.analyze_btn.config(state='normal', text="🔍 Analyze Stock"))
    
    def _complete_analysis(self, ticker):
        """Complete the analysis in the main thread."""
        try:
            self.display_analysis(ticker)
            self.plot_charts(ticker)
            self.update_status(f"Analysis complete for {ticker}")
        except Exception as e:
            messagebox.showerror("Analysis Error", f"Error during analysis: {str(e)}")
            self.update_status("Analysis failed")
        finally:
            self.analyze_btn.config(state='normal', text="🔍 Analyze Stock")
    
    def display_analysis(self, ticker):
        """Display analysis results."""
        try:
            data = self.stock_data
            
            if data is None or data.empty:
                self.results_text.delete(1.0, tk.END)
                self.results_text.insert(tk.END, "No data available for analysis.")
                return
            
            # Clear previous results
            self.results_text.delete(1.0, tk.END)
            
            # Basic statistics with safe float conversion
            current_price = self.safe_float(data['Close'].iloc[-1])
            if len(data) > 1:
                prev_price = self.safe_float(data['Close'].iloc[-2])
                price_change = current_price - prev_price
                price_change_pct = (price_change / prev_price) * 100 if prev_price != 0 else 0
            else:
                prev_price = current_price
                price_change = 0
                price_change_pct = 0
            
            min_price = self.safe_float(data['Close'].min())
            max_price = self.safe_float(data['Close'].max())
            avg_price = self.safe_float(data['Close'].mean())
            
            # Calculate returns and volatility
            returns = data['Close'].pct_change().dropna()
            if len(returns) > 0:
                avg_return = self.safe_float(returns.mean())
                volatility = self.safe_float(returns.std())
                best_day = self.safe_float(returns.max())
                worst_day = self.safe_float(returns.min())
            else:
                avg_return = volatility = best_day = worst_day = 0
            
            # Moving averages for prediction
            if len(data) >= 20:
                ma20 = data['Close'].rolling(window=20).mean()
                last_ma20 = self.safe_float(ma20.iloc[-1])
            else:
                last_ma20 = current_price
            
            if len(data) >= 50:
                ma50 = data['Close'].rolling(window=50).mean()
                last_ma50 = self.safe_float(ma50.iloc[-1])
            else:
                last_ma50 = current_price
            
            # Simple prediction
            if last_ma20 > last_ma50:
                trend = "📈 Upward"
                predicted_change = 0.01
            else:
                trend = "📉 Downward"
                predicted_change = -0.01
            
            predicted_price = current_price * (1 + predicted_change)
            
            # Format results
            results = f"""
═══════════════════════════════════════
📊 STOCK ANALYSIS REPORT
═══════════════════════════════════════
Stock: {ticker}
Period: {data.index[0].strftime('%Y-%m-%d')} to {data.index[-1].strftime('%Y-%m-%d')}
Total Trading Days: {len(data)}

💰 PRICE INFORMATION
═══════════════════════════════════════
Current Price: {self.currency}{current_price:.2f}
Previous Close: {self.currency}{prev_price:.2f}
Change: {self.currency}{price_change:+.2f} ({price_change_pct:+.2f}%)

Price Range: {self.currency}{min_price:.2f} - {self.currency}{max_price:.2f}
Average Price: {self.currency}{avg_price:.2f}

📈 TECHNICAL ANALYSIS
═══════════════════════════════════════
20-Day MA: {self.currency}{last_ma20:.2f}
50-Day MA: {self.currency}{last_ma50:.2f}
Trend: {trend}

📊 PERFORMANCE METRICS
═══════════════════════════════════════
Average Daily Return: {avg_return*100:.3f}%
Volatility: {volatility*100:.2f}%
Best Day: {best_day*100:.2f}%
Worst Day: {worst_day*100:.2f}%

🔮 PREDICTION
═══════════════════════════════════════
Next Day Predicted Price: {self.currency}{predicted_price:.2f}
Expected Change: {self.currency}{predicted_price-current_price:+.2f} ({predicted_change*100:+.1f}%)

⚠️  DISCLAIMER
═══════════════════════════════════════
This analysis is for educational purposes only.
Not financial advice. Invest at your own risk.
            """
            
            self.results_text.insert(tk.END, results)
            
        except Exception as e:
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, f"Error displaying analysis: {str(e)}")
    
    def plot_charts(self, ticker):
        """Plot stock charts."""
        try:
            data = self.stock_data
            
            if data is None or data.empty:
                messagebox.showerror("Error", "No data available for plotting.")
                return
            
            # Clear previous plots
            self.ax1.clear()
            self.ax2.clear()
            
            # Price chart
            self.ax1.plot(data.index, data['Close'], label='Close Price', color='#2E86AB', linewidth=2)
            
            # Moving averages (only if we have enough data)
            if len(data) >= 20:
                ma20 = data['Close'].rolling(window=20).mean()
                self.ax1.plot(data.index, ma20, label='MA20', color='orange', alpha=0.7)
            
            if len(data) >= 50:
                ma50 = data['Close'].rolling(window=50).mean()
                self.ax1.plot(data.index, ma50, label='MA50', color='red', alpha=0.7)
            
            self.ax1.set_title(f'{ticker} Stock Price Chart', fontsize=14, fontweight='bold')
            self.ax1.set_ylabel(f'Price ({self.currency})')
            self.ax1.legend()
            self.ax1.grid(True, alpha=0.3)
            
            # Volume chart - simplified to avoid errors
            self.ax2.plot(data.index, data['Volume'], color='purple', alpha=0.7, linewidth=1)
            self.ax2.fill_between(data.index, data['Volume'], alpha=0.3, color='purple')
            
            self.ax2.set_title('Trading Volume', fontsize=12, fontweight='bold')
            self.ax2.set_ylabel('Volume')
            self.ax2.set_xlabel('Date')
            self.ax2.grid(True, alpha=0.3)
            
            # Format dates and refresh
            try:
                self.fig.autofmt_xdate()
                self.fig.tight_layout()
            except:
                pass  # Skip if formatting fails
            
            self.canvas.draw()
                
        except Exception as e:
            messagebox.showerror("Chart Error", f"Error creating charts: {str(e)}")

def main():
    """Main function to run the GUI."""
    root = tk.Tk()
    app = StockPredictorGUI(root)
    
    # Center the window
    root.update_idletasks()
    x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
    y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
    root.geometry(f"+{x}+{y}")
    
    root.mainloop()

if __name__ == "__main__":
    main()
