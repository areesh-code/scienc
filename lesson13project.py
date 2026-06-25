import pandas as pd

# Load the dataset
file_path = "Bestsellers with categories.csv"  # Replace with your file path
try:
    data = pd.read_csv(file_path)
except FileNotFoundError:
    print(f"Error: File '{file_path}' not found. Please check the file path.")
    exit()

# 1. Check the quantitative and categorical features
quantitative_features = data.select_dtypes(include=['int64', 'float64']).columns.tolist()
categorical_features = data.select_dtypes(include=['object', 'category']).columns.tolist()

print("Quantitative Features:", quantitative_features)
print("Categorical Features:", categorical_features)

# 2. Check for null values
null_values = data.isnull().sum()
print("\nNull Values:\n", null_values)

# 3. Handle missing values (if any)
# Fill missing numerical values with the mean
for column in quantitative_features:
    if data[column].isnull().sum() > 0:
        data[column].fillna(data[column].mean(), inplace=True)

# Fill missing categorical values with the mode
for column in categorical_features:
    if data[column].isnull().sum() > 0:
        data[column].fillna(data[column].mode()[0], inplace=True)

# 4. Find mean, median, mode for User Rating
if "User Rating" in data.columns:
    user_rating_stats = {
        "Mean": data["User Rating"].mean(),
        "Median": data["User Rating"].median(),
        "Mode": data["User Rating"].mode()[0] if not data["User Rating"].mode().empty else "No mode"
    }
    print("\nUser Rating Stats:", user_rating_stats)
else:
    print("\nError: 'User Rating' column not found in the dataset.")

# 5. Find mean, median, mode for Price
if "Price" in data.columns:
    price_stats = {
        "Mean": data["Price"].mean(),
        "Median": data["Price"].median(),
        "Mode": data["Price"].mode()[0] if not data["Price"].mode().empty else "No mode"
    }
    print("\nPrice Stats:", price_stats)
else:
    print("\nError: 'Price' column not found in the dataset.")

# 6. Find mean, median, mode for Reviews
if "Reviews" in data.columns:
    reviews_stats = {
        "Mean": data["Reviews"].mean(),
        "Median": data["Reviews"].median(),
        "Mode": data["Reviews"].mode()[0] if not data["Reviews"].mode().empty else "No mode"
    }
    print("\nReviews Stats:", reviews_stats)
else:
    print("\nError: 'Reviews' column not found in the dataset.")