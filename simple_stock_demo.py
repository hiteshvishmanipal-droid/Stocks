"""
Simple Stock Data Demo (without TensorFlow)

This is a simplified version that demonstrates data downloading and preprocessing
without requiring TensorFlow installation.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf
from sklearn.preprocessing import MinMaxScaler
import warnings
warnings.filterwarnings('ignore')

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

def get_user_input():
    """Get user input for stock analysis."""
    print("=== Stock Data Analysis Demo ===")
    print()

    ticker = input("Enter stock ticker symbol (e.g., AAPL, GOOGL, TSLA, TCS.NS): ").upper().strip()
    start_date = input("Enter start date (YYYY-MM-DD): ").strip()
    end_date = input("Enter end date (YYYY-MM-DD): ").strip()

    return ticker, start_date, end_date

def download_stock_data(ticker, start_date, end_date):
    """Download historical stock data."""
    print(f"\nDownloading data for {ticker} from {start_date} to {end_date}...")

    try:
        stock_data = yf.download(ticker, start=start_date, end=end_date)
        if stock_data.empty:
            raise ValueError(f"No data found for ticker {ticker}")

        currency = get_currency_symbol(ticker)
        print(f"Successfully downloaded {len(stock_data)} days of data")
        print(f"Date range: {stock_data.index[0].strftime('%Y-%m-%d')} to {stock_data.index[-1].strftime('%Y-%m-%d')}")
        min_price = float(stock_data['Close'].min())
        max_price = float(stock_data['Close'].max())
        print(f"Price range: {currency}{min_price:.2f} - {currency}{max_price:.2f}")

        return stock_data
    except Exception as e:
        print(f"Error downloading data: {e}")
        return None

def analyze_data(data, ticker):
    """Analyze the stock data."""
    print("\n=== Data Analysis ===")

    currency = get_currency_symbol(ticker)

    # Basic statistics
    close_prices = data['Close']
    print(f"Total trading days: {len(data)}")
    print(f"Average closing price: {currency}{float(close_prices.mean()):.2f}")
    print(f"Standard deviation: {currency}{float(close_prices.std()):.2f}")
    print(f"Minimum price: {currency}{float(close_prices.min()):.2f}")
    print(f"Maximum price: {currency}{float(close_prices.max()):.2f}")

    # Calculate returns
    daily_returns = close_prices.pct_change().dropna()
    avg_return = float(daily_returns.mean())
    return_std = float(daily_returns.std())
    print(f"Average daily return: {avg_return:.4f} ({avg_return*100:.2f}%)")
    print(f"Volatility (std of returns): {return_std:.4f} ({return_std*100:.2f}%)")

    return daily_returns

def preprocess_for_lstm(data, ticker, time_step=60):
    """Demonstrate LSTM preprocessing without actually training."""
    print(f"\n=== LSTM Preprocessing Demo ===")

    currency = get_currency_symbol(ticker)

    # Extract closing prices
    close_prices = data['Close'].values.reshape(-1, 1)

    # Normalize the data
    scaler = MinMaxScaler(feature_range=(0, 1))
    scaled_data = scaler.fit_transform(close_prices)

    print(f"Original price range: {currency}{float(close_prices.min()):.2f} - {currency}{float(close_prices.max()):.2f}")
    print(f"Normalized range: {scaled_data.min():.4f} - {scaled_data.max():.4f}")

    # Create sequences (demonstration)
    sequences = []
    targets = []

    for i in range(time_step, len(scaled_data)):
        sequences.append(scaled_data[i-time_step:i, 0])
        targets.append(scaled_data[i, 0])

    sequences = np.array(sequences)
    targets = np.array(targets)

    print(f"Created {len(sequences)} sequences of {time_step} days each")
    print(f"Training data shape would be: {sequences.shape}")

    # Split demonstration
    split_index = int(len(sequences) * 0.8)
    print(f"Training sequences: {split_index}")
    print(f"Test sequences: {len(sequences) - split_index}")

    return sequences, targets, scaler, close_prices

def plot_stock_data(data, ticker):
    """Plot stock price data."""
    print(f"\n=== Plotting {ticker} Stock Data ===")

    try:
        fig, (ax1, ax2, ax3) = plt.subplots(3, 1, figsize=(12, 10))

        # Price chart
        ax1.plot(data.index, data['Close'], label='Close Price', color='blue', linewidth=1)
        ax1.set_title(f'{ticker} Stock Price')
        ax1.set_ylabel('Price ($)')
        ax1.legend()
        ax1.grid(True, alpha=0.3)

        # Volume chart - simplified to avoid the error
        volume_data = data['Volume'].values
        dates = range(len(volume_data))
        ax2.bar(dates, volume_data, alpha=0.7, color='orange')
        ax2.set_title(f'{ticker} Trading Volume')
        ax2.set_ylabel('Volume')
        ax2.grid(True, alpha=0.3)

        # Daily returns
        daily_returns = data['Close'].pct_change().dropna()
        ax3.plot(daily_returns.index, daily_returns, color='green', alpha=0.7, linewidth=0.8)
        ax3.set_title(f'{ticker} Daily Returns')
        ax3.set_ylabel('Daily Return')
        ax3.set_xlabel('Date')
        ax3.grid(True, alpha=0.3)
        ax3.axhline(y=0, color='red', linestyle='--', alpha=0.5)

        plt.tight_layout()
        plt.show()
        print("Plot displayed successfully!")

    except Exception as e:
        print(f"Note: Could not display plot due to: {e}")
        print("This is normal in some environments. The data analysis was successful!")

def simple_moving_average_prediction(data, ticker, window=20):
    """Simple moving average prediction as an alternative to LSTM."""
    print(f"\n=== Simple Moving Average Prediction ===")

    currency = get_currency_symbol(ticker)
    close_prices = data['Close']

    # Calculate moving averages
    ma_short = close_prices.rolling(window=window).mean()
    ma_long = close_prices.rolling(window=window*2).mean()

    # Simple prediction: next day will follow the trend
    last_price = float(close_prices.iloc[-1])
    last_ma_short = float(ma_short.iloc[-1])
    last_ma_long = float(ma_long.iloc[-1])

    if last_ma_short > last_ma_long:
        trend = "Upward"
        predicted_change = 0.01  # 1% increase
    else:
        trend = "Downward"
        predicted_change = -0.01  # 1% decrease

    predicted_price = last_price * (1 + predicted_change)

    print(f"Current price: {currency}{last_price:.2f}")
    print(f"Short MA ({window} days): {currency}{last_ma_short:.2f}")
    print(f"Long MA ({window*2} days): {currency}{last_ma_long:.2f}")
    print(f"Trend: {trend}")
    print(f"Simple prediction for next day: {currency}{predicted_price:.2f}")
    print(f"Predicted change: {currency}{predicted_price - last_price:.2f} ({predicted_change*100:+.1f}%)")

    return predicted_price

def main():
    """Main function."""
    print("Note: This is a simplified demo without TensorFlow LSTM training.")
    print("It demonstrates data downloading, preprocessing, and simple analysis.\n")
    
    # Get user input
    ticker, start_date, end_date = get_user_input()
    
    # Download stock data
    stock_data = download_stock_data(ticker, start_date, end_date)
    if stock_data is None:
        return
    
    # Analyze data
    daily_returns = analyze_data(stock_data, ticker)

    # Demonstrate LSTM preprocessing
    sequences, targets, scaler, close_prices = preprocess_for_lstm(stock_data, ticker)

    # Plot data
    plot_stock_data(stock_data, ticker)

    # Simple prediction
    predicted_price = simple_moving_average_prediction(stock_data, ticker)

    currency = get_currency_symbol(ticker)
    print(f"\n=== Summary ===")
    print(f"Successfully analyzed {ticker} stock data")
    print(f"Data points: {len(stock_data)}")
    print(f"LSTM sequences created: {len(sequences)}")
    print(f"Next day prediction (simple MA): {currency}{predicted_price:.2f}")
    
    print(f"\nTo run the full LSTM model, you would need to:")
    print("1. Install TensorFlow: pip install tensorflow")
    print("2. Run the complete stock_price_predictor.py script")

if __name__ == "__main__":
    main()
