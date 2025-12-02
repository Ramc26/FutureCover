import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from datetime import datetime
from dateutil.relativedelta import relativedelta
import warnings
warnings.filterwarnings('ignore')

class TermInsuranceCalculator:
    def __init__(self):
        self.expense_categories = [
            "Rent",
            "Groceries/Food",
            "Travelling/Transportation",
            "Utility Bills (Electricity, Water, Gas)",
            "Credit Card Charges",
            "E-commerce Purchases (Amazon, Flipkart, etc.)",
            "Food Delivery (Zomato, Swiggy, etc.)",
            "Entertainment/Leisure",
            "Healthcare/Medical",
            "Education (if applicable)",
            "Miscellaneous/Other"
        ]
        self.inflation_rate = None
        self.user_data = {}
        
    def get_user_inputs(self):
        """Collect all user inputs"""
        print("=" * 60)
        print("TERM INSURANCE COVER CALCULATOR")
        print("=" * 60)
        
        # Basic information
        self.user_data['name'] = input("Enter your name: ").strip()
        
        # Date of Birth
        while True:
            dob_str = input("Enter your Date of Birth (DD/MM/YYYY): ").strip()
            try:
                dob = datetime.strptime(dob_str, "%d/%m/%Y")
                self.user_data['dob'] = dob
                break
            except:
                print("Invalid date format. Please use DD/MM/YYYY format.")
        
        # Current age calculation
        today = datetime.now()
        age = today.year - dob.year - ((today.month, today.day) < (dob.month, dob.day))
        self.user_data['age'] = age
        
        # Monthly salary
        while True:
            try:
                salary = float(input("Enter your monthly take-home salary (₹): ").replace(',', ''))
                if salary > 0:
                    self.user_data['monthly_salary'] = salary
                    break
                else:
                    print("Salary must be positive.")
            except:
                print("Please enter a valid number.")
        
        print("\n" + "=" * 60)
        print("EXPENSE DETAILS")
        print("=" * 60)
        print("IMPORTANT: Do NOT include EMI payments, loans, or any fixed payments")
        print("that will not be affected by inflation in the future.")
        print("These should only be inflation-affected expenses.\n")
        
        # Expense collection method
        print("How would you like to enter expenses?")
        print("1. Enter total monthly expenses (sum of all categories)")
        print("2. Enter expenses by category")
        choice = input("Enter choice (1 or 2): ").strip()
        
        if choice == '1':
            # Total expenses input
            while True:
                try:
                    total_expenses = float(input("Enter total monthly expenses (excluding EMI/loans) (₹): ").replace(',', ''))
                    if total_expenses >= 0:
                        self.user_data['monthly_expenses'] = total_expenses
                        self.user_data['expense_breakdown'] = None
                        break
                    else:
                        print("Expenses cannot be negative.")
                except:
                    print("Please enter a valid number.")
        else:
            # Category-wise expenses
            print("\nEnter monthly expenses for each category (₹):")
            total_expenses = 0
            expense_details = {}
            
            for category in self.expense_categories:
                while True:
                    try:
                        expense = float(input(f"{category}: ").replace(',', ''))
                        if expense >= 0:
                            expense_details[category] = expense
                            total_expenses += expense
                            break
                        else:
                            print("Expense cannot be negative.")
                    except:
                        print("Please enter a valid number.")
            
            self.user_data['monthly_expenses'] = total_expenses
            self.user_data['expense_breakdown'] = expense_details
        
        # Inflation rate
        print("\n" + "=" * 60)
        print("INFLATION ASSUMPTION")
        print("=" * 60)
        print("Note: Typical inflation rate is 5-7% for long-term planning")
        while True:
            try:
                inflation = float(input("Enter estimated annual inflation rate (%): "))
                if 0 <= inflation <= 20:  # Reasonable range check
                    self.inflation_rate = inflation / 100
                    break
                else:
                    print("Please enter a value between 0 and 20.")
            except:
                print("Please enter a valid number.")
        
        # Tenure preference
        print("\n" + "=" * 60)
        print("TERM TENURE SELECTION")
        print("=" * 60)
        print("Enter preferred tenure in years (20, 25, 30, 35, 40)")
        print("or press Enter for default analysis (20 to 40 years in 5-year intervals)")
        
        tenure_input = input("Preferred tenure (press Enter for default): ").strip()
        
        if tenure_input:
            try:
                tenure = int(tenure_input)
                if tenure in [20, 25, 30, 35, 40]:
                    self.user_data['tenure'] = tenure
                    self.tenures = [tenure]
                else:
                    print("Invalid tenure. Using default analysis.")
                    self.tenures = list(range(20, 41, 5))
            except:
                print("Invalid input. Using default analysis.")
                self.tenures = list(range(20, 41, 5))
        else:
            self.tenures = list(range(20, 41, 5))
    
    def calculate_insurance_cover(self):
        """Calculate required insurance cover for different tenures"""
        results = []
        
        annual_expenses = self.user_data['monthly_expenses'] * 12
        
        for tenure in self.tenures:
            # Calculate future value of expenses considering inflation
            future_annual_expenses = annual_expenses * ((1 + self.inflation_rate) ** tenure)
            
            # Calculate present value of future expenses (lump sum needed today)
            # Assuming a conservative investment return of 6% post-inflation
            conservative_return = 0.06
            pv_factor = ((1 + self.inflation_rate) / (1 + conservative_return)) ** tenure
            required_lump_sum = future_annual_expenses / conservative_return * (1 - pv_factor)
            
            # Alternative calculation: Simple multiplication factor method
            # Common practice: 10-15 times annual expenses for term insurance
            simple_multiplier = 12  # Conservative multiplier
            simple_calculation = annual_expenses * simple_multiplier * ((1 + self.inflation_rate) ** (tenure/2))
            
            # Use the higher of the two methods for safety
            recommended_cover = max(required_lump_sum, simple_calculation)
            
            # Additional safety margin (10%)
            recommended_cover_with_margin = recommended_cover * 1.1
            
            results.append({
                'Tenure (Years)': tenure,
                'Current Age': self.user_data['age'],
                'Age at End': self.user_data['age'] + tenure,
                'Current Annual Expenses (₹)': f"{annual_expenses:,.0f}",
                'Future Annual Expenses (₹)': f"{future_annual_expenses:,.0f}",
                'Recommended Cover (₹)': f"{recommended_cover:,.0f}",
                'Cover with Safety Margin (₹)': f"{recommended_cover_with_margin:,.0f}",
                'Cover in Crores': f"{recommended_cover_with_margin/10000000:.2f} Cr"
            })
        
        self.results_df = pd.DataFrame(results)
        return self.results_df
    
    def display_user_summary(self):
        """Display user information summary"""
        print("\n" + "=" * 80)
        print("USER INFORMATION SUMMARY")
        print("=" * 80)
        
        dob_str = self.user_data['dob'].strftime("%d/%m/%Y")
        
        print(f"Name: {self.user_data['name']}")
        print(f"Date of Birth: {dob_str}")
        print(f"Current Age: {self.user_data['age']} years")
        print(f"Monthly Take-home Salary: ₹{self.user_data['monthly_salary']:,.0f}")
        print(f"Annual Salary: ₹{self.user_data['monthly_salary'] * 12:,.0f}")
        print(f"Monthly Expenses (excluding EMI/Loans): ₹{self.user_data['monthly_expenses']:,.0f}")
        print(f"Annual Expenses: ₹{self.user_data['monthly_expenses'] * 12:,.0f}")
        print(f"Assumed Inflation Rate: {self.inflation_rate * 100:.1f}%")
        
        if self.user_data.get('expense_breakdown'):
            print("\nExpense Breakdown:")
            for category, amount in self.user_data['expense_breakdown'].items():
                if amount > 0:
                    print(f"  {category}: ₹{amount:,.0f}")
        
        # Calculate expense to salary ratio
        expense_ratio = (self.user_data['monthly_expenses'] / self.user_data['monthly_salary']) * 100
        print(f"\nExpense to Salary Ratio: {expense_ratio:.1f}%")
        
        if expense_ratio > 80:
            print("⚠️  Warning: Your expenses are high relative to income. Consider expense optimization.")
        elif expense_ratio < 50:
            print("✓ Good: You have healthy savings potential.")
    
    def display_results_table(self):
        """Display calculation results in a formatted table"""
        print("\n" + "=" * 100)
        print("TERM INSURANCE COVER CALCULATION RESULTS")
        print("=" * 100)
        
        # Display the dataframe
        pd.set_option('display.max_columns', None)
        pd.set_option('display.width', None)
        pd.set_option('display.max_colwidth', None)
        
        print(self.results_df.to_string(index=False))
        
        print("\n" + "-" * 100)
        print("RECOMMENDATIONS:")
        print("-" * 100)
        
        # Find the most appropriate tenure based on age
        current_age = self.user_data['age']
        
        if current_age < 30:
            print(f"✓ As a {current_age}-year-old, consider a 30-40 year term for maximum coverage.")
            print("✓ This covers you through your prime earning years and until retirement.")
        elif current_age < 40:
            print(f"✓ As a {current_age}-year-old, 20-30 year term is appropriate.")
            print("✓ This covers you until your planned retirement age.")
        else:
            print(f"✓ As a {current_age}-year-old, 20-25 year term may be sufficient.")
            print("✓ Consider coverage until your planned retirement age.")
        
        print("\nNote: These calculations assume:")
        print("  • Expenses will increase with inflation")
        print("  • Insurance corpus will be invested conservatively (6% returns)")
        print("  • Coverage should maintain family's current lifestyle")
        print("  • Excludes existing savings, investments, and other assets")
    
    def plot_results(self):
        """Create visualization of insurance cover by tenure"""
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # Extract data for plotting
        tenures = self.results_df['Tenure (Years)'].tolist()
        covers = []
        for cover_str in self.results_df['Cover with Safety Margin (₹)'].tolist():
            # Remove commas and convert to float
            cover_value = float(cover_str.replace(',', '').replace('₹', ''))
            covers.append(cover_value / 10000000)  # Convert to crores
        
        # Bar chart
        bars = ax1.bar([str(t) for t in tenures], covers, color='steelblue', alpha=0.7)
        ax1.set_xlabel('Term Tenure (Years)', fontsize=12)
        ax1.set_ylabel('Insurance Cover (₹ Crores)', fontsize=12)
        ax1.set_title('Term Insurance Cover Required', fontsize=14, fontweight='bold')
        ax1.grid(True, alpha=0.3)
        
        # Add value labels on bars
        for bar, cover in zip(bars, covers):
            height = bar.get_height()
            ax1.text(bar.get_x() + bar.get_width()/2., height,
                    f'₹{cover:.2f} Cr', ha='center', va='bottom', fontweight='bold')
        
        # Line chart showing progression
        ax2.plot(tenures, covers, marker='o', linewidth=3, markersize=8, color='darkred')
        ax2.set_xlabel('Term Tenure (Years)', fontsize=12)
        ax2.set_ylabel('Insurance Cover (₹ Crores)', fontsize=12)
        ax2.set_title('Cover Increase with Term Length', fontsize=14, fontweight='bold')
        ax2.grid(True, alpha=0.3)
        ax2.fill_between(tenures, covers, alpha=0.2, color='darkred')
        
        # Add data labels
        for x, y in zip(tenures, covers):
            ax2.text(x, y, f'₹{y:.2f} Cr', ha='center', va='bottom', fontweight='bold')
        
        plt.suptitle(f'Term Insurance Analysis for {self.user_data["name"]}', 
                    fontsize=16, fontweight='bold', y=1.02)
        plt.tight_layout()
        plt.show()
        
        # Print additional insights
        print("\n" + "=" * 80)
        print("INSIGHTS FROM ANALYSIS:")
        print("=" * 80)
        
        # Calculate percentage increase from 20 to 40 years
        if len(covers) >= 2:
            increase_pct = ((covers[-1] - covers[0]) / covers[0]) * 100
            print(f"• Cover increases by {increase_pct:.1f}% from 20 to 40 year term")
        
        # Calculate cover as multiple of salary
        annual_salary = self.user_data['monthly_salary'] * 12
        avg_cover = np.mean([float(c.replace(',', '').replace('₹', '')) 
                           for c in self.results_df['Cover with Safety Margin (₹)']])
        salary_multiple = avg_cover / annual_salary
        
        print(f"• Average recommended cover: {salary_multiple:.1f}x annual salary")
        
        # General recommendations
        print(f"• For {self.user_data['age']} year old, optimal term: {min(65 - self.user_data['age'], 40)} years")
        print("• Consider ladder strategy: Multiple policies with different terms")
        print("• Review cover every 5 years or after major life events")
    
    def save_report(self):
        """Save the analysis report to a text file"""
        filename = f"term_insurance_report_{self.user_data['name'].replace(' ', '_')}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
        
        with open(filename, 'w') as f:
            f.write("=" * 80 + "\n")
            f.write("TERM INSURANCE COVER ANALYSIS REPORT\n")
            f.write("=" * 80 + "\n\n")
            
            f.write("PERSONAL INFORMATION\n")
            f.write("-" * 40 + "\n")
            f.write(f"Name: {self.user_data['name']}\n")
            f.write(f"Date of Birth: {self.user_data['dob'].strftime('%d/%m/%Y')}\n")
            f.write(f"Current Age: {self.user_data['age']} years\n")
            f.write(f"Monthly Salary: ₹{self.user_data['monthly_salary']:,.0f}\n")
            f.write(f"Monthly Expenses: ₹{self.user_data['monthly_expenses']:,.0f}\n")
            f.write(f"Annual Expenses: ₹{self.user_data['monthly_expenses'] * 12:,.0f}\n")
            f.write(f"Inflation Assumption: {self.inflation_rate * 100:.1f}%\n\n")
            
            if self.user_data.get('expense_breakdown'):
                f.write("EXPENSE BREAKDOWN\n")
                f.write("-" * 40 + "\n")
                for category, amount in self.user_data['expense_breakdown'].items():
                    if amount > 0:
                        f.write(f"{category}: ₹{amount:,.0f}\n")
                f.write("\n")
            
            f.write("CALCULATION RESULTS\n")
            f.write("-" * 40 + "\n")
            f.write(self.results_df.to_string(index=False) + "\n\n")
            
            f.write("RECOMMENDATIONS\n")
            f.write("-" * 40 + "\n")
            f.write("1. Choose a term that covers until retirement age (typically 60-65)\n")
            f.write("2. Consider adding critical illness rider for additional protection\n")
            f.write("3. Review and update coverage every 3-5 years\n")
            f.write("4. Consider spouse coverage if they contribute to household income\n")
            f.write("5. Remember: This is basic coverage. Consider additional policies for specific needs\n")
        
        print(f"\n✓ Report saved as: {filename}")
        return filename

def main():
    """Main function to run the term insurance calculator"""
    calculator = TermInsuranceCalculator()
    
    # Get user inputs
    calculator.get_user_inputs()
    
    # Display user summary
    calculator.display_user_summary()
    
    # Calculate insurance covers
    print("\n" + "=" * 60)
    print("CALCULATING TERM INSURANCE COVERS...")
    print("=" * 60)
    results_df = calculator.calculate_insurance_cover()
    
    # Display results
    calculator.display_results_table()
    
    # Show visualization
    print("\n" + "=" * 60)
    print("GENERATING VISUALIZATION...")
    print("=" * 60)
    calculator.plot_results()
    
    # Save report
    save_choice = input("\nWould you like to save this report to a file? (yes/no): ").strip().lower()
    if save_choice in ['yes', 'y']:
        calculator.save_report()
    
    print("\n" + "=" * 80)
    print("THANK YOU FOR USING TERM INSURANCE CALCULATOR")
    print("=" * 80)
    print("\nDisclaimer: This tool provides estimates for educational purposes only.")
    print("Please consult with a certified financial advisor for personalized advice.")
    print("Insurance needs depend on individual circumstances, assets, and liabilities.")

if __name__ == "__main__":
    # Required installations if not already installed:
    # pip install pandas numpy matplotlib python-dateutil
    
    print("Initializing Term Insurance Calculator...")
    print("Note: This tool requires pandas, numpy, and matplotlib libraries.")
    print("If not installed, run: pip install pandas numpy matplotlib python-dateutil")
    print("\n")
    
    main()