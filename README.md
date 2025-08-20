🚖 Trip Fare Prediction App

This project is a machine learning web application built with Streamlit that predicts taxi trip fares based on trip details such as pickup and dropoff coordinates, time of day, distance, and other features.

📌 Features

Predicts taxi fare in real-time using a trained ML model.

User-friendly Streamlit interface.

Inputs include:

Pickup latitude & longitude

Dropoff latitude & longitude

Trip distance

Pickup time (hour, AM/PM, night indicator)

Extra charges

Displays estimated fare instantly.

🛠️ Tech Stack

Python

scikit-learn (machine learning)

Pandas & NumPy (data processing)

Streamlit (web app interface)

Pickle (for saving/loading trained model)

📂 Project Structure
TripFare/
│-- TripFare.py              # Streamlit app
│-- best_model_with_features.pkl   # Saved model & feature list
│-- requirements.txt          # Dependencies
│-- README.md                 # Project documentation

⚡ Installation

Clone this repository:

git clone https://github.com/JainKanika10/Trip_Fare_Prediction.git
cd trip-fare-prediction


Create and activate a virtual environment (optional but recommended):

python -m venv venv
source venv/bin/activate      # Linux/Mac
venv\Scripts\activate         # Windows


Install dependencies:

pip install -r requirements.txt


Run the Streamlit app:

streamlit run TripFare.py

🎯 Usage

Enter trip details in the app’s input fields.

Click Predict Fare.

Get an estimated taxi fare instantly.

📊 Model Training

Data preprocessing included:

Feature engineering (hour, AM/PM, is_night, trip_distance)

Encoding categorical variables

Scaling numerical features

Multiple models were tested (Linear Regression, Ridge, Lasso, etc.)

Best performing model saved as best_model_with_features.pkl.

🚀 Future Improvements

Include weather & traffic data for better accuracy.

Deploy the app to Heroku / Streamlit Cloud / AWS.

Add visual analytics for fare distribution.
