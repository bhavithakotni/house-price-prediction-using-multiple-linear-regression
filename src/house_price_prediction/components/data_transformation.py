
from src.house_price_prediction import logger
import pandas as pd
import numpy as np
import warnings
warnings.filterwarnings('ignore')
from src.house_price_prediction.config.configuration import DatatransformationConfig

class Datatransormation:
    def __init__(self,config:DatatransformationConfig):
        self.config=config
    def EDA(self):
        df=pd.read_csv('artifacts/data_ingestion/house_dataset.zip/house_prices.csv')
        df=df.drop(['Index','Title','Description','Ownership','location','Car Parking','Status','Dimensions','Plot Area','Transaction','facing','overlooking','Society'],axis=1)
        def covert_price(price):
            price=str(price)
            if 'Cr' in price:
                return float(price.replace('Cr','').strip())*10000000
            elif 'Lac' in price:
                return float(price.replace('Lac','').strip())*100000
            else:
                return None
        df['Amount(in rupees)']=df['Amount(in rupees)'].apply(covert_price)
        df['Price (in rupees)']=df['Price (in rupees)'].fillna(df['Price (in rupees)'].mean())
        df['Amount(in rupees)']=df['Amount(in rupees)'].fillna(df['Amount(in rupees)'].mean())
        df['Carpet Area']=df['Carpet Area'].astype(str).str.extract(r'(\d+)')
        df['Super Area']=df['Super Area'].astype(str).str.extract(r'(\d+)')
        df['Carpet Area']=pd.to_numeric(df['Carpet Area'],errors='coerce')
        df['Super Area']=pd.to_numeric(df['Super Area'],errors='coerce')
        df['Carpet Area']=df['Carpet Area'].fillna(df['Super Area'])
        df['Carpet Area'].isna().any()
        df['Carpet Area']=df['Carpet Area'].fillna(df['Carpet Area'].mean())
        df=df.drop('Super Area',axis=1)
        df[['current floor','total floors']]=df['Floor'].astype(str).str.extract(r'(\d+)\s+out of\s+(\d+)')
        df=df.drop('Floor',axis=1)
        df['current floor']=pd.to_numeric(df['current floor'],errors='coerce')
        df['total floors']=pd.to_numeric(df['total floors'],errors='coerce')
        df[['current floor','total floors']]=df[['current floor','total floors']].fillna(0)
        df['Furnishing']=df['Furnishing'].map({'Unfurnished':1,'Semi-Furnished':2,'Furnished':3})
        df['Furnishing']=df['Furnishing'].fillna(0)
        df['Balcony']=df['Balcony'].fillna(0)
        df['Balcony']=df['Balcony'].replace('> 10','11')
        df['Balcony']=df['Balcony'].astype(int)
        df['Bathroom']=df['Bathroom'].fillna(0)
        df['Bathroom']=df['Bathroom'].replace('> 10','11')
        df['Bathroom']=df['Bathroom'].astype(int)
        df.to_csv("artifacts/data_transformation/transformed.csv",index=False)
        return df
