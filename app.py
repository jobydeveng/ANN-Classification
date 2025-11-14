import streamlit as st
import pandas as pd
import numpy as np
import pickle
from sklearn.preprocessing import StandardScaler,OneHotEncoder,LabelEncoder
import tensorflow as tf 


# load the trained model
model = tf.keras.models.load_model('model.h5')

# load the encoders and scalars
with open('onehot_encoder_geo.pkl','rb') as file:
    onehot_encoder_geo = pickle.load(file)

with open('label_encoder_gender.pkl','rb') as file:
    label_encoder_gender = pickle.load(file)

with open('Scalar.pkl','rb') as file:
    scaler = pickle.load(file)

## straelit app
st.title("Customer Churn Prediction")

#user input features
credit_score = st.number_input("Credit Score",min_value=300,max_value=850,value=600)
geography = st.selectbox("Geography",["France","Germany","Spain"])
gender = st.selectbox("Gender",["Male","Female"])
age = st.number_input("Age",min_value=18,max_value=100,value=30)
tenure = st.number_input("Tenure",min_value=0,max_value=10,value=0)
balance = st.number_input("Balance",min_value=0,value=0)
num_of_products = st.number_input("Number of Products",min_value=1,max_value=4,value=1)
has_cr_card = st.selectbox("Has Credit Card",[0,1])
is_active_member = st.selectbox("Is Active Member",[0,1])
estimated_salary = st.number_input("Estimated Salary",min_value=0,value=0)


# Prepare input data
input_data = pd.DataFrame({
    'CreditScore':[credit_score],
    'Gender': [label_encoder_gender.transform([gender])[0]],
    'Age': [age],
    'Tenure': [tenure],
    'Balance': [balance],
    'NumOfProducts': [num_of_products],
    'HasCrCard': [has_cr_card],
    'IsActiveMember': [is_active_member],
    'EstimatedSalary': [estimated_salary]

})

# one-hot encode 'Geography
geo_encoded = onehot_encoder_geo.transform([[geography]]).toarray()
geo_encoded_df = pd.DataFrame(geo_encoded,columns=onehot_encoder_geo.get_feature_names_out(['Geography']))

# concatination of one hot encode
input_data = pd.concat([input_data.reset_index(drop=True),geo_encoded_df],axis=1)


# scale thr input data
input_scaled = scaler.transform(input_data)

#prediction churn
prediction = model.predict(input_scaled)
prediction_prob = prediction[0][0]

st.write(f"Prediction Probability: {prediction_prob:.2f}")

# display the prediction
if prediction_prob > 0.5:
    st.write("The customer is likely to exit the bank")
else:
    st.write("The customer is likely to stay with the bank")