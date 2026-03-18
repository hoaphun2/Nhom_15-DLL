import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler

def clean_data(df):
    """Làm sạch dữ liệu cơ bản"""
    # Loại bỏ các cột không có giá trị phân tích hoặc chỉ có 1 giá trị duy nhất
    cols_to_drop = ['EmpID', 'EmployeeCount', 'EmployeeNumber', 'Over18', 'StandardHours']
    df_cleaned = df.drop(columns=[c for c in cols_to_drop if c in df.columns])
    return df_cleaned

def encode_features(df):
    """Mã hóa các biến phân loại và chuẩn hóa dữ liệu"""
    df_encoded = df.copy()
    le = LabelEncoder()
    
    # Lấy danh sách các cột kiểu object (chuỗi)
    categorical_cols = df_encoded.select_dtypes(include=['object']).columns
    
    for col in categorical_cols:
        df_encoded[col] = le.fit_transform(df_encoded[col])
        
    return df_encoded

def scale_features(X_train, X_test):
    """Chuẩn hóa thang đo cho các đặc trưng số"""
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    return X_train_scaled, X_test_scaled