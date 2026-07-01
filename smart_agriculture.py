import sqlite3
import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

# Database Connection
conn = sqlite3.connect("agriculture.db")
cursor = conn.cursor()

# Create Table
cursor.execute("""
CREATE TABLE IF NOT EXISTS crop_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    temperature REAL,
    rainfall REAL,
    soil_moisture REAL,
    fertilizer REAL,
    yield_value REAL
)
""")conn.commit()


# Add Crop Data
def add_data():
    temperature = float(input("Enter Temperature: "))
    rainfall = float(input("Enter Rainfall: "))
    soil_moisture = float(input("Enter Soil Moisture: "))
    fertilizer = float(input("Enter Fertilizer Amount: "))
    yield_value = float(input("Enter Actual Yield: "))

    cursor.execute("""
    INSERT INTO crop_data
    (temperature, rainfall, soil_moisture, fertilizer, yield_value)
    VALUES (?, ?, ?, ?, ?)
    """, (temperature, rainfall, soil_moisture,
          fertilizer, yield_value))

    conn.commit()
    print("Data Added Successfully!")


# View Records
def view_data():
    cursor.execute("SELECT * FROM crop_data")
    rows = cursor.fetchall()

    if len(rows) == 0:
        print("No records found.")
    else:
        for row in rows:
            print(row)


# Train ML Model
def train_model():
    df = pd.read_sql_query(
        "SELECT * FROM crop_data", conn)

    if len(df) < 5:
        print("Add at least 5 records first.")
        return None

    X = df[['temperature',
            'rainfall',
            'soil_moisture',
            'fertilizer']]

    y = df['yield_value']

    model = LinearRegression()
    model.fit(X, y)

    print("Model Trained Successfully!")
    return model


# Predict Yield
def predict_yield(model):
    if model is None:
        print("Train the model first.")
        return

    temperature = float(input("Temperature: "))
    rainfall = float(input("Rainfall: "))
    soil_moisture = float(input("Soil Moisture: "))
    fertilizer = float(input("Fertilizer: "))

    data = np.array([[temperature,
                      rainfall,
                      soil_moisture,
                      fertilizer]])

    prediction = model.predict(data)

    print("\nPredicted Yield:",
          round(prediction[0], 2),
          "kg/acre")


# Crop Recommendation
def recommend_crop():
    rainfall = float(input("Enter Rainfall: "))

    if rainfall > 120:
        print("Recommended Crop: Rice")
    elif rainfall > 80:
        print("Recommended Crop: Cotton")
    else:
        print("Recommended Crop: Groundnut")


# Main Menu
model = None

while True:
    print("\n===== SMART AGRICULTURE SYSTEM =====")
    print("1. Add Crop Data")
    print("2. View Records")
    print("3. Train Model")
    print("4. Predict Yield")
    print("5. Crop Recommendation")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_data()

    elif choice == "2":
        view_data()

    elif choice == "3":
        model = train_model()

    elif choice == "4":
        predict_yield(model)

    elif choice == "5":
        recommend_crop()

    elif choice == "6":
        conn.close()
        print("Thank You!")
        break

    else:
        print("Invalid Choice")