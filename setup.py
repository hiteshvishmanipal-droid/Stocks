from setuptools import setup, find_packages

setup(
    name="stock-price-predictor",
    version="1.0.0",
    description="Stock Price Prediction App with BSE/NSE/US stocks",
    packages=find_packages(),
    install_requires=[
        "Flask>=2.0.0",
        "yfinance>=0.2.0",
        "pandas>=1.5.0",
        "numpy>=1.21.0",
        "matplotlib>=3.5.0",
        "scikit-learn>=1.0.0",
        "gunicorn>=20.0.0",
    ],
    python_requires=">=3.8",
)
