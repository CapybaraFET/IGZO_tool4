import pandas as pd
from sklearn.ensemble import RandomForestRegressor
import joblib


def train_my_model():
    # 讀取訓練資料
    file_path = 'IGZO_Synthetic_Dataset.xlsx'
    df = pd.read_excel(file_path, sheet_name='Features_Dataset')

    # 定義標準化的特徵名稱
    features = ['V_th (V)', 'SS (V/dec)', 'Mobility (cm2/Vs)']
    X = df[features]
    y = df['V_o (%)']

    # 訓練模型
    rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
    rf_model.fit(X, y)

    return rf_model