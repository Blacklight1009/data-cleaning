import pandas as pd
def load(filename):
    dfload= pd.read_csv(filename, header=None)
    return dfload

def main(filename):
    df=load(filename)
    df= df.dropna(axis=0,thresh=5)
    for x in df:
        if df[x].dtype=="object":
            df[x]=df[x].str.replace(r'\s+',' ', regex=True)
    for x in df.columns: 
        df=df.drop_duplicates(subset=[x])
    return df

dfprint=main("data1.csv")
print(dfprint)
