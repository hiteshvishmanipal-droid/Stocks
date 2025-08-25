"""
Stock Price Prediction Chrome Browser UI
Beautiful web interface that opens automatically in Chrome
"""

from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import yfinance as yf
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import base64
import io
import webbrowser
import threading
import time
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

app = Flask(__name__)

# BSE Stocks organized by sector
BSE_STOCKS = {
    "IT & Software": ["TCS.BO", "INFY.BO", "WIPRO.BO", "HCLTECH.BO", "TECHM.BO", "LTI.BO", "MINDTREE.BO", "MPHASIS.BO", "COFORGE.BO", "LTTS.BO"],
    "Banking & Finance": ["HDFCBANK.BO", "ICICIBANK.BO", "SBIN.BO", "KOTAKBANK.BO", "AXISBANK.BO", "INDUSINDBK.BO", "FEDERALBNK.BO", "BANDHANBNK.BO", "IDFCFIRSTB.BO", "PNB.BO"],
    "Oil & Gas": ["RELIANCE.BO", "ONGC.BO", "IOC.BO", "BPCL.BO", "HPCL.BO", "GAIL.BO", "OIL.BO", "MGL.BO", "IGL.BO", "PETRONET.BO"],
    "Automobiles": ["MARUTI.BO", "TATAMOTORS.BO", "M&M.BO", "BAJAJ-AUTO.BO", "TVSMOTOR.BO", "HEROMOTOCO.BO", "EICHERMOT.BO", "ASHOKLEY.BO", "BHARATFORG.BO", "MRF.BO"],
    "FMCG & Consumer": ["HINDUNILVR.BO", "ITC.BO", "NESTLEIND.BO", "BRITANNIA.BO", "DABUR.BO", "MARICO.BO", "GODREJCP.BO", "COLPAL.BO", "PGHH.BO", "VBL.BO"],
    "Pharmaceuticals": ["SUNPHARMA.BO", "DRREDDY.BO", "CIPLA.BO", "DIVISLAB.BO", "BIOCON.BO", "LUPIN.BO", "CADILAHC.BO", "AUROPHARMA.BO", "TORNTPHARM.BO", "GLENMARK.BO"],
    "Metals & Mining": ["TATASTEEL.BO", "JSWSTEEL.BO", "HINDALCO.BO", "VEDL.BO", "COALINDIA.BO", "SAIL.BO", "JINDALSTEL.BO", "NMDC.BO", "HINDZINC.BO", "NATIONALUM.BO"],
    "Power & Utilities": ["NTPC.BO", "POWERGRID.BO", "TATAPOWER.BO", "ADANIPOWER.BO", "JSWENERGY.BO", "TORNTPOWER.BO", "CESC.BO", "NHPC.BO", "SJVN.BO", "THERMAX.BO"],
    "Telecom & Media": ["BHARTIARTL.BO", "IDEA.BO", "ZEEL.BO", "SUNTV.BO", "TVTODAY.BO", "JAGRAN.BO", "DBCORP.BO", "NAVNETEDUL.BO", "APTECH.BO", "NIIT.BO"],
    "Real Estate": ["DLF.BO", "GODREJPROP.BO", "OBEROIRLTY.BO", "PRESTIGE.BO", "BRIGADE.BO", "IBREALEST.BO", "UNITECH.BO", "SOBHA.BO", "SUNTECK.BO", "KOLTEPATIL.BO"]
}

NSE_STOCKS = ["TCS.NS", "INFY.NS", "WIPRO.NS", "HCLTECH.NS", "RELIANCE.NS", "HDFCBANK.NS", "ICICIBANK.NS", "SBIN.NS", "ITC.NS", "HINDUNILVR.NS"]
US_STOCKS = ["AAPL", "GOOGL", "MSFT", "TSLA", "AMZN", "NVDA", "META", "NFLX", "ORCL", "CRM"]

def get_currency_symbol(ticker):
    """Get appropriate currency symbol based on ticker."""
    if '.NS' in ticker or '.BO' in ticker:
        return '₹'
    elif '.L' in ticker:
        return '£'
    elif '.DE' in ticker:
        return '€'
    elif '.T' in ticker:
        return '¥'
    else:
        return '$'

def safe_float(value):
    """Safely convert pandas Series or scalar to float."""
    try:
        if hasattr(value, 'iloc'):
            return float(value.iloc[0])
        else:
            return float(value)
    except:
        return 0.0

def create_chart(data, ticker):
    """Create stock chart and return as base64 string."""
    try:
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))
        
        # Price chart
        ax1.plot(data.index, data['Close'], label='Close Price', color='#1f77b4', linewidth=2.5)
        
        # Moving averages
        if len(data) >= 20:
            ma20 = data['Close'].rolling(window=20).mean()
            ax1.plot(data.index, ma20, label='MA20', color='#ff7f0e', alpha=0.8, linewidth=2)
        
        if len(data) >= 50:
            ma50 = data['Close'].rolling(window=50).mean()
            ax1.plot(data.index, ma50, label='MA50', color='#d62728', alpha=0.8, linewidth=2)
        
        currency = get_currency_symbol(ticker)
        ax1.set_title(f'{ticker} Stock Price Chart', fontsize=16, fontweight='bold', pad=20)
        ax1.set_ylabel(f'Price ({currency})', fontsize=12)
        ax1.legend(fontsize=10)
        ax1.grid(True, alpha=0.3)
        ax1.set_facecolor('#f8f9fa')
        
        # Volume chart
        colors = ['#d62728' if close < open else '#2ca02c' 
                 for close, open in zip(data['Close'], data['Open'])]
        
        ax2.bar(data.index, data['Volume'], color=colors, alpha=0.7, width=0.8)
        ax2.set_title('Trading Volume', fontsize=14, fontweight='bold', pad=15)
        ax2.set_ylabel('Volume', fontsize=12)
        ax2.set_xlabel('Date', fontsize=12)
        ax2.grid(True, alpha=0.3)
        ax2.set_facecolor('#f8f9fa')
        
        # Format the plot
        plt.tight_layout()
        fig.patch.set_facecolor('white')
        
        # Convert to base64
        img = io.BytesIO()
        plt.savefig(img, format='png', dpi=150, bbox_inches='tight', facecolor='white')
        img.seek(0)
        chart_url = base64.b64encode(img.getvalue()).decode()
        plt.close(fig)
        
        return chart_url
    except Exception as e:
        print(f"Chart creation error: {e}")
        return None

@app.route('/')
def index():
    """Main page."""
    return render_template('chrome_index.html', 
                         bse_stocks=BSE_STOCKS, 
                         nse_stocks=NSE_STOCKS, 
                         us_stocks=US_STOCKS)

@app.route('/analyze', methods=['POST'])
def analyze():
    """Analyze stock data."""
    try:
        data = request.json
        ticker = data['ticker'].upper().strip()
        start_date = data['start_date']
        end_date = data['end_date']
        
        if not ticker:
            return jsonify({'error': 'Please enter a stock ticker symbol.'})
        
        # Download data
        stock_data = yf.download(ticker, start=start_date, end=end_date, progress=False)
        
        if stock_data.empty:
            return jsonify({'error': f'No data found for ticker {ticker}. Please check the ticker symbol and date range.'})
        
        currency = get_currency_symbol(ticker)
        
        # Basic statistics with safe float conversion
        current_price = safe_float(stock_data['Close'].iloc[-1])
        if len(stock_data) > 1:
            prev_price = safe_float(stock_data['Close'].iloc[-2])
            price_change = current_price - prev_price
            price_change_pct = (price_change / prev_price) * 100 if prev_price != 0 else 0
        else:
            prev_price = current_price
            price_change = 0
            price_change_pct = 0
        
        min_price = safe_float(stock_data['Close'].min())
        max_price = safe_float(stock_data['Close'].max())
        avg_price = safe_float(stock_data['Close'].mean())
        
        # Calculate returns and volatility
        returns = stock_data['Close'].pct_change().dropna()
        if len(returns) > 0:
            avg_return = safe_float(returns.mean())
            volatility = safe_float(returns.std())
            best_day = safe_float(returns.max())
            worst_day = safe_float(returns.min())
        else:
            avg_return = volatility = best_day = worst_day = 0
        
        # Moving averages for prediction
        if len(stock_data) >= 20:
            ma20 = stock_data['Close'].rolling(window=20).mean()
            last_ma20 = safe_float(ma20.iloc[-1])
        else:
            last_ma20 = current_price
        
        if len(stock_data) >= 50:
            ma50 = stock_data['Close'].rolling(window=50).mean()
            last_ma50 = safe_float(ma50.iloc[-1])
        else:
            last_ma50 = current_price
        
        # Simple prediction
        if last_ma20 > last_ma50:
            trend = "Upward 📈"
            predicted_change = 0.01
        else:
            trend = "Downward 📉"
            predicted_change = -0.01
        
        predicted_price = current_price * (1 + predicted_change)
        
        # Create chart
        chart_url = create_chart(stock_data, ticker)
        
        # Prepare response
        result = {
            'success': True,
            'ticker': ticker,
            'currency': currency,
            'data_points': len(stock_data),
            'date_range': f"{stock_data.index[0].strftime('%Y-%m-%d')} to {stock_data.index[-1].strftime('%Y-%m-%d')}",
            'current_price': current_price,
            'prev_price': prev_price,
            'price_change': price_change,
            'price_change_pct': price_change_pct,
            'min_price': min_price,
            'max_price': max_price,
            'avg_price': avg_price,
            'avg_return': avg_return * 100,
            'volatility': volatility * 100,
            'best_day': best_day * 100,
            'worst_day': worst_day * 100,
            'ma20': last_ma20,
            'ma50': last_ma50,
            'trend': trend,
            'predicted_price': predicted_price,
            'predicted_change': predicted_price - current_price,
            'predicted_change_pct': predicted_change * 100,
            'chart': chart_url
        }
        
        return jsonify(result)
        
    except Exception as e:
        return jsonify({'error': f'An error occurred: {str(e)}'})

def create_chrome_template():
    """Create the beautiful Chrome UI HTML template."""
    html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>📈 Stock Price Predictor - Chrome UI</title>
    <link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css" rel="stylesheet">
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }

        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            color: #333;
        }

        .header {
            background: rgba(255,255,255,0.95);
            backdrop-filter: blur(10px);
            padding: 20px 0;
            box-shadow: 0 2px 20px rgba(0,0,0,0.1);
            position: sticky;
            top: 0;
            z-index: 100;
        }

        .header-content {
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 0 20px;
        }

        .logo {
            display: flex;
            align-items: center;
            gap: 15px;
        }

        .logo h1 {
            background: linear-gradient(135deg, #667eea, #764ba2);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            font-size: 2em;
            font-weight: bold;
        }

        .container {
            max-width: 1400px;
            margin: 0 auto;
            padding: 30px 20px;
        }

        .main-grid {
            display: grid;
            grid-template-columns: 400px 1fr;
            gap: 30px;
            margin-top: 20px;
        }

        .card {
            background: rgba(255,255,255,0.95);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.1);
            overflow: hidden;
            border: 1px solid rgba(255,255,255,0.2);
        }

        .card-header {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            padding: 25px;
            font-size: 1.3em;
            font-weight: bold;
            display: flex;
            align-items: center;
            gap: 10px;
        }

        .card-body { padding: 30px; }

        .form-section {
            margin-bottom: 25px;
        }

        .form-section h3 {
            color: #667eea;
            margin-bottom: 15px;
            font-size: 1.1em;
            display: flex;
            align-items: center;
            gap: 8px;
        }

        .form-group {
            margin-bottom: 20px;
        }

        .form-group label {
            display: block;
            margin-bottom: 8px;
            font-weight: 600;
            color: #555;
            font-size: 0.95em;
        }

        .form-control {
            width: 100%;
            padding: 12px 15px;
            border: 2px solid #e1e5e9;
            border-radius: 10px;
            font-size: 16px;
            transition: all 0.3s ease;
            background: #f8f9fa;
        }

        .form-control:focus {
            border-color: #667eea;
            outline: none;
            background: white;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }

        .stock-categories {
            display: grid;
            gap: 15px;
        }

        .category {
            border: 1px solid #e1e5e9;
            border-radius: 10px;
            overflow: hidden;
        }

        .category-header {
            background: #f8f9fa;
            padding: 12px 15px;
            font-weight: 600;
            color: #667eea;
            cursor: pointer;
            display: flex;
            justify-content: space-between;
            align-items: center;
            transition: all 0.3s ease;
        }

        .category-header:hover {
            background: #e9ecef;
        }

        .category-stocks {
            display: none;
            padding: 15px;
            background: white;
            max-height: 200px;
            overflow-y: auto;
        }

        .category-stocks.active {
            display: block;
        }

        .stock-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(120px, 1fr));
            gap: 8px;
        }

        .stock-btn {
            background: #f8f9fa;
            border: 1px solid #e1e5e9;
            padding: 8px 12px;
            border-radius: 8px;
            cursor: pointer;
            transition: all 0.3s ease;
            text-align: center;
            font-size: 0.85em;
            font-weight: 500;
        }

        .stock-btn:hover {
            background: #667eea;
            color: white;
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(102, 126, 234, 0.3);
        }

        .btn {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            padding: 15px 30px;
            border: none;
            border-radius: 12px;
            font-size: 16px;
            font-weight: 600;
            cursor: pointer;
            transition: all 0.3s ease;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 10px;
            width: 100%;
        }

        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 8px 25px rgba(102, 126, 234, 0.4);
        }

        .btn:disabled {
            background: #ccc;
            cursor: not-allowed;
            transform: none;
            box-shadow: none;
        }

        .results { display: none; }

        .metrics {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin-bottom: 30px;
        }

        .metric {
            background: linear-gradient(135deg, #f8f9fa, #e9ecef);
            padding: 20px;
            border-radius: 15px;
            text-align: center;
            border-left: 5px solid #667eea;
            transition: all 0.3s ease;
        }

        .metric:hover {
            transform: translateY(-3px);
            box-shadow: 0 8px 25px rgba(0,0,0,0.1);
        }

        .metric-value {
            font-size: 1.8em;
            font-weight: bold;
            color: #667eea;
            margin-bottom: 5px;
        }

        .metric-label {
            color: #666;
            font-size: 0.9em;
            font-weight: 500;
        }

        .metric-change {
            font-size: 0.85em;
            margin-top: 5px;
            font-weight: 600;
        }

        .chart-container {
            text-align: center;
            margin: 30px 0;
            background: white;
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        }

        .chart-container img {
            max-width: 100%;
            border-radius: 10px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        }

        .prediction {
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            padding: 30px;
            border-radius: 20px;
            text-align: center;
            margin: 30px 0;
            box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
        }

        .prediction h3 {
            margin-bottom: 15px;
            font-size: 1.4em;
        }

        .prediction-price {
            font-size: 2.5em;
            font-weight: bold;
            margin: 15px 0;
        }

        .loading {
            text-align: center;
            padding: 40px;
        }

        .spinner {
            border: 4px solid #f3f3f3;
            border-top: 4px solid #667eea;
            border-radius: 50%;
            width: 50px;
            height: 50px;
            animation: spin 1s linear infinite;
            margin: 0 auto 20px;
        }

        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }

        .error {
            background: linear-gradient(135deg, #ff6b6b, #ee5a52);
            color: white;
            padding: 20px;
            border-radius: 12px;
            margin: 20px 0;
            box-shadow: 0 5px 15px rgba(255, 107, 107, 0.3);
        }

        .success-badge {
            background: linear-gradient(135deg, #51cf66, #40c057);
            color: white;
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 0.8em;
            font-weight: 600;
        }

        .date-inputs {
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 15px;
        }

        @media (max-width: 768px) {
            .main-grid {
                grid-template-columns: 1fr;
                gap: 20px;
            }

            .metrics {
                grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
                gap: 15px;
            }

            .date-inputs {
                grid-template-columns: 1fr;
            }
        }

        .footer {
            text-align: center;
            padding: 30px;
            color: rgba(255,255,255,0.8);
            font-size: 0.9em;
        }
    </style>
</head>
<body>
    <div class="header">
        <div class="header-content">
            <div class="logo">
                <i class="fas fa-chart-line fa-2x" style="color: #667eea;"></i>
                <h1>Stock Price Predictor</h1>
            </div>
            <div class="success-badge">
                <i class="fas fa-check"></i> Chrome UI Ready
            </div>
        </div>
    </div>

    <div class="container">
        <div class="main-grid">
            <!-- Left Panel: Controls -->
            <div class="card">
                <div class="card-header">
                    <i class="fas fa-cog"></i>
                    Stock Analysis Controls
                </div>
                <div class="card-body">
                    <!-- Manual Input -->
                    <div class="form-section">
                        <h3><i class="fas fa-keyboard"></i> Manual Input</h3>
                        <div class="form-group">
                            <label for="ticker">Stock Ticker Symbol:</label>
                            <input type="text" id="ticker" class="form-control" placeholder="e.g., TCS.BO, AAPL, RELIANCE.BO" value="TCS.BO">
                        </div>
                        <div class="date-inputs">
                            <div class="form-group">
                                <label for="start_date">Start Date:</label>
                                <input type="date" id="start_date" class="form-control">
                            </div>
                            <div class="form-group">
                                <label for="end_date">End Date:</label>
                                <input type="date" id="end_date" class="form-control">
                            </div>
                        </div>
                    </div>

                    <!-- Stock Categories -->
                    <div class="form-section">
                        <h3><i class="fas fa-list"></i> Quick Select Stocks</h3>
                        <div class="stock-categories">
                            <!-- BSE Stocks -->
                            <div class="category">
                                <div class="category-header" onclick="toggleCategory('bse')">
                                    <span><i class="fas fa-building"></i> BSE Stocks (India)</span>
                                    <i class="fas fa-chevron-down"></i>
                                </div>
                                <div class="category-stocks" id="bse-stocks">
                                    {% for sector, stocks in bse_stocks.items() %}
                                    <div style="margin-bottom: 15px;">
                                        <div style="font-weight: 600; color: #667eea; margin-bottom: 8px; font-size: 0.9em;">{{ sector }}</div>
                                        <div class="stock-grid">
                                            {% for stock in stocks %}
                                            <div class="stock-btn" onclick="setTicker('{{ stock }}')">{{ stock }}</div>
                                            {% endfor %}
                                        </div>
                                    </div>
                                    {% endfor %}
                                </div>
                            </div>

                            <!-- NSE Stocks -->
                            <div class="category">
                                <div class="category-header" onclick="toggleCategory('nse')">
                                    <span><i class="fas fa-chart-bar"></i> NSE Stocks (India)</span>
                                    <i class="fas fa-chevron-down"></i>
                                </div>
                                <div class="category-stocks" id="nse-stocks">
                                    <div class="stock-grid">
                                        {% for stock in nse_stocks %}
                                        <div class="stock-btn" onclick="setTicker('{{ stock }}')">{{ stock }}</div>
                                        {% endfor %}
                                    </div>
                                </div>
                            </div>

                            <!-- US Stocks -->
                            <div class="category">
                                <div class="category-header" onclick="toggleCategory('us')">
                                    <span><i class="fas fa-flag-usa"></i> US Stocks</span>
                                    <i class="fas fa-chevron-down"></i>
                                </div>
                                <div class="category-stocks" id="us-stocks">
                                    <div class="stock-grid">
                                        {% for stock in us_stocks %}
                                        <div class="stock-btn" onclick="setTicker('{{ stock }}')">{{ stock }}</div>
                                        {% endfor %}
                                    </div>
                                </div>
                            </div>
                        </div>
                    </div>

                    <button onclick="analyzeStock()" class="btn" id="analyzeBtn">
                        <i class="fas fa-search"></i>
                        Analyze Stock
                    </button>
                </div>
            </div>

            <!-- Right Panel: Results -->
            <div class="card">
                <div class="card-header">
                    <i class="fas fa-chart-line"></i>
                    Analysis Results
                </div>
                <div class="card-body">
                    <div id="loading" class="loading" style="display: none;">
                        <div class="spinner"></div>
                        <p><strong>Analyzing stock data...</strong></p>
                        <p>Downloading data and generating charts</p>
                    </div>

                    <div id="error" class="error" style="display: none;"></div>

                    <div id="results" class="results">
                        <div class="metrics" id="metrics"></div>
                        <div class="chart-container" id="chartContainer"></div>
                        <div class="prediction" id="prediction"></div>
                    </div>

                    <div id="welcome" style="text-align: center; padding: 40px; color: #666;">
                        <i class="fas fa-chart-line fa-4x" style="color: #667eea; margin-bottom: 20px;"></i>
                        <h3>Welcome to Stock Price Predictor</h3>
                        <p>Select a stock and click "Analyze Stock" to get started!</p>
                        <div style="margin-top: 20px; font-size: 0.9em;">
                            <p><strong>✅ BSE Stocks:</strong> All major Indian stocks (ends with .BO)</p>
                            <p><strong>✅ NSE Stocks:</strong> Popular Indian stocks (ends with .NS)</p>
                            <p><strong>✅ US Stocks:</strong> Major American companies</p>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <div class="footer">
        <p>📈 Stock Price Predictor | Built with Flask & Chrome UI | ⚠️ For educational purposes only</p>
    </div>

    <script>
        // Set default dates
        const today = new Date();
        const oneYearAgo = new Date(today.getFullYear() - 1, today.getMonth(), today.getDate());

        document.getElementById('start_date').value = oneYearAgo.toISOString().split('T')[0];
        document.getElementById('end_date').value = today.toISOString().split('T')[0];

        function toggleCategory(category) {
            const element = document.getElementById(category + '-stocks');
            const header = element.previousElementSibling;
            const icon = header.querySelector('.fa-chevron-down, .fa-chevron-up');

            element.classList.toggle('active');

            if (element.classList.contains('active')) {
                icon.className = 'fas fa-chevron-up';
            } else {
                icon.className = 'fas fa-chevron-down';
            }
        }

        function setTicker(ticker) {
            document.getElementById('ticker').value = ticker;
            // Close all categories after selection
            document.querySelectorAll('.category-stocks').forEach(el => {
                el.classList.remove('active');
                const icon = el.previousElementSibling.querySelector('.fa-chevron-up, .fa-chevron-down');
                icon.className = 'fas fa-chevron-down';
            });
        }

        function analyzeStock() {
            const ticker = document.getElementById('ticker').value;
            const startDate = document.getElementById('start_date').value;
            const endDate = document.getElementById('end_date').value;

            if (!ticker) {
                showError('Please enter a stock ticker symbol.');
                return;
            }

            document.getElementById('loading').style.display = 'block';
            document.getElementById('results').style.display = 'none';
            document.getElementById('error').style.display = 'none';
            document.getElementById('welcome').style.display = 'none';
            document.getElementById('analyzeBtn').disabled = true;

            fetch('/analyze', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ ticker, start_date: startDate, end_date: endDate })
            })
            .then(response => response.json())
            .then(data => {
                document.getElementById('loading').style.display = 'none';
                document.getElementById('analyzeBtn').disabled = false;

                if (data.error) {
                    showError(data.error);
                } else {
                    showResults(data);
                }
            })
            .catch(error => {
                document.getElementById('loading').style.display = 'none';
                document.getElementById('analyzeBtn').disabled = false;
                showError('An error occurred while analyzing the stock.');
            });
        }

        function showError(message) {
            document.getElementById('error').innerHTML = '<i class="fas fa-exclamation-triangle"></i> ' + message;
            document.getElementById('error').style.display = 'block';
        }

        function showResults(data) {
            const metrics = document.getElementById('metrics');
            metrics.innerHTML = `
                <div class="metric">
                    <div class="metric-value">${data.currency}${data.current_price.toFixed(2)}</div>
                    <div class="metric-label">Current Price</div>
                    <div class="metric-change" style="color: ${data.price_change >= 0 ? '#51cf66' : '#ff6b6b'};">
                        <i class="fas fa-${data.price_change >= 0 ? 'arrow-up' : 'arrow-down'}"></i>
                        ${data.price_change >= 0 ? '+' : ''}${data.price_change.toFixed(2)} (${data.price_change_pct.toFixed(2)}%)
                    </div>
                </div>
                <div class="metric">
                    <div class="metric-value">${data.data_points}</div>
                    <div class="metric-label">Trading Days</div>
                </div>
                <div class="metric">
                    <div class="metric-value">${data.volatility.toFixed(2)}%</div>
                    <div class="metric-label">Volatility</div>
                </div>
                <div class="metric">
                    <div class="metric-value">${data.avg_return.toFixed(3)}%</div>
                    <div class="metric-label">Avg Daily Return</div>
                </div>
                <div class="metric">
                    <div class="metric-value">${data.currency}${data.min_price.toFixed(2)}</div>
                    <div class="metric-label">52W Low</div>
                </div>
                <div class="metric">
                    <div class="metric-value">${data.currency}${data.max_price.toFixed(2)}</div>
                    <div class="metric-label">52W High</div>
                </div>
            `;

            const chartContainer = document.getElementById('chartContainer');
            if (data.chart) {
                chartContainer.innerHTML = `<img src="data:image/png;base64,${data.chart}" alt="Stock Chart">`;
            } else {
                chartContainer.innerHTML = '<p>Chart could not be generated</p>';
            }

            const prediction = document.getElementById('prediction');
            prediction.innerHTML = `
                <h3><i class="fas fa-crystal-ball"></i> Next Day Prediction</h3>
                <div class="prediction-price">${data.currency}${data.predicted_price.toFixed(2)}</div>
                <div style="font-size: 1.1em; margin-bottom: 10px;">
                    Expected Change: ${data.currency}${data.predicted_change >= 0 ? '+' : ''}${data.predicted_change.toFixed(2)}
                    (${data.predicted_change_pct >= 0 ? '+' : ''}${data.predicted_change_pct.toFixed(1)}%)
                </div>
                <div style="font-size: 1em; margin-bottom: 15px;">Trend: ${data.trend}</div>
                <div style="font-size: 0.9em; opacity: 0.9;">
                    <i class="fas fa-info-circle"></i> Based on moving average analysis
                </div>
                <div style="margin-top: 15px; font-size: 0.8em; opacity: 0.8;">
                    ⚠️ For educational purposes only. Not financial advice.
                </div>
            `;

            document.getElementById('results').style.display = 'block';
        }

        // Auto-focus on ticker input
        document.getElementById('ticker').focus();
    </script>
</body>
</html>'''

    with open('templates/chrome_index.html', 'w', encoding='utf-8') as f:
        f.write(html_content)

def open_browser():
    """Open Chrome browser after a short delay."""
    time.sleep(1.5)  # Wait for Flask to start
    try:
        # Try to open in Chrome specifically
        chrome_path = None
        import platform
        
        if platform.system() == "Windows":
            import os
            # Common Chrome paths on Windows
            chrome_paths = [
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
                os.path.expanduser(r"~\AppData\Local\Google\Chrome\Application\chrome.exe")
            ]
            for path in chrome_paths:
                if os.path.exists(path):
                    chrome_path = path
                    break
        
        if chrome_path:
            webbrowser.register('chrome', None, webbrowser.BackgroundBrowser(chrome_path))
            webbrowser.get('chrome').open('http://localhost:5000')
        else:
            # Fallback to default browser
            webbrowser.open('http://localhost:5000')
            
    except Exception as e:
        print(f"Could not open browser automatically: {e}")
        print("Please open your browser and go to: http://localhost:5000")

if __name__ == '__main__':
    # Create templates directory and HTML file
    import os

    if not os.path.exists('templates'):
        os.makedirs('templates')

    # Create the beautiful Chrome UI HTML template
    create_chrome_template()
    
    print("🌐 Starting Stock Price Predictor Chrome UI...")
    print("📱 Chrome browser will open automatically!")
    print("🔍 Analyze BSE, NSE, and US stocks with beautiful charts")
    
    # Start browser opening in a separate thread
    browser_thread = threading.Thread(target=open_browser)
    browser_thread.daemon = True
    browser_thread.start()
    
    # Start Flask app
    app.run(debug=False, host='0.0.0.0', port=5000, use_reloader=False)
