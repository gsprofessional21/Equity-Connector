import sqlite3
import csv
from datetime import datetime
from tabulate import tabulate

def query_all_stocks():
    """Display all stock prices from database"""
    conn = sqlite3.connect('equity_prices.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT ticker, exchange, date, previous_close, last_price, open_price, high_price, low_price, vwap FROM stock_prices ORDER BY ticker')
    results = cursor.fetchall()
    conn.close()
    
    if not results:
        print("No data found in database")
        return
    
    headers = ['Ticker', 'Exchange', 'Date', 'Prev Close', 'Last Price', 'Open', 'High', 'Low', 'VWAP']
    print("\n" + "="*120)
    print("Stock Price Data")
    print("="*120)
    print(tabulate(results, headers=headers, tablefmt="grid", floatfmt=".2f"))
    print("="*120 + "\n")

def export_to_csv(filename='stock_prices_export.csv'):
    """Export stock data to CSV file"""
    conn = sqlite3.connect('equity_prices.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT ticker, exchange, date, previous_close, last_price, open_price, high_price, low_price, vwap FROM stock_prices ORDER BY date DESC, ticker')
    results = cursor.fetchall()
    conn.close()
    
    if not results:
        print("No data found to export")
        return
    
    with open(filename, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['Ticker', 'Exchange', 'Date', 'Prev Close', 'Last Price', 'Open', 'High', 'Low', 'VWAP'])
        writer.writerows(results)
    
    print(f"✓ Data exported to {filename}")

def query_by_date(date_str):
    """Query stocks by specific date"""
    conn = sqlite3.connect('equity_prices.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT ticker, exchange, date, previous_close, last_price, open_price, high_price, low_price, vwap FROM stock_prices WHERE date = ? ORDER BY ticker', (date_str,))
    results = cursor.fetchall()
    conn.close()
    
    if not results:
        print(f"No data found for date: {date_str}")
        return
    
    headers = ['Ticker', 'Exchange', 'Date', 'Prev Close', 'Last Price', 'Open', 'High', 'Low', 'VWAP']
    print("\n" + "="*120)
    print(f"Stock Prices for {date_str}")
    print("="*120)
    print(tabulate(results, headers=headers, tablefmt="grid", floatfmt=".2f"))
    print("="*120 + "\n")

def query_by_ticker(ticker):
    """Query specific stock price history"""
    conn = sqlite3.connect('equity_prices.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT ticker, exchange, date, previous_close, last_price, open_price, high_price, low_price, vwap FROM stock_prices WHERE ticker = ? ORDER BY date DESC', (ticker,))
    results = cursor.fetchall()
    conn.close()
    
    if not results:
        print(f"No data found for ticker: {ticker}")
        return
    
    headers = ['Ticker', 'Exchange', 'Date', 'Prev Close', 'Last Price', 'Open', 'High', 'Low', 'VWAP']
    print("\n" + "="*120)
    print(f"Price History for {ticker}")
    print("="*120)
    print(tabulate(results, headers=headers, tablefmt="grid", floatfmt=".2f"))
    print("="*120 + "\n")

def get_statistics():
    """Get statistics from database"""
    conn = sqlite3.connect('equity_prices.db')
    cursor = conn.cursor()
    
    cursor.execute('SELECT COUNT(*) FROM stock_prices')
    total_records = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(DISTINCT ticker) FROM stock_prices')
    total_stocks = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(DISTINCT date) FROM stock_prices')
    total_dates = cursor.fetchone()[0]
    
    cursor.execute('SELECT MAX(fetched_at) FROM stock_prices')
    last_update = cursor.fetchone()[0]
    
    conn.close()
    
    print("\n" + "="*50)
    print("Database Statistics")
    print("="*50)
    print(f"Total Records: {total_records}")
    print(f"Total Stocks: {total_stocks}")
    print(f"Total Dates: {total_dates}")
    print(f"Last Updated: {last_update}")
    print("="*50 + "\n")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) < 2:
        print("\nUsage:")
        print("  python query_stock_data.py all              - Show all stock prices")
        print("  python query_stock_data.py export           - Export to CSV")
        print("  python query_stock_data.py date <YYYY-MM-DD> - Query by date")
        print("  python query_stock_data.py ticker <TICKER>  - Query by ticker")
        print("  python query_stock_data.py stats            - Show statistics\n")
    else:
        command = sys.argv[1].lower()
        
        if command == "all":
            query_all_stocks()
        elif command == "export":
            export_to_csv()
        elif command == "date" and len(sys.argv) > 2:
            query_by_date(sys.argv[2])
        elif command == "ticker" and len(sys.argv) > 2:
            query_by_ticker(sys.argv[2])
        elif command == "stats":
            get_statistics()
        else:
            print("Invalid command")
