import numpy as np
import pandas as pd
import argparse
import pickle
import os
import glob

if __name__ == '__main__':
    parser = argparse.ArgumentParser()

    parser.add_argument('--path', type=str, help='input file path')
    parser.add_argument('-o', '--output', type=str, help='output file path')

    args = parser.parse_args()

    dataset = []
    df = pd.read_csv("./datas/Table_MouseClick_Simplified.csv")

# Preprocessing on x and y coordinates
    # Add features of the data type
    data_type = ['click_coordinates_x','click_coordinates_y']
    df['is_fractional'] = ((df[data_type[0]] % 1 != 0) | (df[data_type[1]] % 1 != 0)).astype(int)
    df['is_nonpositive'] = ((df[data_type[0]] <= 0) | (df[data_type[1]] <= 0)).astype(int)
    df['is_NaN'] = ((df[data_type[0]].isnull()) | (df[data_type[1]].isnull())).astype(int)
    
    # Data Cleaning
    for c in data_type:
        df[c] = df[c].fillna(0).astype(int)
        df[c] = df[c].astype(int)
    
# Preprocessing on timestamp
    df['click_time'] = pd.to_datetime(df['click_time'])
    df['timestamp'] = df['click_time'].astype('int64') // 10**6

    df1 = pd.DataFrame()
    print(df['timestamp'].min(), df['timestamp'].max())
    for i in range(df['timestamp'].min(), df['timestamp'].max(),100000):
        print(i)
    #df1['timestamp'] = [i for i in range(df['timestamp'].min(), df['timestamp'].max(), 5)]
    print(df1.head())


# Sort the data based on instance and then time
    df_sorted = df.sort_values(by=['credential_fingerprint', 'click_time'], ascending=[True, True])
    df_sorted.reset_index(drop=True, inplace=True)
    
    print(df_sorted.dtypes)
    print(df_sorted.tail(20))

# Add timestamp


# Add the data into dataset

'''
    dataset.append({
        'timestamp' : df[]
    })
'''






