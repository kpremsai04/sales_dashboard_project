"""
Sales Data Analysis Dashboard
--------------------------------
This project is designed in a simple and beginner-friendly way.
It helps you:
- Load sales data
- Clean and process it
- Analyze trends
- Visualize insights
- Export results

Author: You 😊
"""

import pandas as pd
import matplotlib.pyplot as plt


# ==============================
# STEP 1: LOAD DATA
# ==============================
def load_data(file_path):
    """Loads CSV or Excel file"""
    try:
        if file_path.endswith(".csv"):
            data = pd.read_csv(file_path)
        else:
            data = pd.read_excel(file_path)

        print("✅ Data loaded successfully!")
        return data

    except Exception as error:
        print("❌ Error:", error)
        return None


# ==============================
# STEP 2: UNDERSTAND DATA
# ==============================
def explore_data(data):
    """Displays basic dataset information"""
    print("\n📌 Dataset Overview")
    print(data.info())

    print("\n📌 First 5 rows")
    print(data.head())

    print("\n📌 Missing values")
    print(data.isnull().sum())


# ==============================
# STEP 3: CLEAN DATA
# ==============================
def clean_data(data):
    """Cleans the dataset"""
    print("\n🧹 Cleaning data...")

    data = data.drop_duplicates()

    # Fill missing values
    data.fillna(method="ffill", inplace=True)

    # Convert types
    data["Date"] = pd.to_datetime(data["Date"])
    data["Sales"] = pd.to_numeric(data["Sales"], errors="coerce")

    print("✅ Cleaning completed!")
    return data


# ==============================
# STEP 4: BASIC ANALYSIS
# ==============================
def basic_analysis(data):
    print("\n📊 BASIC ANALYSIS")

    total = data["Sales"].sum()
    average = data["Sales"].mean()

    print(f"Total Sales: {total}")
    print(f"Average Sales: {average}")

    top_products = data.groupby("Product")["Sales"].sum().sort_values(ascending=False).head(5)
    print("\n🏆 Top Products:")
    print(top_products)

    return top_products


# ==============================
# STEP 5: ADVANCED ANALYSIS
# ==============================
def advanced_analysis(data):
    print("\n📈 ADVANCED ANALYSIS")

    data["Month"] = data["Date"].dt.to_period("M")

    monthly_sales = data.groupby("Month")["Sales"].sum()
    growth = monthly_sales.pct_change()

    print("\nMonthly Sales:")
    print(monthly_sales)

    print("\nGrowth Rate:")
    print(growth)

    return monthly_sales


# ==============================
# STEP 6: VISUALIZATION
# ==============================
def visualize(data, monthly_sales):
    print("\n📊 Creating charts...")

    # Line chart
    plt.figure()
    monthly_sales.plot()
    plt.title("Monthly Sales Trend")
    plt.savefig("monthly_sales.png")
    plt.close()

    # Bar chart
    plt.figure()
    data.groupby("Product")["Sales"].sum().head(10).plot(kind="bar")
    plt.title("Top Products")
    plt.savefig("top_products.png")
    plt.close()

    # Pie chart
    plt.figure()
    data.groupby("Category")["Sales"].sum().plot(kind="pie", autopct="%1.1f%%")
    plt.title("Category Distribution")
    plt.ylabel("")
    plt.savefig("category.png")
    plt.close()

    print("✅ Charts saved!")


# ==============================
# STEP 7: EXPORT
# ==============================
def export_results(data, monthly_sales):
    print("\n📁 Exporting results...")

    data.to_csv("cleaned_data.csv", index=False)
    monthly_sales.to_csv("monthly_sales.csv")

    print("✅ Export completed!")


# ==============================
# MENU SYSTEM
# ==============================
def menu():
    print("\n===== SALES DASHBOARD =====")
    print("1. Load Data")
    print("2. Explore Data")
    print("3. Clean Data")
    print("4. Basic Analysis")
    print("5. Advanced Analysis")
    print("6. Visualization")
    print("7. Export Results")
    print("0. Exit")


def main():
    data = None
    monthly_sales = None

    while True:
        menu()
        choice = input("Enter your choice: ")

        if choice == "1":
            path = input("Enter file path: ")
            data = load_data(path)

        elif choice == "2":
            if data is not None:
                explore_data(data)
            else:
                print("⚠️ Please load data first!")

        elif choice == "3":
            if data is not None:
                data = clean_data(data)
            else:
                print("⚠️ Please load data first!")

        elif choice == "4":
            if data is not None:
                basic_analysis(data)
            else:
                print("⚠️ Please load data first!")

        elif choice == "5":
            if data is not None:
                monthly_sales = advanced_analysis(data)
            else:
                print("⚠️ Please load data first!")

        elif choice == "6":
            if data is not None and monthly_sales is not None:
                visualize(data, monthly_sales)
            else:
                print("⚠️ Run analysis first!")

        elif choice == "7":
            if data is not None and monthly_sales is not None:
                export_results(data, monthly_sales)
            else:
                print("⚠️ Run analysis first!")

        elif choice == "0":
            print("👋 Goodbye!")
            break

        else:
            print("❌ Invalid choice")


if __name__ == "__main__":
    main()
