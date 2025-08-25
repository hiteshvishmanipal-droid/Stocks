"""
Stock Price Prediction Web UI
A beautiful Streamlit interface for stock analysis and prediction
"""

import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
import plotly.graph_objects as go
import plotly.express as px
from sklearn.preprocessing import MinMaxScaler
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

# Page configuration
st.set_page_config(
    page_title="📈 Stock Price Predictor",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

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

@st.cache_data
def download_stock_data(ticker, start_date, end_date):
    """Download stock data with caching."""
    try:
        data = yf.download(ticker, start=start_date, end=end_date)
        if data.empty:
            return None
        return data
    except:
        return None

def calculate_technical_indicators(data):
    """Calculate technical indicators."""
    df = data.copy()
    
    # Moving averages
    df['MA20'] = df['Close'].rolling(window=20).mean()
    df['MA50'] = df['Close'].rolling(window=50).mean()
    
    # RSI
    delta = df['Close'].diff()
    gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
    loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
    rs = gain / loss
    df['RSI'] = 100 - (100 / (1 + rs))
    
    # Bollinger Bands
    df['BB_Middle'] = df['Close'].rolling(window=20).mean()
    bb_std = df['Close'].rolling(window=20).std()
    df['BB_Upper'] = df['BB_Middle'] + (bb_std * 2)
    df['BB_Lower'] = df['BB_Middle'] - (bb_std * 2)
    
    return df

def create_price_chart(data, ticker):
    """Create interactive price chart."""
    fig = go.Figure()
    
    # Candlestick chart
    fig.add_trace(go.Candlestick(
        x=data.index,
        open=data['Open'],
        high=data['High'],
        low=data['Low'],
        close=data['Close'],
        name='Price'
    ))
    
    # Moving averages
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data['MA20'],
        mode='lines',
        name='MA20',
        line=dict(color='orange', width=1)
    ))
    
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data['MA50'],
        mode='lines',
        name='MA50',
        line=dict(color='red', width=1)
    ))
    
    fig.update_layout(
        title=f'{ticker} Stock Price Chart',
        yaxis_title='Price',
        xaxis_title='Date',
        template='plotly_white',
        height=500
    )
    
    return fig

def create_volume_chart(data):
    """Create volume chart."""
    fig = go.Figure()
    
    colors = ['red' if close < open else 'green' 
              for close, open in zip(data['Close'], data['Open'])]
    
    fig.add_trace(go.Bar(
        x=data.index,
        y=data['Volume'],
        marker_color=colors,
        name='Volume'
    ))
    
    fig.update_layout(
        title='Trading Volume',
        yaxis_title='Volume',
        xaxis_title='Date',
        template='plotly_white',
        height=300
    )
    
    return fig

def create_technical_chart(data):
    """Create technical indicators chart."""
    fig = go.Figure()
    
    # RSI
    fig.add_trace(go.Scatter(
        x=data.index,
        y=data['RSI'],
        mode='lines',
        name='RSI',
        line=dict(color='purple')
    ))
    
    # RSI levels
    fig.add_hline(y=70, line_dash="dash", line_color="red", annotation_text="Overbought (70)")
    fig.add_hline(y=30, line_dash="dash", line_color="green", annotation_text="Oversold (30)")
    
    fig.update_layout(
        title='RSI (Relative Strength Index)',
        yaxis_title='RSI',
        xaxis_title='Date',
        template='plotly_white',
        height=300,
        yaxis=dict(range=[0, 100])
    )
    
    return fig

def simple_prediction(data, ticker):
    """Simple moving average prediction."""
    close_prices = data['Close']
    ma_short = close_prices.rolling(window=20).mean()
    ma_long = close_prices.rolling(window=40).mean()
    
    last_price = float(close_prices.iloc[-1])
    last_ma_short = float(ma_short.iloc[-1])
    last_ma_long = float(ma_long.iloc[-1])
    
    if last_ma_short > last_ma_long:
        trend = "📈 Upward"
        predicted_change = 0.01
        trend_color = "green"
    else:
        trend = "📉 Downward"
        predicted_change = -0.01
        trend_color = "red"
    
    predicted_price = last_price * (1 + predicted_change)
    currency = get_currency_symbol(ticker)
    
    return {
        'current_price': last_price,
        'predicted_price': predicted_price,
        'change': predicted_price - last_price,
        'change_percent': predicted_change * 100,
        'trend': trend,
        'trend_color': trend_color,
        'currency': currency,
        'ma_short': last_ma_short,
        'ma_long': last_ma_long
    }

# Main UI
def main():
    # Header
    st.title("📈 Stock Price Predictor")
    st.markdown("### Analyze stocks with technical indicators and predictions")
    
    # Sidebar
    st.sidebar.header("📊 Stock Selection")
    
    # Popular stocks by region
    stock_categories = {
        "🇺🇸 US Stocks": ["AAPL", "GOOGL", "MSFT", "TSLA", "AMZN", "NVDA", "META"],
        "🇮🇳 Indian Stocks": ["TCS.NS", "INFY.NS", "RELIANCE.NS", "HDFCBANK.NS", "WIPRO.NS", "ITC.NS"],
        "🇬🇧 UK Stocks": ["TSCO.L", "BP.L", "SHEL.L", "AZN.L"],
        "🇩🇪 German Stocks": ["SAP.DE", "SIE.DE", "ALV.DE"],
        "🇯🇵 Japanese Stocks": ["7203.T", "6758.T", "9984.T"]
    }
    
    # Stock selection
    category = st.sidebar.selectbox("Select Category", list(stock_categories.keys()))
    popular_stock = st.sidebar.selectbox("Popular Stocks", stock_categories[category])
    
    # Custom ticker input
    custom_ticker = st.sidebar.text_input("Or enter custom ticker:", value=popular_stock)
    ticker = custom_ticker.upper() if custom_ticker else popular_stock
    
    # Date selection
    st.sidebar.header("📅 Date Range")
    end_date = st.sidebar.date_input("End Date", datetime.now())
    start_date = st.sidebar.date_input("Start Date", end_date - timedelta(days=365))
    
    # Analysis button
    if st.sidebar.button("🔍 Analyze Stock", type="primary"):
        if ticker:
            with st.spinner(f"Downloading data for {ticker}..."):
                data = download_stock_data(ticker, start_date, end_date)
            
            if data is not None and not data.empty:
                # Calculate technical indicators
                data_with_indicators = calculate_technical_indicators(data)
                currency = get_currency_symbol(ticker)
                
                # Main metrics
                col1, col2, col3, col4 = st.columns(4)
                
                current_price = data['Close'].iloc[-1]
                prev_price = data['Close'].iloc[-2]
                price_change = current_price - prev_price
                price_change_pct = (price_change / prev_price) * 100
                
                with col1:
                    st.metric(
                        "Current Price",
                        f"{currency}{current_price:.2f}",
                        f"{price_change:+.2f} ({price_change_pct:+.2f}%)"
                    )
                
                with col2:
                    st.metric(
                        "Volume",
                        f"{data['Volume'].iloc[-1]:,.0f}",
                        f"Avg: {data['Volume'].mean():,.0f}"
                    )
                
                with col3:
                    volatility = data['Close'].pct_change().std() * 100
                    st.metric("Volatility", f"{volatility:.2f}%")
                
                with col4:
                    market_cap = "N/A"  # Would need additional API for market cap
                    st.metric("Data Points", f"{len(data)}")
                
                # Prediction
                prediction = simple_prediction(data, ticker)
                
                st.markdown("---")
                st.subheader("🔮 Next Day Prediction")
                
                pred_col1, pred_col2, pred_col3 = st.columns(3)
                
                with pred_col1:
                    st.metric(
                        "Predicted Price",
                        f"{prediction['currency']}{prediction['predicted_price']:.2f}",
                        f"{prediction['change']:+.2f} ({prediction['change_percent']:+.1f}%)"
                    )
                
                with pred_col2:
                    st.markdown(f"**Trend:** {prediction['trend']}")
                    st.markdown(f"**MA20:** {prediction['currency']}{prediction['ma_short']:.2f}")
                
                with pred_col3:
                    st.markdown(f"**MA40:** {prediction['currency']}{prediction['ma_long']:.2f}")
                    rsi_current = data_with_indicators['RSI'].iloc[-1]
                    if rsi_current > 70:
                        rsi_signal = "🔴 Overbought"
                    elif rsi_current < 30:
                        rsi_signal = "🟢 Oversold"
                    else:
                        rsi_signal = "🟡 Neutral"
                    st.markdown(f"**RSI Signal:** {rsi_signal}")
                
                # Charts
                st.markdown("---")
                
                # Price chart
                st.subheader("📈 Price Chart with Moving Averages")
                price_fig = create_price_chart(data_with_indicators, ticker)
                st.plotly_chart(price_fig, use_container_width=True)
                
                # Volume and Technical charts
                col1, col2 = st.columns(2)
                
                with col1:
                    st.subheader("📊 Trading Volume")
                    volume_fig = create_volume_chart(data)
                    st.plotly_chart(volume_fig, use_container_width=True)
                
                with col2:
                    st.subheader("📉 Technical Indicators")
                    tech_fig = create_technical_chart(data_with_indicators)
                    st.plotly_chart(tech_fig, use_container_width=True)
                
                # Data table
                st.markdown("---")
                st.subheader("📋 Recent Data")
                st.dataframe(
                    data.tail(10).round(2),
                    use_container_width=True
                )
                
                # Statistics
                st.markdown("---")
                st.subheader("📊 Statistics")
                
                stats_col1, stats_col2 = st.columns(2)
                
                with stats_col1:
                    st.write("**Price Statistics:**")
                    st.write(f"• Average: {currency}{data['Close'].mean():.2f}")
                    st.write(f"• Minimum: {currency}{data['Close'].min():.2f}")
                    st.write(f"• Maximum: {currency}{data['Close'].max():.2f}")
                    st.write(f"• Standard Deviation: {currency}{data['Close'].std():.2f}")
                
                with stats_col2:
                    returns = data['Close'].pct_change().dropna()
                    st.write("**Return Statistics:**")
                    st.write(f"• Average Daily Return: {returns.mean()*100:.3f}%")
                    st.write(f"• Return Volatility: {returns.std()*100:.2f}%")
                    st.write(f"• Best Day: {returns.max()*100:.2f}%")
                    st.write(f"• Worst Day: {returns.min()*100:.2f}%")
                
            else:
                st.error(f"❌ Could not download data for {ticker}. Please check the ticker symbol and try again.")
        else:
            st.warning("⚠️ Please enter a stock ticker symbol.")
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: gray;'>
    📈 Stock Price Predictor | Built with Streamlit | 
    ⚠️ For educational purposes only. Not financial advice.
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
