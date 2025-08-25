"""
Stock Price Prediction App - Production Ready
Optimized for cloud deployment (Render, Heroku, etc.)
"""

from flask import Flask, render_template, request, jsonify
import pandas as pd
import numpy as np
import yfinance as yf
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend for cloud
import matplotlib.pyplot as plt
import base64
import io
import os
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
    return render_template('index.html', 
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

@app.route('/health')
def health():
    """Health check endpoint."""
    return jsonify({'status': 'healthy', 'message': 'Stock Price Predictor is running!'})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
