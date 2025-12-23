import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression

#pip install scikit-learn pandas matplotlib

st.title("Salary prediction programe")

#Read csv data set

df= pd.read_csv ("Exp_Salary.csv")
st.subheader("Salary data set")
st.dataframe(df)

Prediction = LinearRegression()
Prediction.fit(df[["Years"]],df["Salary"])

#here we will ask for input

Exp = st.number_input("Enter Experience in years :" ,1,50)


#Prediction
Pred = Prediction.predict([[Exp]])
st.subheader("Predicted Salary")
st.write(int(Pred[0]))

