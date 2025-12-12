import torch
import pandas as pd
import numpy as np


csv = pd.read_csv('test-data.csv')
df = pd.DataFrame(csv)
print(df)
df['time-stamp'] = pd.to_datetime(df['time-stamp'], format='%d/%m/%Y %H:%M')
df['Date'] = df['time-stamp'].dt.date
df['wind-direction'] = df['wind-direction'].astype(str).str.split('-').str[0].astype(float)

df['wd_rad'] = np.deg2rad(df['wind-direction'])

df['Wx'] = df['wind-speed'] * np.sin(df['wd_rad'])
df['Wy'] = df['wind-speed'] * np.cos(df['wd_rad'])


agg_rules = {
    'temp': 'mean',        # เฉลี่ย
    'rain': 'sum',             # ผลรวม (สำคัญมาก)
    'Huminidy': 'mean',       # เฉลี่ย
    'pressure': 'mean',         # เฉลี่ย
    'wind-speed': 'mean',     # ความเร็วลมเฉลี่ย
    'wind-roar': 'max',       # ลมกระโชกสูงสุดในวันนั้น
    'Wx': 'mean',            # เฉลี่ยเวกเตอร์ X
    'Wy': 'mean'             # เฉลี่ยเวกเตอร์ Y
}

# Group by วันที่ และรวมข้อมูล
daily_df = df.groupby('Date').agg(agg_rules)

# --- ขั้นตอนแปลง Vector ลมกลับเป็นองศา ---

# คำนวณมุมกลับด้วย arctan2 (จะได้ค่าเป็น Radians)
daily_df['ทิศทางลม_เฉลี่ย'] = np.arctan2(daily_df['Wx'], daily_df['Wy'])

# แปลงเป็น องศา (Degrees)
daily_df['ทิศทางลม_เฉลี่ย'] = np.degrees(daily_df['ทิศทางลม_เฉลี่ย'])

# ปรับค่าให้เป็น 0-360 องศา (กรณีติดลบ)
daily_df['ทิศทางลม_เฉลี่ย'] = (daily_df['ทิศทางลม_เฉลี่ย'] + 360) % 360

# ลบคอลัมน์คำนวณชั่วคราวทิ้งเพื่อให้ข้อมูลสะอาด
daily_df = daily_df.drop(columns=['Wx', 'Wy'])

# แสดงผลลัพธ์
print(daily_df)
output_filename = "hr_csv.csv"
daily_df.to_csv(output_filename, encoding='utf-8-sig')

print(f"บันทึกไฟล์สำเร็จ: {output_filename}")
print(daily_df)