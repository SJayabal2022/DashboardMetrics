# Policy Transaction Analyzer

A Python script that reads CSV files and summarizes policy transactions with comprehensive charts for today's data.

## Features

- **Today's Data Focus**: Automatically filters and analyzes only today's transactions
- **Comprehensive Charts**: Creates 6 different visualizations including:
  - Transaction amount distribution
  - Product/Policy type breakdown (pie chart)
  - Regional transaction comparison
  - Product/Policy type amount comparison
  - Transaction timeline
  - Summary statistics
- **Flexible CSV Support**: Works with various CSV formats and column names
- **Error Handling**: Robust error handling for missing files and invalid data
- **Multiple Output Formats**: Generates PNG charts and CSV summaries

## Files Created

### Main Script
- `policy_transactions_today.py` - Main analyzer script

### Example Usage
- `example_policy_usage.py` - Demonstrates different usage scenarios

### Generated Files (when run)
- `policy_transactions_[DATE].csv` - Sample data for today
- `policy_summary_[DATE].csv` - Today's filtered transactions
- `policy_summary_[DATE]_summary.csv` - Summary statistics
- `policy_transactions_[DATE].png` - Dashboard visualization

## Installation

1. Ensure you have Python 3.7+ installed
2. Install required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Usage

```python
from policy_transactions_today import PolicyTransactionAnalyzer

# Initialize with your CSV file
analyzer = PolicyTransactionAnalyzer('your_policy_data.csv')

# Print today's summary report
analyzer.print_today_report()

# Create charts
analyzer.create_today_charts()

# Save summary to CSV
analyzer.save_today_summary_to_csv()
```

### CSV File Format

The script expects a CSV file with these columns:
- `Date` - Transaction date (various formats supported)
- `Amount` - Transaction amount
- `Product` - Product/Policy type
- `Region` - Geographic region

Example CSV format:
```csv
Region,Product,Amount,Date
North,Auto Insurance,1500.50,2024-01-15 09:30:00
South,Home Insurance,2500.75,2024-01-15 10:15:00
East,Life Insurance,800.25,2024-01-15 11:00:00
```

### Running the Script

1. **Main Script**: Creates sample data and analyzes it
   ```bash
   python policy_transactions_today.py
   ```

2. **Example Usage**: Shows different scenarios
   ```bash
   python example_policy_usage.py
   ```

## Features in Detail

### 1. Data Loading and Validation
- Automatically detects and handles missing files
- Validates numeric amounts and removes invalid entries
- Supports multiple date formats
- Provides detailed error messages

### 2. Today's Data Filtering
- Automatically filters transactions for today's date
- Handles different time zones and date formats
- Provides count of today's transactions

### 3. Comprehensive Analysis
- **Overall Statistics**: Total amount, average, min/max, transaction count
- **Product Breakdown**: Analysis by policy type with counts and amounts
- **Regional Analysis**: Geographic breakdown of transactions
- **Timeline Analysis**: Transaction patterns throughout the day

### 4. Visual Dashboard
The script creates a comprehensive dashboard with 6 charts:

1. **Transaction Amount Distribution** - Histogram showing amount ranges
2. **Product/Policy Type Distribution** - Pie chart of policy types
3. **Regional Transaction Comparison** - Bar chart by region
4. **Product Amount Comparison** - Bar chart by product type
5. **Transaction Timeline** - Line chart showing transaction patterns
6. **Summary Statistics** - Text summary of key metrics

### 5. Output Files
- **PNG Dashboard**: High-resolution visualization (300 DPI)
- **CSV Summary**: Detailed transaction data for today
- **Summary Statistics**: Aggregated metrics in CSV format

## Error Handling

The script handles various error scenarios:
- Missing CSV files
- Invalid date formats
- Non-numeric amounts
- Empty datasets
- Missing required columns

## Customization

### Modifying Chart Styles
```python
# In the create_today_charts method, you can customize:
plt.style.use('seaborn-v0_8')  # Change style
fig = plt.figure(figsize=(16, 12))  # Adjust figure size
```

### Adding New Analysis
```python
def get_custom_analysis(self):
    """Add your custom analysis here"""
    if 'Amount' in self.today_data.columns:
        # Your custom calculations
        return custom_results
```

### Supporting Different CSV Formats
The script is designed to be flexible with column names. You can modify the `load_data()` method to support different column naming conventions.

## Example Output

### Console Report
```
======================================================================
POLICY TRANSACTION SUMMARY REPORT - 2025-08-04
======================================================================

TODAY'S OVERALL STATISTICS:
Total Amount Collected: $45,922.79
Total Transactions: 25
Average Transaction: $1836.91
Minimum Transaction: $270.96
Maximum Transaction: $4869.90

PRODUCT/POLICY TYPE BREAKDOWN:
----------------------------------------
Auto Insurance: 6 transactions ($7,863.00)
Health Insurance: 5 transactions ($4,360.80)
Business Insurance: 5 transactions ($17,809.57)
Home Insurance: 5 transactions ($11,621.86)
Life Insurance: 4 transactions ($4,267.56)

REGIONAL BREAKDOWN:
----------------------------------------
North: 4 transactions ($7,091.68)
South: 5 transactions ($5,257.43)
East: 2 transactions ($2,390.42)
West: 4 transactions ($9,637.48)
Central: 5 transactions ($5,257.43)
```

### Generated Files
- `policy_transactions_2025-08-04.png` - Visual dashboard
- `policy_summary_2025-08-04.csv` - Today's transactions
- `policy_summary_2025-08-04_summary.csv` - Summary statistics

## Dependencies

- `pandas` >= 1.3.0 - Data manipulation and analysis
- `matplotlib` >= 3.5.0 - Chart creation
- `seaborn` >= 0.11.0 - Enhanced plotting styles
- `numpy` - Numerical operations

## Troubleshooting

### Common Issues

1. **"No module named 'seaborn'"**
   ```bash
   pip install seaborn
   ```

2. **"No transactions found for today"**
   - Check your CSV file has today's date
   - Verify date format is supported

3. **"CSV file not found"**
   - Ensure the CSV file path is correct
   - Check file permissions

4. **Charts not displaying**
   - Ensure matplotlib backend is properly configured
   - Check if running in an environment that supports GUI

### Getting Help

If you encounter issues:
1. Check the console output for error messages
2. Verify your CSV file format matches the expected structure
3. Ensure all dependencies are installed
4. Check that your data contains today's transactions

## License

This script is provided as-is for educational and business use. Feel free to modify and adapt for your specific needs. 