"""
Stock Price Prediction using LSTM Neural Network

This program predicts future stock prices using Long Short-Term Memory (LSTM) neural networks.
It downloads historical stock data, preprocesses it, trains an LSTM model, and makes predictions.

Required packages:
pip install yfinance tensorflow scikit-learn matplotlib pandas numpy

Author: AI Assistant
Date: 2025-08-25
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import yfinance as yf
from sklearn.preprocessing import MinMaxScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import LSTM, Dense
from tensorflow.keras.optimizers import Adam
import warnings
warnings.filterwarnings('ignore')

def get_user_input():
    """
    Prompt user for stock ticker symbol, start date, and end date.
    
    Returns:
        tuple: (ticker, start_date, end_date)
    """
    print("=== Stock Price Prediction with LSTM ===")
    print()
    
    ticker = input("Enter stock ticker symbol (e.g., AAPL, GOOGL, TSLA): ").upper().strip()
    start_date = input("Enter start date (YYYY-MM-DD): ").strip()
    end_date = input("Enter end date (YYYY-MM-DD): ").strip()
    
    return ticker, start_date, end_date

def download_stock_data(ticker, start_date, end_date):
    """
    Download historical stock data using yfinance.
    
    Args:
        ticker (str): Stock ticker symbol
        start_date (str): Start date in YYYY-MM-DD format
        end_date (str): End date in YYYY-MM-DD format
    
    Returns:
        pandas.DataFrame: Historical stock data
    """
    print(f"\nDownloading data for {ticker} from {start_date} to {end_date}...")
    
    try:
        stock_data = yf.download(ticker, start=start_date, end=end_date)
        if stock_data.empty:
            raise ValueError(f"No data found for ticker {ticker}")
        
        print(f"Successfully downloaded {len(stock_data)} days of data")
        return stock_data
    except Exception as e:
        print(f"Error downloading data: {e}")
        return None

def preprocess_data(data, time_step=60):
    """
    Preprocess the stock data for LSTM training.
    
    Args:
        data (pandas.DataFrame): Raw stock data
        time_step (int): Number of previous days to use for prediction
    
    Returns:
        tuple: (X, y, scaler, original_data)
    """
    print("\nPreprocessing data...")
    
    # Extract closing prices
    close_prices = data['Close'].values.reshape(-1, 1)
    
    # Normalize the data
    scaler = MinMaxScaler(feature_range=(0, 1))
    scaled_data = scaler.fit_transform(close_prices)
    
    # Create sequences
    X, y = [], []
    for i in range(time_step, len(scaled_data)):
        X.append(scaled_data[i-time_step:i, 0])
        y.append(scaled_data[i, 0])
    
    X, y = np.array(X), np.array(y)
    
    # Reshape X for LSTM input (samples, time steps, features)
    X = np.reshape(X, (X.shape[0], X.shape[1], 1))
    
    print(f"Created {len(X)} sequences with {time_step} time steps each")
    
    return X, y, scaler, close_prices

def split_data(X, y, train_ratio=0.8):
    """
    Split data into training and testing sets.
    
    Args:
        X (numpy.array): Input sequences
        y (numpy.array): Target values
        train_ratio (float): Ratio of data to use for training
    
    Returns:
        tuple: (X_train, X_test, y_train, y_test)
    """
    split_index = int(len(X) * train_ratio)
    
    X_train = X[:split_index]
    X_test = X[split_index:]
    y_train = y[:split_index]
    y_test = y[split_index:]
    
    print(f"Training set: {len(X_train)} samples")
    print(f"Test set: {len(X_test)} samples")
    
    return X_train, X_test, y_train, y_test

def build_lstm_model(input_shape):
    """
    Build and compile the LSTM model.
    
    Args:
        input_shape (tuple): Shape of input data (time_steps, features)
    
    Returns:
        tensorflow.keras.Model: Compiled LSTM model
    """
    print("\nBuilding LSTM model...")
    
    model = Sequential([
        LSTM(50, return_sequences=True, input_shape=input_shape),
        LSTM(50, return_sequences=False),
        Dense(1)
    ])
    
    model.compile(optimizer=Adam(learning_rate=0.001), loss='mean_squared_error')
    
    print("Model architecture:")
    model.summary()
    
    return model

def train_model(model, X_train, y_train, epochs=20, batch_size=32):
    """
    Train the LSTM model.
    
    Args:
        model: Keras model to train
        X_train: Training input data
        y_train: Training target data
        epochs (int): Number of training epochs
        batch_size (int): Batch size for training
    
    Returns:
        History: Training history
    """
    print(f"\nTraining model for {epochs} epochs with batch size {batch_size}...")
    
    history = model.fit(
        X_train, y_train,
        epochs=epochs,
        batch_size=batch_size,
        verbose=1,
        shuffle=False
    )
    
    return history

def make_predictions(model, X_test, scaler):
    """
    Make predictions on test data and inverse transform.
    
    Args:
        model: Trained Keras model
        X_test: Test input data
        scaler: MinMaxScaler used for normalization
    
    Returns:
        numpy.array: Inverse-transformed predictions
    """
    print("\nMaking predictions...")
    
    # Make predictions
    predictions = model.predict(X_test)
    
    # Inverse transform predictions
    predictions = scaler.inverse_transform(predictions)
    
    return predictions

def evaluate_model(y_true, y_pred):
    """
    Evaluate model performance using various metrics.
    
    Args:
        y_true: True values
        y_pred: Predicted values
    """
    mse = mean_squared_error(y_true, y_pred)
    rmse = np.sqrt(mse)
    mae = mean_absolute_error(y_true, y_pred)
    
    print(f"\nModel Performance:")
    print(f"Mean Squared Error (MSE): {mse:.4f}")
    print(f"Root Mean Squared Error (RMSE): {rmse:.4f}")
    print(f"Mean Absolute Error (MAE): {mae:.4f}")

def plot_results(y_true, y_pred, ticker):
    """
    Plot actual vs predicted stock prices.
    
    Args:
        y_true: Actual prices
        y_pred: Predicted prices
        ticker (str): Stock ticker symbol
    """
    plt.figure(figsize=(12, 6))
    plt.plot(y_true, label='Actual Prices', color='blue', linewidth=2)
    plt.plot(y_pred, label='Predicted Prices', color='red', linewidth=2)
    plt.title(f'{ticker} Stock Price Prediction - Actual vs Predicted')
    plt.xlabel('Time')
    plt.ylabel('Stock Price ($)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()

def predict_next_day(model, last_sequence, scaler):
    """
    Predict the next day's closing price.
    
    Args:
        model: Trained Keras model
        last_sequence: Last 60 days of normalized data
        scaler: MinMaxScaler for inverse transformation
    
    Returns:
        float: Predicted next day's closing price
    """
    # Reshape for prediction
    last_sequence = last_sequence.reshape(1, last_sequence.shape[0], 1)
    
    # Make prediction
    next_day_scaled = model.predict(last_sequence)
    
    # Inverse transform
    next_day_price = scaler.inverse_transform(next_day_scaled)[0][0]
    
    return next_day_price

def main():
    """
    Main function to orchestrate the stock price prediction process.
    """
    # Get user input
    ticker, start_date, end_date = get_user_input()
    
    # Download stock data
    stock_data = download_stock_data(ticker, start_date, end_date)
    if stock_data is None:
        return
    
    # Preprocess data
    X, y, scaler, original_data = preprocess_data(stock_data, time_step=60)
    
    # Split data
    X_train, X_test, y_train, y_test = split_data(X, y, train_ratio=0.8)
    
    # Build model
    model = build_lstm_model((X_train.shape[1], 1))
    
    # Train model
    history = train_model(model, X_train, y_train, epochs=20, batch_size=32)
    
    # Make predictions
    predictions = make_predictions(model, X_test, scaler)
    
    # Inverse transform actual test values for comparison
    y_test_actual = scaler.inverse_transform(y_test.reshape(-1, 1))
    
    # Evaluate model
    evaluate_model(y_test_actual, predictions)
    
    # Plot results
    plot_results(y_test_actual, predictions, ticker)
    
    # Predict next day's price
    last_60_days = X[-1]  # Last sequence from the dataset
    next_day_price = predict_next_day(model, last_60_days, scaler)
    
    print(f"\nPredicted next day's closing price for {ticker}: ${next_day_price:.2f}")
    
    # Display current price for reference
    current_price = original_data[-1][0]
    print(f"Last known closing price: ${current_price:.2f}")
    
    price_change = next_day_price - current_price
    price_change_percent = (price_change / current_price) * 100
    
    print(f"Predicted change: ${price_change:.2f} ({price_change_percent:+.2f}%)")

if __name__ == "__main__":
    main()
