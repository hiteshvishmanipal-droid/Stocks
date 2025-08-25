"""
Stock Price Prediction Web UI using Flask
A simple web interface for stock analysis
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
from sklearn.preprocessing import MinMaxScaler
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

app = Flask(__name__)

def get_currency_symbol(ticker):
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

def create_chart(data, ticker):
    """Create stock chart and return as base64 string."""
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
    
    # Price chart
    ax1.plot(data.index, data['Close'], label='Close Price', color='#2E86AB', linewidth=2)
    
    # Moving averages
    ma20 = data['Close'].rolling(window=20).mean()
    ma50 = data['Close'].rolling(window=50).mean()
    
    ax1.plot(data.index, ma20, label='MA20', color='orange', alpha=0.7)
    ax1.plot(data.index, ma50, label='MA50', color='red', alpha=0.7)
    
    ax1.set_title(f'{ticker} Stock Price Chart', fontsize=16, fontweight='bold')
    ax1.set_ylabel('Price')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Volume chart
    colors = ['red' if close < open else 'green' 
             for close, open in zip(data['Close'], data['Open'])]
    
    ax2.bar(data.index, data['Volume'], color=colors, alpha=0.7)
    ax2.set_title('Trading Volume', fontsize=14, fontweight='bold')
    ax2.set_ylabel('Volume')
    ax2.set_xlabel('Date')
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    # Convert to base64
    img = io.BytesIO()
    plt.savefig(img, format='png', dpi=100, bbox_inches='tight')
    img.seek(0)
    chart_url = base64.b64encode(img.getvalue()).decode()
    plt.close()
    
    return chart_url

@app.route('/')
def index():
    """Main page."""
    return render_template('index.html')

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
        stock_data = yf.download(ticker, start=start_date, end=end_date)
        
        if stock_data.empty:
            return jsonify({'error': f'No data found for ticker {ticker}'})
        
        currency = get_currency_symbol(ticker)
        
        # Basic statistics
        current_price = float(stock_data['Close'].iloc[-1])
        prev_price = float(stock_data['Close'].iloc[-2])
        price_change = current_price - prev_price
        price_change_pct = (price_change / prev_price) * 100
        
        min_price = float(stock_data['Close'].min())
        max_price = float(stock_data['Close'].max())
        avg_price = float(stock_data['Close'].mean())
        
        # Calculate returns and volatility
        returns = stock_data['Close'].pct_change().dropna()
        avg_return = float(returns.mean())
        volatility = float(returns.std())
        
        # Moving averages for prediction
        ma20 = stock_data['Close'].rolling(window=20).mean()
        ma50 = stock_data['Close'].rolling(window=50).mean()
        
        last_ma20 = float(ma20.iloc[-1])
        last_ma50 = float(ma50.iloc[-1])
        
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
            'best_day': returns.max() * 100,
            'worst_day': returns.min() * 100,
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

if __name__ == '__main__':
    # Create templates directory and HTML file
    import os
    
    if not os.path.exists('templates'):
        os.makedirs('templates')
    
    # Create HTML template
    html_content = '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>📈 Stock Price Predictor</title>
    <style>
        * { margin: 0; padding: 0; box-sizing: border-box; }
        body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; }
        .container { max-width: 1200px; margin: 0 auto; padding: 20px; }
        .header { text-align: center; color: white; margin-bottom: 30px; }
        .header h1 { font-size: 2.5em; margin-bottom: 10px; }
        .card { background: white; border-radius: 15px; box-shadow: 0 10px 30px rgba(0,0,0,0.2); margin-bottom: 20px; overflow: hidden; }
        .card-header { background: #2E86AB; color: white; padding: 20px; font-size: 1.2em; font-weight: bold; }
        .card-body { padding: 20px; }
        .form-group { margin-bottom: 15px; }
        .form-group label { display: block; margin-bottom: 5px; font-weight: bold; color: #333; }
        .form-control { width: 100%; padding: 10px; border: 2px solid #ddd; border-radius: 8px; font-size: 16px; }
        .form-control:focus { border-color: #2E86AB; outline: none; }
        .btn { background: #2E86AB; color: white; padding: 12px 30px; border: none; border-radius: 8px; font-size: 16px; cursor: pointer; transition: all 0.3s; }
        .btn:hover { background: #1e5f7a; transform: translateY(-2px); }
        .btn:disabled { background: #ccc; cursor: not-allowed; }
        .results { display: none; }
        .metrics { display: grid; grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); gap: 15px; margin-bottom: 20px; }
        .metric { background: #f8f9fa; padding: 15px; border-radius: 8px; text-align: center; border-left: 4px solid #2E86AB; }
        .metric-value { font-size: 1.5em; font-weight: bold; color: #2E86AB; }
        .metric-label { color: #666; margin-top: 5px; }
        .chart-container { text-align: center; margin: 20px 0; }
        .chart-container img { max-width: 100%; border-radius: 8px; box-shadow: 0 5px 15px rgba(0,0,0,0.1); }
        .prediction { background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; padding: 20px; border-radius: 10px; text-align: center; margin: 20px 0; }
        .prediction h3 { margin-bottom: 10px; }
        .prediction-price { font-size: 2em; font-weight: bold; margin: 10px 0; }
        .loading { text-align: center; padding: 20px; }
        .spinner { border: 4px solid #f3f3f3; border-top: 4px solid #2E86AB; border-radius: 50%; width: 40px; height: 40px; animation: spin 1s linear infinite; margin: 0 auto; }
        @keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
        .error { background: #f8d7da; color: #721c24; padding: 15px; border-radius: 8px; margin: 10px 0; }
        .popular-stocks { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 10px; }
        .stock-btn { background: #e9ecef; border: 1px solid #ddd; padding: 5px 10px; border-radius: 5px; cursor: pointer; transition: all 0.3s; }
        .stock-btn:hover { background: #2E86AB; color: white; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📈 Stock Price Predictor</h1>
            <p>Analyze stocks with technical indicators and predictions</p>
        </div>
        
        <div class="card">
            <div class="card-header">📊 Stock Selection</div>
            <div class="card-body">
                <div class="form-group">
                    <label for="ticker">Stock Ticker Symbol:</label>
                    <input type="text" id="ticker" class="form-control" placeholder="e.g., AAPL, GOOGL, TCS.NS" value="AAPL">
                    <div class="popular-stocks">
                        <span style="margin-right: 10px;">Popular:</span>
                        <span class="stock-btn" onclick="setTicker('AAPL')">AAPL</span>
                        <span class="stock-btn" onclick="setTicker('GOOGL')">GOOGL</span>
                        <span class="stock-btn" onclick="setTicker('MSFT')">MSFT</span>
                        <span class="stock-btn" onclick="setTicker('TSLA')">TSLA</span>
                        <span class="stock-btn" onclick="setTicker('TCS.NS')">TCS.NS</span>
                        <span class="stock-btn" onclick="setTicker('INFY.NS')">INFY.NS</span>
                    </div>
                </div>
                <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 15px;">
                    <div class="form-group">
                        <label for="start_date">Start Date:</label>
                        <input type="date" id="start_date" class="form-control">
                    </div>
                    <div class="form-group">
                        <label for="end_date">End Date:</label>
                        <input type="date" id="end_date" class="form-control">
                    </div>
                </div>
                <button onclick="analyzeStock()" class="btn" id="analyzeBtn">🔍 Analyze Stock</button>
            </div>
        </div>
        
        <div id="loading" class="loading" style="display: none;">
            <div class="spinner"></div>
            <p>Analyzing stock data...</p>
        </div>
        
        <div id="error" class="error" style="display: none;"></div>
        
        <div id="results" class="results">
            <div class="card">
                <div class="card-header">📈 Analysis Results</div>
                <div class="card-body">
                    <div class="metrics" id="metrics"></div>
                    <div class="chart-container" id="chartContainer"></div>
                    <div class="prediction" id="prediction"></div>
                </div>
            </div>
        </div>
    </div>

    <script>
        // Set default dates
        document.getElementById('start_date').value = new Date(Date.now() - 365*24*60*60*1000).toISOString().split('T')[0];
        document.getElementById('end_date').value = new Date().toISOString().split('T')[0];
        
        function setTicker(ticker) {
            document.getElementById('ticker').value = ticker;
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
            document.getElementById('error').textContent = message;
            document.getElementById('error').style.display = 'block';
        }
        
        function showResults(data) {
            const metrics = document.getElementById('metrics');
            metrics.innerHTML = `
                <div class="metric">
                    <div class="metric-value">${data.currency}${data.current_price.toFixed(2)}</div>
                    <div class="metric-label">Current Price</div>
                    <div style="color: ${data.price_change >= 0 ? 'green' : 'red'};">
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
            `;
            
            const chartContainer = document.getElementById('chartContainer');
            chartContainer.innerHTML = `<img src="data:image/png;base64,${data.chart}" alt="Stock Chart">`;
            
            const prediction = document.getElementById('prediction');
            prediction.innerHTML = `
                <h3>🔮 Next Day Prediction</h3>
                <div class="prediction-price">${data.currency}${data.predicted_price.toFixed(2)}</div>
                <div>Expected Change: ${data.currency}${data.predicted_change >= 0 ? '+' : ''}${data.predicted_change.toFixed(2)} (${data.predicted_change_pct >= 0 ? '+' : ''}${data.predicted_change_pct.toFixed(1)}%)</div>
                <div>Trend: ${data.trend}</div>
                <div style="margin-top: 10px; font-size: 0.9em; opacity: 0.8;">
                    ⚠️ For educational purposes only. Not financial advice.
                </div>
            `;
            
            document.getElementById('results').style.display = 'block';
        }
    </script>
</body>
</html>'''
    
    with open('templates/index.html', 'w') as f:
        f.write(html_content)
    
    print("🌐 Starting Stock Price Predictor Web UI...")
    print("📱 Open your browser and go to: http://localhost:5000")
    print("🔍 You can analyze any stock ticker (AAPL, GOOGL, TCS.NS, etc.)")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
