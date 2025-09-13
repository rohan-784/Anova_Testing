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

import seaborn as sns
sns.displot(data=df,
            x='SepalWidthCm',
            hue='target',
            fill=True,
            kind='kde',
            palette=['Blue','Orange','Green'])


import matplotlib.pyplot as plt
plt.figure(figsize=(12,4))
plt.scatter(range(1,51),group1_setosa)
plt.scatter(range(1,51),group2_versicolor)
plt.scatter(range(1,51),group3_virginica)

plt.legend(df.target.unique())
plt.show()

# f_oneway - one way ANOVA
from scipy import stats
result = stats.f_oneway(group1_setosa,group2_versicolor,group3_virginica)
print(result)
# p-value is 4.49*10^-17 which is approximately equal to 0. so p<alfa.
# so reject null hypo. So interpretation: at least 1 of them is different. i.e. setosa is different.

# another example of one way ANOVA
df1=pd.read_csv("D:\Python Files (From Excelr)\Anova Test Project\Iris_Anova.csv")
final = stats.f_oneway(df1.iloc[:,0],df1.iloc[:,1],df1.iloc[:,2],df1.iloc[:,3])
print(final)
# p = 4.66 * 10^-159 which is approximately = 0. So reject null hypo.
# H0=MUsl = MUsw = MUpl = MUpw, Ha = at least one of them is different

