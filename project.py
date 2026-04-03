import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as cb
from scipy import stats as st

def load_data(file_path):
    """Loads the dataset and handles potential missing file errors."""
    if not os.path.exists(file_path):
        print(f"Error: Could not find the file at {file_path}")
        print("Please ensure 'Active_Cigarette_Tobacco_Retailers.csv' is in the same folder as this script.")
        return None
    try:
        df = pd.read_csv(file_path)
        print("Data loaded successfully.\n############")
        return df
    except Exception as e:
        print(f"An error occurred while reading the data: {e}")
        return None

def explore_data(df, show_plots=True):
    """Explores basic dataset properties (head, info, description, correlation, covariance)."""
    print("############ Data Overview ############")
    print(df.head())
    print("############\n")
    
    print("############ Data Description ############")
    print(df.describe())
    print("############\n")
    
    print("############ Data Info ############")
    print(df.info())
    print("############\n")
    
    print("############ Unique Values ############")
    print(df.nunique())
    print("############\n")
    
    print("############ Columns ############")
    print(df.columns)
    print("############\n")

    # Handling missing data
    print("############ Missing Data Count ############")
    print(df.isnull().sum())
    print("############\n")

    # The previous code performed dropna() without inplace=True or reassignment, serving just as display
    # print(df.dropna()) 
    
    # Correlation
    print("############ Correlation ############")
    corre = df.corr(numeric_only=True)
    print(corre)
    print("############\n")
    
    plt.figure()
    cb.heatmap(corre, cmap="coolwarm", annot=True, linewidths=0.5, fmt=".2f")
    plt.xticks(rotation=45)
    plt.title("Correlation Heatmap")
    
    if show_plots:
        plt.show()

    # Covariance
    print("############ Covariance ############")
    cov = df.cov(numeric_only=True)
    print(cov)
    print("############\n")

def analyze_outliers(df, show_plots=True):
    """Identifies outliers using IQR and Z-score methods."""
    print("############ Outliers Analysis ############")
    num = df.select_dtypes(include=['number']).columns
    if len(num) == 0:
        print("No numerical columns for outliers check.\n############")
        return

    q1 = df[num].quantile(0.25)
    q3 = df[num].quantile(0.75)
    iqr = q3 - q1
    
    lb = q1 - 1.5 * iqr
    ub = q3 + 1.5 * iqr
    
    out = (df[(df[num] < lb) | (df[num] > ub)]).sum()
    print("Sum of outliers in each column (IQR):")
    print(out)
    print("############\n")

    plt.figure()
    cb.boxplot(data=df[num])
    plt.xticks(rotation=45)
    plt.title("Boxplot of Numerical Columns")
    
    if show_plots:
        plt.show()

    score = st.zscore(df[num], nan_policy='omit')
    out1 = (abs(score) > 3).sum(axis=0)
    print("Sum of outliers in each column (Z-score):")
    print(out1)
    print("############\n")

def visualize_data(df, show_plots=True):
    """Produces the required visualizations based on the project's objectives."""
    print("############ Visualizing Data ############")

    # Objective 1: Number of Retailers by Permit Type (Bar Plot)
    plt.figure()
    cb.countplot(y="Permit Type", hue="Permit Type", data=df, palette="viridis", legend=False)
    plt.title("Number of Retailers by Permit Type")
    plt.xlabel("Count")
    plt.ylabel("Permit Type")
    if show_plots: plt.show()

    # Objective 2: Top 10 Cities with Most Tobacco Retailers (Bar Plot)
    plt.figure()
    top_cities = df['City'].value_counts().nlargest(10)
    cb.barplot(x=top_cities.values, y=top_cities.index, hue=top_cities.index, palette="mako", legend=False)
    plt.title("Top 10 Cities by Number of Tobacco Retailers")
    plt.xlabel("Number of Retailers")
    plt.ylabel("City")
    if show_plots: plt.show()

    # Objective 3: Permit Trends Over Time (Line Plot)
    plt.figure()
    df['Permit Begin Date'] = pd.to_datetime(df['Permit Begin Date'], errors='coerce')
    df['Permit Year'] = df['Permit Begin Date'].dt.year
    permits_by_year = df['Permit Year'].value_counts().sort_index()
    cb.lineplot(x=permits_by_year.index, y=permits_by_year.values, marker="o", color="teal")
    plt.title("Number of Permits Issued per Year")
    plt.xlabel("Year")
    plt.ylabel("Number of Permits")
    if show_plots: plt.show()

    # Objective 4: Retailers by County (Top 10) (Bar Plot)
    plt.figure()
    top_counties = df['County'].value_counts().nlargest(10)
    cb.barplot(x=top_counties.values, y=top_counties.index, hue=top_counties.index, palette="pastel", legend=False)
    plt.title("Top 10 Counties by Number of Retailers")
    plt.xlabel("Number of Retailers")
    plt.ylabel("County")
    if show_plots: plt.show()

    # Objective 5: Top 10 ZIP Codes by Share of Retailers (Pie Chart)
    plt.figure(figsize=(8, 8))
    top_zips = df['Zip'].value_counts().nlargest(10)
    plt.pie(top_zips.values, labels=top_zips.index.astype(str), autopct='%1.1f%%', startangle=140, colors=cb.color_palette("Set3"))
    plt.title("Top 10 ZIP Codes by Retailer Share\n\n")
    plt.axis('equal') 
    if show_plots: plt.show()


def main():
    # Loophole Fix: Dynamically determine the current directory to avoid hardcoded absolute paths.
    current_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(current_dir, "Active_Cigarette_Tobacco_Retailers.csv")
    
    df = load_data(file_path)
    if df is not None:
        # Loophole Fix: By introducing show_plots=False, you can run the code seamlessly for testing 
        # without blocking the terminal with UI Popups. Change to True when you want to see the charts!
        show_graphs = True 
        
        explore_data(df, show_plots=show_graphs)
        analyze_outliers(df, show_plots=show_graphs)
        visualize_data(df, show_plots=show_graphs)
        
        print("\nProcess Completed Successfully!")

if __name__ == "__main__":
    main()
