import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
import os
print(os.getcwd()) 
df = pd.read_csv(r'D:\Learning Projects\week10-12\Project\server_logs.csv')

df.drop_duplicates(inplace=True)

df['timestamp'] = pd.to_datetime(df['timestamp'])

df.info()
median_duration = df['request_duration'].median()
# Заповнюємо пропуск
df['request_duration'] = df['request_duration'].fillna(median_duration)
df['user_id'] = df['user_id'].fillna('unknown')

print(df.isnull().sum())

#stage 2
duration_mean = df['request_duration'].mean()
duration_count = df['request_duration'].count()
duration_std = df['request_duration'].std()

request_duration_data = {
    'Mean': duration_mean,
    'Count': duration_count,
    'STD': duration_std
}

request_duration_data

sns.boxplot(data=df, x='user_id', y='request_duration')

#bot_x виходить, це і є боти
df.corr(numeric_only=True)
print('stats: \n')
stats = df.groupby('user_id')['request_duration'].agg(['mean', 'std', 'count'])
print(stats)

print(df[df['user_id'] == 'bot_X'][['request_duration', 'request_size']].corr())