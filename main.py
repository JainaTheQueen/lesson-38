import pandas as pd
import numpy as np
exam_data = {'name':['Anastasia','Dima','Katherine','James','Emily','Michael','Matthew','Laura','Kevin','Jonas'],
             'score':[12.5,9,16.5,np.nan,9,20,14.5,np.nan,8,19],
             'attempts':[1,3,2,3,2,3,1,1,2,1],
             'qualify':['yes','no','yes','no','no','yes','yes','no','no','yes']}
labels=['student 1','student 2','student 3','student 4','student 5','student 6','student 7','student 8','student 9','student 10']
df=pd.DataFrame(exam_data,index=labels)
print("Summary of the basic information about this DataFrame and its data: ",df.info())
print("The first 5 records are: ",df.head())
print("The last 5 records are: ",df.tail())