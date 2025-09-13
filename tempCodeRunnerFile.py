import pandas as pd
df = pd.read_csv("D:\Python Files (From Excelr)\Anova Test Project\Iris_Anova.csv")

df.info()
print(df)

sepalWidthCm = df.iloc[:,1]
print(sepalWidthCm)

setosa = df[df['target']==0]
print(setosa)


versicolor = df[df['target']==1]
print(versicolor)

virginica = df[df['target']==2]
print(virginica)

group1_setosa = df[df['target']==0]['SepalWidthCm']
print(group1_setosa)

group2_versicolor = df[df['target']==1]['SepalWidthCm']
print(group2_versicolor)

group3_virginica = df[df['target']==2]['SepalWidthCm']
print(group3_virginica)

print(df.columns)

mean = [group1_setosa.mean(),group2_versicolor.mean(),group3_virginica.mean()] #mean of sepal width of all 3 categories.
print(mean)