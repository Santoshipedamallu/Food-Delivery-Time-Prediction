
# import pandas as pd
# from sklearn.model_selection import train_test_split
# from sklearn.linear_model import LinearRegression
# from sklearn.metrics import mean_squared_error
# import matplotlib.pyplot as plt
# from sklearn.preprocessing import LabelEncoder
# from sklearn.metrics import accuracy_score
# dataset = pd.read_csv("/content/Food_Delivery_Times.csv")
# print(dataset)
# dataset = pd.read_csv("/content/Food_Delivery_Times.csv")
# print(dataset)
# dataset.dropna()
# dataset.info()
# encoder = LabelEncoder()
# dataset["Traffic_Level"] = encoder.fit_transform(dataset["Traffic_Level"])
# encoder.classes_
# dataset.info()
# encoder = LabelEncoder()
# dataset["Weather"] = encoder.fit_transform(dataset["Weather"])
# encoder = LabelEncoder()
# dataset["Time_of_Day"] = encoder.fit_transform(dataset["Time_of_Day"])
# encoder = LabelEncoder()
# dataset["Vehicle_Type"] = encoder.fit_transform(dataset["Vehicle_Type"])
# dataset.info()
# encoder.classes_
# print(dataset.isnull().sum())
# X = dataset[selected_feature]
# y = dataset["Vehicle_Type"]
# X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)
# model=LinearRegression()
# model.fit(X_train, y_train)
# y_pred=model.predict(X_test)
# mse=mean_squared_error(y_test,y_pred)
# print("Mean Squared Error:",mse)
# plt.scatter(y_test,y_pred)
# plt.xlabel("Weather")
# plt.ylabel("Vehicle_Type")
# plt.title("Food delivery time estimation")
# plt.show()
# import numpy as np

# def predict_delivery_time(Vehicle_Type, model):
#     predicted_time = model(Vehicle_Type)  # Using model as a function
#     return round(predicted_time, 2)

# linearRegression = lambda x: np.random.randint(20, 60)  # Simulating prediction
# Vehicle_Type = [1, 0, 30, 5]

# delivery_time = predict_delivery_time(Vehicle_Type, linearRegression)

# print(f"Estimated Delivery Time: {delivery_time} minutes")

import pandas as pd
import pickle
from sklearn.linear_model import LinearRegression
from sklearn.impute import SimpleImputer

# Load dataset
data = pd.read_csv("../food.csv")

# Drop ID column
data.drop("Order_ID", axis=1, inplace=True)

# One-hot encoding (BEST for Flask)
data = pd.get_dummies(
    data,
    columns=["Weather", "Traffic_Level", "Time_of_Day", "Vehicle_Type"],
    drop_first=True
)

# Handle missing values
imputer = SimpleImputer(strategy="mean")
data.iloc[:, :] = imputer.fit_transform(data)

# Features & target
X = data.drop("Delivery_Time_min", axis=1)
y = data["Delivery_Time_min"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Save model & columns
with open("model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("columns.pkl", "wb") as f:
    pickle.dump(X.columns.tolist(), f)

print("✅ ML model trained & saved successfully")
