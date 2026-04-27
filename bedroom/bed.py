import pandas as pd

df = pd.read_csv("bedroom.csv")
n = len(df)
print(df)

for i in range(0,n-1):
    for j in range(1,n-i-1):
        if (df['area'][j]>df['area'][j+1]):
            temp = df['bedroom'][j]
            df['bedroom'][j] = df['bedroom'][j+1]
            df['bedroom'][j+1]=temp
            temp = df['bedroom'][j]
            df['price'][j] = df['price'][j + 1]
            df['price'][j + 1] = temp
            temp = df['area'][j]
            df['area'][j] = df['area'][j + 1]
            df['area'][j + 1] = temp

print("after df")
print(df)