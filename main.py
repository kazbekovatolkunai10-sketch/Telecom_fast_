from fastapi import APIRouter, FastAPI
import joblib
import uvicorn
from pydantic import BaseModel


log_model =joblib.load('telecom_model.pkl')
scaler = joblib.load('telecom_scaler.pkl')

telecom_app = FastAPI()

gender_list = ['Male']

Partner_list = ['No']

Dependents_list = ['Yes']

PhoneService_list = ['Yes']

MultipleLines_list = ['No', 'Yes']

InternetService_list = ['Fiber optic', 'No']

OnlineSecurity_list = ['Yes', 'No internet service']

OnlineBackup_list = ['No', 'No internet service']

DeviceProtection_list = ['Yes', 'No internet service']

TechSupport_list = ['Yes', 'No internet service']

StreamingTV_list = ['Yes', 'No internet service']

StreamingMovies_list = ['Yes', 'No internet service']

Contract_list = ['One year', 'Two year']

PaperlessBilling_list = ['No']

PaymentMethod_list = ['Mailed check', 'Bank transfer (automatic)',
    'Credit card (automatic)']

telecom_predict = APIRouter(prefix='/predict', tags=['Telecom Projects'])

class TelecomSchema(BaseModel):
    gender: str
    SeniorCitizen: int
    Partner: str
    Dependents: str
    tenure: int
    PhoneService: str
    MultipleLines: str
    InternetService: str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling: str
    PaymentMethod: str
    MonthlyCharges: int
    TotalCharges: int


@telecom_predict.post('/')
async def telecom_information(telecom: TelecomSchema):
    telecom_data = telecom.dict()


    telecom_gender = telecom_data.pop('gender')
    telecom_gender_0_1 =[
        1 if telecom_gender == i else 0 for i in gender_list
    ]

    telecom_Partner = telecom_data.pop('Partner')
    telecom_Partner_1_0 = [
        1 if telecom_Partner == i else 0 for i in Partner_list
    ]

    telecom_Dependents = telecom_data.pop('Dependents')
    telecom_Dependents_1_0 = [
        1 if telecom_Dependents == i else 0 for i in Dependents_list
    ]

    telecom_PhoneService = telecom_data.pop('PhoneService')
    telecom_PhoneService_1_0 = [
        1 if telecom_PhoneService == i else 0 for i in PhoneService_list
    ]

    telecom_MultipleLines = telecom_data.pop('MultipleLines')
    telecom_MultipleLines_1_0 = [
        1 if telecom_MultipleLines == i else 0 for i in MultipleLines_list
    ]

    telecom_InternetService = telecom_data.pop('InternetService')
    telecoms_InternetService_1_0 = [
        1 if telecom_InternetService == i else 0 for i in InternetService_list
    ]

    telecom_OnlineSecurity = telecom_data.pop('OnlineSecurity')
    telecom_OnlineSecurity_1_0 = [
        1 if telecom_OnlineSecurity == i else 0 for i in OnlineSecurity_list
    ]

    telecom_OnlineBackup = telecom_data.pop('OnlineBackup')
    telecom_OnlineBackup_1_0 = [
        1 if telecom_OnlineBackup == i else 0 for i in OnlineBackup_list
    ]

    telecom_DeviceProtection = telecom_data.pop('DeviceProtection')
    telecom_DeviceProtection_1_0 = [
        1 if telecom_DeviceProtection == i else 0 for i in DeviceProtection_list
    ]

    telecom_TechSupport = telecom_data.pop('TechSupport')
    telecom_TechSupport_1_0 = [
        1 if telecom_TechSupport == i else 0 for i in TechSupport_list
    ]

    telecom_StreamingTV = telecom_data.pop('StreamingTV')
    telecom_StreamingTV_1_0 = [
        1 if telecom_StreamingTV == i else 0 for i in StreamingTV_list
    ]

    telecom_StreamingMovies = telecom_data.pop('StreamingMovies')
    telecom_StreamingMovies_1_0 = [
        1 if telecom_StreamingMovies == i else 0 for i in StreamingTV_list
    ]

    telecom_Contract = telecom_data.pop('Contract')
    telecom_Contract_0_1 = [
        1 if telecom_Contract == i else 0 for i in Contract_list
    ]

    telecom_PaperlessBilling = telecom_data.pop('PaperlessBilling')
    telecom_PaperlessBilling_1_0 = [
        1 if telecom_PaperlessBilling == i else 0 for i in PaperlessBilling_list
    ]

    telecom_PaymentMethod = telecom_data.pop('PaymentMethod')
    telecom_PaymentMethod_1_0 = [
        1 if telecom_PaymentMethod == i else 0 for i in PaymentMethod_list
    ]

    telecom_list = [list(telecom_data.values()) +
        telecom_gender_0_1 + telecom_Partner_1_0 + telecom_Dependents_1_0 + telecom_PhoneService_1_0 +
        telecom_MultipleLines_1_0 + telecoms_InternetService_1_0 + telecom_OnlineSecurity_1_0 +
        telecom_OnlineBackup_1_0 + telecom_DeviceProtection_1_0 + telecom_TechSupport_1_0 +
        telecom_StreamingTV_1_0 + telecom_StreamingMovies_1_0 + telecom_Contract_0_1 +
        telecom_PaperlessBilling_1_0 + telecom_PaymentMethod_1_0
    ]

    telecom_answer = scaler.transform(telecom_list)
    telecom_pred = log_model.predict(telecom_answer)[0]


    answer = 'Stay' if telecom_pred == 1 else "Don't stay"

    return {
        'Answer': answer,
    }

telecom_app.include_router(telecom_predict)

if __name__ == '__main__':
    uvicorn.run(telecom_app, host='127.0.0.1', port=8000)
