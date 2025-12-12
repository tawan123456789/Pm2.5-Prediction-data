import torch
import pandas as pd
import numpy as np

pm2020 = pd.read_excel('PM2.5/PM2.5(2020).xlsx', engine='openpyxl')
pm2021 = pd.read_excel('PM2.5/PM2.5(2021).xlsx', engine='openpyxl')
pm2022 = pd.read_excel('PM2.5/PM2.5(2022).xlsx', engine='openpyxl')
pm2023 = pd.read_excel('PM2.5/PM2.5(2023).xlsx', engine='openpyxl')
pm2024 = pd.read_excel('PM2.5/PM2.5(2024).xlsx', engine='openpyxl')
pm2025 = pd.read_excel('PM2.5/PM2.5(2025).xlsx', engine='openpyxl')
date_col_name = 'Date' 
target_col = "71T"
pm_data = pd.concat([pm2020, pm2021, pm2022, pm2023, pm2024, pm2025], ignore_index=True)
pm_data = pm_data[[date_col_name, target_col]].copy()
pm_data[date_col_name] = pd.to_datetime(pm_data[date_col_name])
print(f"pm_data: {pm_data}")
csv = pd.read_csv('hr_csv.csv')
df = pd.DataFrame(csv)
print(f"df: {df}")


merged_df = pd.merge(df, pm_data, on='Date', how='inner')
print(f"จำนวนข้อมูลที่ตรงกันและนำมาใช้ได้: {len(merged_df)} วัน")
correlation_matrix = merged_df.corr(numeric_only=True)

pm_correlation_result = correlation_matrix['71T'].drop('71T').sort_values(ascending=False)

print("\n=== ค่าความสัมพันธ์ (Correlation) กับ PM2.5 (71T) ===")
print(pm_correlation_result)
output_filename = 'pm25_weather_correlation.csv'
result_df = pm_correlation_result.reset_index()
result_df.columns = ['Variable', 'Correlation_Coefficient']

result_df.to_csv(output_filename, index=False, encoding='utf-8-sig')

print(f"\nบันทึกไฟล์สำเร็จ: {output_filename}")

# (แถม) บันทึกข้อมูลดิบที่ Merge แล้วเผื่อไว้ตรวจสอบ
merged_df.to_csv('merged_data_check.csv', index=False, encoding='utf-8-sig')
