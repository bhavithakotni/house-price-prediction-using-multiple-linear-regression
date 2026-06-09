from src.house_price_prediction.config.configuration import TrainingConfig
from src.house_price_prediction import logger
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import warnings
warnings.filterwarnings('ignore')
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error,r2_score,mean_absolute_error
from src.house_price_prediction.utilis.common import get_size
class Training:
    def __init__(self,config:TrainingConfig):
        self.config=config
    def model_training(self):
        df=pd.read_csv("artifacts/data_transformation/transformed.csv")
        X=df.drop('Amount(in rupees)',axis=1)
        y=df['Amount(in rupees)']
        X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)
        model=LinearRegression()
        model.fit(X_train,y_train)
        y_pred=model.predict(X_test)
        print(y_pred)
        for feature,coef in zip(X.columns,model.coef_):
            print(f'{feature}:{coef}')
        mae=mean_absolute_error(y_test,y_pred)
        mse=mean_squared_error(y_test,y_pred)
        rmse=np.sqrt(mse)
        r2=r2_score(y_test,y_pred)
        print(f'mean_absolute_error:{mae}')
        print(f'mean_square_error:{mse}')
        print(f'r2:{r2}')
        print(f'rsme:{rmse}')
        plt.figure(figsize=(2,2))
        plt.scatter(y_test,y_pred)
        plt.xlabel('actual price')
        plt.ylabel('predicted price')
        plt.title('actual vs predicted house prices')
        plt.show()
