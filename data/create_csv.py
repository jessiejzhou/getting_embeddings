import pandas as pd
import json
import os 


adult = 'adult.json'
with open(f'data/Info/{adult}', 'r') as f:
    info = json.load(f)

columns = info['column_names']

train_df = pd.read_csv('data/adult/adult.data', header=None, names=columns,skipinitialspace=True)

train_df.to_csv('data/adult/adult_train.csv')

# test_df
test_df = pd.read_csv(
    "data/adult/adult.test",
    header=None,
    names=columns,
    skipinitialspace=True,
    skiprows=1
)

test_df["income"] = test_df["income"].str.replace(".", "", regex=False).str.strip()
df = pd.concat([train_df, test_df], ignore_index=True)

test_df.to_csv("data/adult/adult_test.csv", index=False)

df.to_csv("data/adult/adult.csv", index=False)