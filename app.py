import streamlit as st
import pandas as pd
import pickle as pk

st.title("Covid predicition System")
st.image("https://www.cdc.gov/yellow-book/media/images/2025/03/4.3-COVID-19.jpg")

#Load model
load_model = pk.load(open('Covid_Classification.pickle', 'rb'))

#input data from user
Cough_symptoms = st.radio("Cough_symptoms = ", [True,False])
Fever = st.radio("Fever = ",[True,False])
Sore_throat = st.radio("Sore_throat = ", [True,False])
Shortness_of_breath = st.radio("Shortness_of_breath = ", [True,False])
Headache = st.radio("Headache = ",[True,False])
Age_60_above = st.radio("Age_60_above = ",[True,False])
Sex = st.radio("Sex = ", ["Male","Female"])
Known_contact = st.selectbox("known_contact = ", ["Abroad", "Contact with confirmed","Other"])

if Known_contact == 'Abroad':
    Known_contact = 0
elif Known_contact == "Contact with confirmed":
    Known_contact =1
else:
    Known_contact = 2

gender = {'Male': True,'Female':False}

	# Cough_symptoms	Fever	Sore_throat	Shortness_of_breath	Age_60_above	Sex	Headache	Known_contact
if st.button("Predict"):
    df = pd.DataFrame({
        'Cough_symptoms':[Cough_symptoms],
        'Fever':[Fever],
        'Sore_throat':[Sore_throat],
        'Shortness_of_breath':[Shortness_of_breath],
        'Age_60_above':[Age_60_above],
        'Sex':[gender[Sex]],
        'Headache':[Headache],
        'Known_contact':[Known_contact]
    })
    st.dataframe(df)
    result = load_model.predict(df)
    if int(result.tolist()[0]) == 1:
        st.write("Sorry you have Covid Positive!")
    else:
        st.write("Wow you have Covid Negative")
        st.balloons()

