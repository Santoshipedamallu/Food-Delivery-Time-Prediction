# Food Delivery Time Prediction

A Flask web application that predicts food delivery time using a trained linear regression model.

## Features

- User login
- Food delivery time prediction
- Prediction inputs for distance, weather, traffic, time of day, and vehicle type
- Flask templates and CSS-based interface

## Technologies Used

- Python
- Flask
- Pandas
- Scikit-learn
- HTML
- CSS

## Project Structure

```text
food delivery/
|-- app.py
|-- food.csv
|-- README.md
|-- model/
|   |-- ml.py
|   |-- model.pkl
|   `-- columns.pkl
|-- static/
|   `-- style.css
`-- templates/
    |-- about.html
    |-- contact.html
    |-- home.html
    |-- login.html
    `-- predict.html
```

## Installation

1. Open a terminal in the project directory.

2. Install the required Python packages:

```powershell
python -m pip install flask pandas scikit-learn
```

## Run the Project

```powershell
cd "C:\Users\admin\OneDrive\Documents\food delivery"
python app.py
```

Open this address in a browser:

```text
http://127.0.0.1:5000
```

Press `Ctrl+C` in the terminal to stop the application.

## Login Details

```text
Email: admin@gmail.com
Password: admin123
```

## How Prediction Works

The app loads the trained model from `model/model.pkl` and the training feature names from `model/columns.pkl`. It converts the submitted form values into numeric features and sends them to the linear regression model.

Example inputs:

- Distance: 10 km
- Weather: Clear
- Traffic: Low
- Time of Day: Morning
- Vehicle: Bike
