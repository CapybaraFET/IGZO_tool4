import streamlit as st
import joblib
import os
import pandas as pd
from train_model2 import train_my_model

# 定義模型儲存路徑
model_file = 'model.pkl'


@st.cache_resource
def get_model():
    # 若雲端沒有模型檔，自動進行訓練
    if not os.path.exists(model_file):
        st.info("模型正在雲端訓練中，請稍候...")
        model = train_my_model()
        st.info("訓練完成")
        joblib.dump(model, model_file)
        return model
    else:
        # 直接載入既有模型
        return joblib.load(model_file)


# 載入模型
model = get_model()

# 網頁介面
st.title("IGZO TFT 材料缺陷預測工具")
st.write("請輸入元件電性參數以進行預測：")

# 使用者輸入
vth = st.number_input("輸入 V_th (V)", value=0.0)
ss = st.number_input("輸入 SS (V/dec)", value=0.1)
mobility = st.number_input("輸入 Mobility (cm2/Vs)", value=10.0)

if st.button("開始預測"):
    # 建立符合訓練格式的 DataFrame
    input_data = pd.DataFrame([[vth, ss, mobility]],
                              columns=['V_th (V)', 'SS (V/dec)', 'Mobility (cm2/Vs)'])

    # 進行預測
    prediction = model.predict(input_data)

    # 顯示結果
    st.success(f"預測氧空缺比例 (V_o %): {prediction[0]:.4f}")