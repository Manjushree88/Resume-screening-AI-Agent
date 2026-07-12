import pandas as pd
import json
import os

def save_results(results):

    os.makedirs("output",exist_ok=True)

    df=pd.DataFrame(results)

    df.to_csv("output/ranking.csv",index=False)

    with open("output/ranking.json","w") as f:
        json.dump(results,f,indent=4)

    print("Saved Successfully")