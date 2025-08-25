# Stock Price Prediction with LSTM Neural Network

This Python program predicts future stock prices using Long Short-Term Memory (LSTM) neural networks. It downloads historical stock data, preprocesses it, trains an LSTM model, and makes predictions for future stock prices.

## Features

- **Interactive Input**: Prompts user for stock ticker, start date, and end date
- **Data Download**: Uses `yfinance` to fetch historical stock data
- **Data Preprocessing**: Normalizes data and creates sequences for LSTM training
- **LSTM Model**: Two-layer LSTM architecture with 50 units each
- **Visualization**: Plots actual vs predicted prices
- **Next Day Prediction**: Predicts the next trading day's closing price
- **Performance Metrics**: Calculates MSE, RMSE, and MAE

## Installation

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Install Required Packages

#### Option 1: Using requirements.txt (Recommended)
```bash
pip install -r requirements.txt
```

#### Option 2: Manual Installation
```bash
pip install yfinance tensorflow scikit-learn matplotlib pandas numpy
```

### For GPU Support (Optional)
If you have a compatible NVIDIA GPU and want to accelerate training:
```bash
pip install tensorflow-gpu
```

## Usage

1. **Run the program**:
   ```bash
   python stock_price_predictor.py
   ```

2. **Follow the prompts**:
   - Enter a stock ticker symbol (e.g., AAPL, GOOGL, TSLA)
   - Enter start date in YYYY-MM-DD format (e.g., 2020-01-01)
   - Enter end date in YYYY-MM-DD format (e.g., 2023-12-31)

3. **View results**:
   - The program will display training progress
   - Model performance metrics will be shown
   - A plot comparing actual vs predicted prices will appear
   - Next day's predicted closing price will be displayed

## Example Usage

```
=== Stock Price Prediction with LSTM ===

Enter stock ticker symbol (e.g., AAPL, GOOGL, TSLA): AAPL
Enter start date (YYYY-MM-DD): 2020-01-01
Enter end date (YYYY-MM-DD): 2023-12-31

Downloading data for AAPL from 2020-01-01 to 2023-12-31...
Successfully downloaded 1008 days of data

Preprocessing data...
Created 948 sequences with 60 time steps each

Training set: 758 samples
Test set: 190 samples

Building LSTM model...
...
Predicted next day's closing price for AAPL: $185.42
```

## Model Architecture

The LSTM model consists of:
- **Input Layer**: Sequences of 60 previous days
- **LSTM Layer 1**: 50 units with return_sequences=True
- **LSTM Layer 2**: 50 units
- **Dense Output Layer**: 1 unit (predicted price)
- **Optimizer**: Adam with learning rate 0.001
- **Loss Function**: Mean Squared Error

## Data Processing

1. **Data Source**: Historical stock data from Yahoo Finance
2. **Feature**: Closing prices only
3. **Normalization**: MinMaxScaler (0-1 range)
4. **Sequence Length**: 60 days (time steps)
5. **Train/Test Split**: 80/20

## Training Parameters

- **Epochs**: 20
- **Batch Size**: 32
- **Validation**: None (uses all training data)
- **Shuffle**: False (maintains temporal order)

## Performance Metrics

The program calculates and displays:
- **MSE (Mean Squared Error)**: Average squared differences
- **RMSE (Root Mean Squared Error)**: Square root of MSE
- **MAE (Mean Absolute Error)**: Average absolute differences

## Limitations and Considerations

1. **Market Volatility**: Stock markets are inherently unpredictable
2. **External Factors**: The model doesn't account for news, events, or market sentiment
3. **Historical Data**: Past performance doesn't guarantee future results
4. **Short-term Predictions**: Best suited for short-term price movements
5. **Data Quality**: Predictions depend on the quality and quantity of historical data

## Troubleshooting

### Common Issues

1. **Import Errors**: Ensure all required packages are installed
2. **Data Download Fails**: Check internet connection and ticker symbol validity
3. **Memory Issues**: Reduce the dataset size or use a machine with more RAM
4. **GPU Issues**: Install appropriate CUDA drivers for TensorFlow GPU support

### Tips for Better Results

1. **More Data**: Use longer historical periods (2+ years)
2. **Feature Engineering**: Consider adding volume, moving averages, or technical indicators
3. **Hyperparameter Tuning**: Experiment with different LSTM units, layers, or learning rates
4. **Ensemble Methods**: Combine multiple models for better predictions

## File Structure

```
stocks/
├── stock_price_predictor.py    # Main program file
├── requirements.txt            # Package dependencies
└── README.md                  # This file
```

## License

This project is for educational purposes. Use at your own risk for actual trading decisions.

## Disclaimer

This software is for educational and research purposes only. Stock market predictions are inherently uncertain, and this tool should not be used as the sole basis for investment decisions. Always consult with financial professionals and conduct your own research before making investment choices.
