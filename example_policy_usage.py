#!/usr/bin/env python3
"""
Example usage of the PolicyTransactionAnalyzer

This script demonstrates how to use the PolicyTransactionAnalyzer
with different CSV file formats and data sources.
"""

from policy_transactions_today import PolicyTransactionAnalyzer
import pandas as pd
from datetime import date

def example_with_existing_sales_data():
    """
    Example using the existing sales_data.csv file
    """
    print("="*60)
    print("EXAMPLE 1: Using existing sales_data.csv")
    print("="*60)
    
    try:
        # Use the existing sales_data.csv file
        analyzer = PolicyTransactionAnalyzer('sales_data.csv')
        
        # Print today's report
        analyzer.print_today_report()
        
        # Create charts
        analyzer.create_today_charts()
        
        # Save summary
        analyzer.save_today_summary_to_csv('sales_policy_summary.csv')
        
    except Exception as e:
        print(f"Error with sales_data.csv: {e}")
        print("This is expected if there are no transactions for today in the file.")

def example_with_custom_csv():
    """
    Example using a custom CSV file with policy transaction data
    """
    print("\n" + "="*60)
    print("EXAMPLE 2: Using custom policy transaction data")
    print("="*60)
    
    # Create a custom CSV with today's data
    today = date.today()
    
    # Sample policy transaction data
    custom_data = {
        'Region': ['North', 'South', 'East', 'West', 'Central', 'North', 'South'],
        'Product': ['Auto Insurance', 'Home Insurance', 'Life Insurance', 'Health Insurance', 
                   'Business Insurance', 'Auto Insurance', 'Home Insurance'],
        'Amount': [1200.50, 2500.75, 800.25, 1500.00, 3500.80, 1800.30, 2200.45],
        'Date': [f'{today} 09:30:00', f'{today} 10:15:00', f'{today} 11:00:00', 
                f'{today} 12:30:00', f'{today} 14:00:00', f'{today} 15:30:00', f'{today} 16:45:00']
    }
    
    # Create DataFrame and save to CSV
    df = pd.DataFrame(custom_data)
    custom_file = 'custom_policy_data.csv'
    df.to_csv(custom_file, index=False)
    print(f"Created custom policy data file: {custom_file}")
    
    # Analyze the custom data
    analyzer = PolicyTransactionAnalyzer(custom_file)
    
    # Print today's report
    analyzer.print_today_report()
    
    # Create charts
    analyzer.create_today_charts()
    
    # Save summary
    analyzer.save_today_summary_to_csv('custom_policy_summary.csv')

def example_with_different_date_format():
    """
    Example showing how to handle different date formats
    """
    print("\n" + "="*60)
    print("EXAMPLE 3: Handling different date formats")
    print("="*60)
    
    today = date.today()
    
    # Create data with different date format
    date_formats_data = {
        'Region': ['North', 'South', 'East'],
        'Product': ['Auto Insurance', 'Home Insurance', 'Life Insurance'],
        'Amount': [1500.00, 2800.50, 950.75],
        'Date': [f'{today.strftime("%m/%d/%Y")} 10:00', 
                f'{today.strftime("%d-%m-%Y")} 14:30',
                f'{today.strftime("%Y-%m-%d")} 16:00']
    }
    
    # Create DataFrame and save to CSV
    df = pd.DataFrame(date_formats_data)
    date_format_file = 'date_format_example.csv'
    df.to_csv(date_format_file, index=False)
    print(f"Created date format example file: {date_format_file}")
    
    # Analyze the data
    analyzer = PolicyTransactionAnalyzer(date_format_file)
    
    # Print today's report
    analyzer.print_today_report()
    
    # Create charts
    analyzer.create_today_charts()

def example_error_handling():
    """
    Example showing error handling for missing or invalid files
    """
    print("\n" + "="*60)
    print("EXAMPLE 4: Error handling")
    print("="*60)
    
    # Try to analyze a non-existent file
    print("Testing with non-existent file...")
    try:
        analyzer = PolicyTransactionAnalyzer('non_existent_file.csv')
    except Exception as e:
        print(f"Expected error: {e}")
    
    # Try to analyze a file with invalid data
    print("\nTesting with invalid data...")
    invalid_data = {
        'Region': ['North', 'South'],
        'Product': ['Auto Insurance', 'Home Insurance'],
        'Amount': ['invalid', 'also_invalid'],  # Invalid amounts
        'Date': ['2024-01-01', '2024-01-02']
    }
    
    df = pd.DataFrame(invalid_data)
    invalid_file = 'invalid_data.csv'
    df.to_csv(invalid_file, index=False)
    
    analyzer = PolicyTransactionAnalyzer(invalid_file)
    analyzer.print_today_report()

def main():
    """
    Main function to run all examples
    """
    print("POLICY TRANSACTION ANALYZER - EXAMPLE USAGE")
    print("="*60)
    
    # Run examples
    example_with_existing_sales_data()
    example_with_custom_csv()
    example_with_different_date_format()
    example_error_handling()
    
    print("\n" + "="*60)
    print("ALL EXAMPLES COMPLETED!")
    print("="*60)
    print("\nGenerated files:")
    print("- custom_policy_data.csv")
    print("- custom_policy_summary.csv")
    print("- custom_policy_summary_summary.csv")
    print("- date_format_example.csv")
    print("- invalid_data.csv")
    print("- policy_transactions_[today].png (if charts were created)")

if __name__ == "__main__":
    main() 