import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, date
import os
import numpy as np

class PolicyTransactionAnalyzer:
    def __init__(self, csv_file):
        """
        Initialize the PolicyTransactionAnalyzer with a CSV file path.
        
        Args:
            csv_file (str): Path to the CSV file containing policy transaction data
        """
        self.csv_file = csv_file
        self.data = None
        self.today_data = None
        self.load_data()
        self.filter_today_data()
    
    def load_data(self):
        """
        Load and validate the CSV data for policy transactions.
        """
        try:
            # Check if file exists
            if not os.path.exists(self.csv_file):
                raise FileNotFoundError(f"CSV file '{self.csv_file}' not found.")
            
            # Read CSV file
            self.data = pd.read_csv(self.csv_file)
            
            # Convert date column to datetime
            if 'Date' in self.data.columns:
                self.data['Date'] = pd.to_datetime(self.data['Date'], errors='coerce')
            
            # Convert Amount to numeric
            if 'Amount' in self.data.columns:
                self.data['Amount'] = pd.to_numeric(self.data['Amount'], errors='coerce')
                # Remove rows with invalid amounts
                invalid_rows = self.data['Amount'].isna()
                if invalid_rows.any():
                    print(f"Warning: {invalid_rows.sum()} rows with invalid amounts were removed.")
                    self.data = self.data.dropna(subset=['Amount'])
            
            print(f"Successfully loaded {len(self.data)} transaction records.")
            print(f"Columns available: {list(self.data.columns)}")
            
        except Exception as e:
            print(f"Error loading data: {e}")
            self.data = None
    
    def filter_today_data(self):
        """
        Filter data for today's transactions only.
        """
        if self.data is None:
            return
        
        today = date.today()
        self.today_data = self.data[self.data['Date'].dt.date == today].copy()
        
        print(f"Found {len(self.today_data)} transactions for today ({today})")
    
    def get_today_summary(self):
        """
        Generate a summary of today's policy transactions.
        
        Returns:
            dict: Summary statistics for today
        """
        if self.today_data is None or len(self.today_data) == 0:
            print("No transactions found for today.")
            return None
        
        summary = {}
        
        # Basic statistics
        if 'Amount' in self.today_data.columns:
            summary['total_amount'] = self.today_data['Amount'].sum()
            summary['avg_amount'] = self.today_data['Amount'].mean()
            summary['min_amount'] = self.today_data['Amount'].min()
            summary['max_amount'] = self.today_data['Amount'].max()
            summary['total_transactions'] = len(self.today_data)
        
        # Product/Policy type breakdown
        if 'Product' in self.today_data.columns:
            summary['product_breakdown'] = self.today_data['Product'].value_counts()
            summary['product_totals'] = self.today_data.groupby('Product')['Amount'].sum()
        
        # Region breakdown
        if 'Region' in self.today_data.columns:
            summary['region_breakdown'] = self.today_data['Region'].value_counts()
            summary['region_totals'] = self.today_data.groupby('Region')['Amount'].sum()
        
        return summary
    
    def print_today_report(self):
        """
        Print a comprehensive summary report for today's transactions.
        """
        if self.today_data is None or len(self.today_data) == 0:
            print("No transactions found for today.")
            return
        
        summary = self.get_today_summary()
        if summary is None:
            return
        
        today = date.today()
        
        print("\n" + "="*70)
        print(f"POLICY TRANSACTION SUMMARY REPORT - {today}")
        print("="*70)
        
        # Overall statistics
        if 'total_amount' in summary:
            print(f"\nTODAY'S OVERALL STATISTICS:")
            print(f"Total Amount Collected: ${summary['total_amount']:,.2f}")
            print(f"Total Transactions: {summary['total_transactions']:,}")
            print(f"Average Transaction: ${summary['avg_amount']:.2f}")
            print(f"Minimum Transaction: ${summary['min_amount']:.2f}")
            print(f"Maximum Transaction: ${summary['max_amount']:.2f}")
        
        # Product breakdown
        if 'product_breakdown' in summary:
            print(f"\nPRODUCT/POLICY TYPE BREAKDOWN:")
            print("-" * 40)
            for product, count in summary['product_breakdown'].items():
                amount = summary['product_totals'].get(product, 0)
                print(f"{product}: {count} transactions (${amount:,.2f})")
        
        # Region breakdown
        if 'region_breakdown' in summary:
            print(f"\nREGIONAL BREAKDOWN:")
            print("-" * 40)
            for region in summary['region_breakdown'].index:
                count = summary['region_breakdown'][region]
                amount = summary['region_totals'].get(region, 0)
                print(f"{region}: {count} transactions (${amount:,.2f})")
    
    def create_today_charts(self, save_plot=True):
        """
        Create comprehensive charts for today's policy transactions.
        
        Args:
            save_plot (bool): Whether to save the plot as an image
        """
        if self.today_data is None or len(self.today_data) == 0:
            print("No transactions found for today. Cannot create charts.")
            return
        
        try:
            # Set style
            plt.style.use('seaborn-v0_8')
            
            # Create figure with subplots
            fig = plt.figure(figsize=(16, 12))
            
            # Define grid layout
            gs = fig.add_gridspec(2, 3, hspace=0.3, wspace=0.3)
            
            today = date.today()
            
            # 1. Transaction Amount Distribution (top left)
            ax1 = fig.add_subplot(gs[0, 0])
            if 'Amount' in self.today_data.columns:
                self.today_data['Amount'].hist(bins=10, ax=ax1, color='lightblue', edgecolor='navy', alpha=0.7)
                ax1.set_title('Today\'s Transaction Amount Distribution', fontsize=12, fontweight='bold')
                ax1.set_xlabel('Transaction Amount ($)')
                ax1.set_ylabel('Frequency')
            
            # 2. Product/Policy Type Breakdown (top center)
            ax2 = fig.add_subplot(gs[0, 1])
            if 'Product' in self.today_data.columns:
                product_counts = self.today_data['Product'].value_counts()
                colors = plt.cm.Set3(np.linspace(0, 1, len(product_counts)))
                wedges, texts, autotexts = ax2.pie(product_counts.values, labels=product_counts.index, 
                                                  autopct='%1.1f%%', colors=colors, startangle=90)
                ax2.set_title('Today\'s Product/Policy Type Distribution', fontsize=12, fontweight='bold')
                
                # Make text more readable
                for autotext in autotexts:
                    autotext.set_color('white')
                    autotext.set_fontweight('bold')
            
            # 3. Regional Transaction Comparison (top right)
            ax3 = fig.add_subplot(gs[0, 2])
            if 'Region' in self.today_data.columns:
                region_totals = self.today_data.groupby('Region')['Amount'].sum()
                if len(region_totals) > 0:
                    bars = ax3.bar(region_totals.index, region_totals.values, color='lightgreen', edgecolor='darkgreen')
                    ax3.set_title('Today\'s Total Amount by Region', fontsize=12, fontweight='bold')
                    ax3.set_ylabel('Total Amount ($)')
                    ax3.tick_params(axis='x', rotation=45)
                    
                    # Add value labels on bars
                    for bar in bars:
                        height = bar.get_height()
                        ax3.text(bar.get_x() + bar.get_width()/2., height + max(region_totals.values) * 0.01,
                                f'${height:,.0f}', ha='center', va='bottom', fontweight='bold')
            
            # 4. Product/Policy Type Amount Comparison (bottom left)
            ax4 = fig.add_subplot(gs[1, 0])
            if 'Product' in self.today_data.columns:
                product_totals = self.today_data.groupby('Product')['Amount'].sum()
                if len(product_totals) > 0:
                    bars = ax4.bar(product_totals.index, product_totals.values, color='gold', edgecolor='orange')
                    ax4.set_title('Today\'s Total Amount by Product/Policy Type', fontsize=12, fontweight='bold')
                    ax4.set_ylabel('Total Amount ($)')
                    ax4.tick_params(axis='x', rotation=45)
                    
                    # Add value labels
                    for bar in bars:
                        height = bar.get_height()
                        ax4.text(bar.get_x() + bar.get_width()/2., height + max(product_totals.values) * 0.01,
                                f'${height:,.0f}', ha='center', va='bottom', fontweight='bold')
            
            # 5. Transaction Timeline (bottom center)
            ax5 = fig.add_subplot(gs[1, 1])
            if 'Date' in self.today_data.columns:
                # Group by hour if time is available, otherwise show all transactions
                if self.today_data['Date'].dt.hour.nunique() > 1:
                    hourly_data = self.today_data.groupby(self.today_data['Date'].dt.hour)['Amount'].sum()
                    ax5.plot(hourly_data.index, hourly_data.values, marker='o', linewidth=2, markersize=6, color='red')
                    ax5.set_title('Today\'s Transaction Timeline (by Hour)', fontsize=12, fontweight='bold')
                    ax5.set_xlabel('Hour of Day')
                    ax5.set_ylabel('Total Amount ($)')
                else:
                    # Show transaction amounts in order
                    ax5.plot(range(len(self.today_data)), self.today_data['Amount'], marker='o', linewidth=2, markersize=6, color='red')
                    ax5.set_title('Today\'s Transaction Timeline', fontsize=12, fontweight='bold')
                    ax5.set_xlabel('Transaction Number')
                    ax5.set_ylabel('Amount ($)')
                ax5.grid(True, alpha=0.3)
            
            # 6. Summary Statistics (bottom right)
            ax6 = fig.add_subplot(gs[1, 2])
            ax6.axis('off')
            
            if 'Amount' in self.today_data.columns:
                summary = self.get_today_summary()
                stats_text = f"""
                TODAY'S SUMMARY STATISTICS
                Date: {today}
                
                Total Amount: ${summary['total_amount']:,.2f}
                Total Transactions: {summary['total_transactions']:,}
                Average Transaction: ${summary['avg_amount']:.2f}
                Min Transaction: ${summary['min_amount']:.2f}
                Max Transaction: ${summary['max_amount']:.2f}
                
                Unique Products: {self.today_data['Product'].nunique() if 'Product' in self.today_data.columns else 'N/A'}
                Unique Regions: {self.today_data['Region'].nunique() if 'Region' in self.today_data.columns else 'N/A'}
                """
                ax6.text(0.1, 0.9, stats_text, transform=ax6.transAxes, fontsize=10, 
                        verticalalignment='top', fontfamily='monospace')
            
            plt.suptitle(f'Today\'s Policy Transaction Analysis Dashboard - {today}', fontsize=16, fontweight='bold', y=0.98)
            
            if save_plot:
                filename = f'policy_transactions_{today}.png'
                plt.savefig(filename, dpi=300, bbox_inches='tight')
                print(f"Dashboard saved as '{filename}'")
            
            plt.show()
            
        except ImportError:
            print("matplotlib or seaborn is not installed. Install with: pip install matplotlib seaborn")
        except Exception as e:
            print(f"Error creating visualization: {e}")
    
    def save_today_summary_to_csv(self, output_file=None):
        """
        Save today's transaction summary to a CSV file.
        
        Args:
            output_file (str): Output CSV file name (auto-generated if None)
        """
        if self.today_data is None or len(self.today_data) == 0:
            print("No transactions found for today.")
            return
        
        if output_file is None:
            today = date.today()
            output_file = f"policy_summary_{today}.csv"
        
        # Save the filtered today's data
        self.today_data.to_csv(output_file, index=False)
        print(f"Today's transactions saved to {output_file}")
        
        # Also create a summary CSV
        summary_file = output_file.replace('.csv', '_summary.csv')
        summary_data = []
        
        summary = self.get_today_summary()
        if summary:
            # Overall statistics
            if 'total_amount' in summary:
                summary_data.append({
                    'Metric': 'Total_Amount',
                    'Value': summary['total_amount'],
                    'Category': 'Overall'
                })
                summary_data.append({
                    'Metric': 'Average_Amount',
                    'Value': summary['avg_amount'],
                    'Category': 'Overall'
                })
                summary_data.append({
                    'Metric': 'Total_Transactions',
                    'Value': summary['total_transactions'],
                    'Category': 'Overall'
                })
            
            # Product summary
            if 'product_totals' in summary:
                for product in summary['product_totals'].index:
                    summary_data.append({
                        'Metric': f'{product}_Total_Amount',
                        'Value': summary['product_totals'][product],
                        'Category': 'Product'
                    })
                    summary_data.append({
                        'Metric': f'{product}_Transaction_Count',
                        'Value': summary['product_breakdown'][product],
                        'Category': 'Product'
                    })
            
            # Region summary
            if 'region_totals' in summary:
                for region in summary['region_totals'].index:
                    summary_data.append({
                        'Metric': f'{region}_Total_Amount',
                        'Value': summary['region_totals'][region],
                        'Category': 'Region'
                    })
                    summary_data.append({
                        'Metric': f'{region}_Transaction_Count',
                        'Value': summary['region_breakdown'][region],
                        'Category': 'Region'
                    })
        
        # Create DataFrame and save
        summary_df = pd.DataFrame(summary_data)
        summary_df.to_csv(summary_file, index=False)
        print(f"Summary saved to {summary_file}")

def create_sample_policy_transactions():
    """
    Create a sample policy transaction CSV file for today.
    """
    import random
    from datetime import datetime, timedelta
    
    # Sample data
    products = ['Auto Insurance', 'Home Insurance', 'Life Insurance', 'Health Insurance', 'Business Insurance']
    regions = ['North', 'South', 'East', 'West', 'Central']
    
    data = []
    today = date.today()
    
    # Generate transactions for today
    for i in range(25):  # 25 transactions for today
        product = random.choice(products)
        region = random.choice(regions)
        
        # Amount based on product type
        if 'Auto' in product:
            amount = random.uniform(500, 2500)
        elif 'Home' in product:
            amount = random.uniform(800, 4000)
        elif 'Life' in product:
            amount = random.uniform(200, 1500)
        elif 'Health' in product:
            amount = random.uniform(300, 2000)
        else:  # Business
            amount = random.uniform(1000, 5000)
        
        # Random time today
        hour = random.randint(9, 17)  # Business hours
        minute = random.randint(0, 59)
        transaction_time = datetime.combine(today, datetime.min.time().replace(hour=hour, minute=minute))
        
        data.append({
            'Region': region,
            'Product': product,
            'Amount': round(amount, 2),
            'Date': transaction_time.strftime('%Y-%m-%d %H:%M:%S')
        })
    
    df = pd.DataFrame(data)
    filename = f'policy_transactions_{today}.csv'
    df.to_csv(filename, index=False)
    print(f"Sample policy transactions for today created: '{filename}'")
    return filename

def main():
    """
    Main function to demonstrate the PolicyTransactionAnalyzer usage.
    """
    # Check if we have today's data, if not create sample data
    today = date.today()
    sample_file = f'policy_transactions_{today}.csv'
    
    if not os.path.exists(sample_file):
        print("Creating sample policy transaction data for today...")
        csv_file = create_sample_policy_transactions()
    else:
        csv_file = sample_file
    
    # Initialize the analyzer
    analyzer = PolicyTransactionAnalyzer(csv_file)
    
    # Print today's summary report
    analyzer.print_today_report()
    
    # Save today's summary to CSV
    analyzer.save_today_summary_to_csv()
    
    # Create today's charts
    analyzer.create_today_charts()
    
    print(f"\nAnalysis complete! Check the generated files for today's ({today}) policy transactions.")

if __name__ == "__main__":
    main() 