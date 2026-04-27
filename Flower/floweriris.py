import threading
import pandas as pd
from sklearn.datasets import load_iris
iris = load_iris()
iris_df = pd.DataFrame(data=iris.data,columns=iris.feature_names)
iris_df['species'] = iris.target_names[iris.target]
max_petal_length = iris_df.loc[iris_df.groupby('species')['petal length (cm)'].idxmax()]
min_petal_length = iris_df.loc[iris_df.groupby('species')['petal length (cm)'].idxmin()]
def write_details(length,output_file):
    length.to_csv(output_file,index=False)  #to generate output file
    print("Details saved !")

thread1 = threading.Thread(target=write_details,args=(max_petal_length,"output_1.csv"))
thread2 = threading.Thread(target=write_details,args=(min_petal_length,"output_2.csv"))
thread1.start()
thread2.start()
thread1.join()
thread2.join()

