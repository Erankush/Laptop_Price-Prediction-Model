import streamlit
import streamlit as st
import pickle
import numpy as np
pipe=pickle.load(open('pipe.pkl','rb'))
df=pickle.load(open('df.pkl','rb'))

st.title("Laptop Price Predictor")
#brand
company=st.selectbox("Brand",df['Company'].unique())

#type of laptop
type=st.selectbox("Type",df['TypeName'].unique())

#ram
Ram=st.selectbox("Ram(in GB)",[2,4,6,8,12,16,24,32,64])

# weight
weight=st.number_input("Weight")

#TouchScreen
Touch=st.selectbox("Touch",["No","Yes"])

# IPS
ips=st.selectbox("IPS",["No","Yes"])

# PPi
#screensize
ss=st.number_input("Screen Size")

resoluiton=st.selectbox("Screen Resolution",["1366x768", "1600x900", "1920x1080", "2560x1440", "3200x1800", "3840x2160", "1280x800", "1440x900", "1680x1050", "1920x1200", "2256x1504", "2304x1440", "2560x1600", "2880x1800", "3024x1964", "3456x2234", "3840x2400", "2000x1200", "2160x1440", "2736x1824", "3000x2000", "3240x2160", "1024x768", "1280x1024", "1440x960", "1600x1200"
])

# CPU
cpu=st.selectbox("CPU_Brand",df['CPU_BRAND'].unique())

hdd=st.selectbox("HDD(in GB)",[0,128,256,512,1024,2048])
sdd=st.selectbox("SDD(in GB)",[0,8,128,256,512,1024])

gpu=st.selectbox("GPU_Brand",df['Gpu_Brand'].unique())

os=st.selectbox("OS",df['OS'].unique())

if st.button("Predict Price"):
    ppi=None
    if Touch=="Yes":
        Touch=1
    else:
        Touch=0

    if ips=="Yes":
        ips=1
    else:
        ips=0

    x_res=int(resoluiton.split('x')[0])
    y_res = int(resoluiton.split('x')[1])
    ppi=((x_res**2)+(y_res**2))**0.5/ss
    query=np.array([company,type,Ram,weight,Touch,ips,ppi,cpu,hdd,sdd,gpu,os])

    query=query.reshape(1,12)
    price = int(np.exp(pipe.predict(query))[0])
    st.title(f"The Predicted price is {price}")
