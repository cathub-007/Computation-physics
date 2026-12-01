###전산물리 1029==========================================
##머신러닝
#KNN
import matplotlib.pyplot as plt

x=[4,5,10,4,3,11,14,8,10,12]
y=[21,19,24,17,16,25,24,22,21,21]
classes=[0,0,1,0,0,1,1,0,1,1]

plt.scatter(x,y,c=classes) #classes에 따라 c(color)를 바꿔라
plt.show()

#fit the KNN algorithm with K=1:
from sklearn.neighbors import KNeighborsClassifier

data=list(zip(x,y))
knn=KNeighborsClassifier(n_neighbors=1)

print(list(zip(x,y))) #좌표 보여줌

knn.fit(data,classes)

#use it to classify a new data point:
new_x=8
new_y=21
new_point=[(new_x,new_y)]

prediction=knn.predict(new_point)

plt.scatter(x+[new_x],y+[new_y],c=classes+[prediction[0]])
plt.text(x=new_x-1.7,y=new_y-0.7,s=f"new point, class:{prediction[0]}")
plt.show()

#do the same thing, but with a higher K value (k=5) which changes the prediction:


#IRIS
##iris dataset loading
from sklearn import datasets

#붓꽃 데이터셋 로드
iris=datasets.load_iris()

##iris dataset의 내용 terminal에서 출력하기
#데이터 전체 출력
print("Iris Dataset Overview\n")
print("Keys:",iris.keys(),"\n")

print("Description:\n",iris['DESCR'][:2000],"\n...") #설명이 길어 일부만 출력
print("\nFeature Names:\n",iris['feature_names'],"\n")
print("Target Names:\n",iris['target_names'],"\n")

print("Data (features):\n",iris['data'],"\n")
print("Target (class labels):\n",iris['target'])

##iris dataset을 내 컴퓨터에 csv 파일로 저장하기
import os
os.chdir(os.path.abspath(os.path.dirname(__file__)))

import pandas as pd
from sklearn.datasets import load_iris

iris=load_iris()

iris_df=pd.DataFrame(data=iris['data'],columns=iris['feature_names'])
iris_df['target']=iris['target']

iris_df.to_csv("iris_dataset.csv",index=False) #현재 작업 디렉토리에 저장

##저장한 iris dataset을 통해 sepeal eidth vs sepal length 분포도 그리기
from sklearn import datasets

iris=datasets.load_iris()

import matplotlib.pyplot as plt

fig, ax=plt.subplots()
scatter=ax.scatter(iris.data[:,0],iris.data[:,1],c=iris.target)
ax.set(xlabel=iris.feature_names[0],ylabel=iris.feature_names[1])
ax.legend(scatter.legend_elements()[0],iris.target_names,loc="lower right",title="Classes")

plt.show()


###전산물리 1103=====================================================================
##Scikit Learn의 knn 알고리즘을 이용해서 학습&테스트

#데이터 로드----------------------------------------------------------------------------
import os
os.chdir(os.path.abspath(os.path.dirname(__file__)))

import pandas as pd

from sklearn.datasets import load_iris
iris_dataset=load_iris()

#데이터 살펴보기------------------------------------------------------------------------
type(iris_dataset)

print("key value from iris_dataset:",iris_dataset.keys())

print(iris_dataset['DESCR'])
print(iris_dataset['DESCR'][:500]+"\n...")

print("feature_names value from iris_dataset:",iris_dataset['feature_names'])
print("target_names value from iris_dataset:",iris_dataset['feature_names'])

#로컬에서 데이터 직접 불러오기-----------------------------------------------------------
iris=pd.read_csv("iris.csv")
print(iris.head())

#data processing------------------------------------------------------------------------
#x축,y축 나누기
x_iris=iris[["sepal.length","sepal.width","petal.length","petal.width"]]
y_iris=iris[["variety"]]

#컬럼값 변경--------------------------------------------------------
x_iris_columns=['sepal length (cm)','sepal width (cm)','petal length (cm)','petal width (cm)']
x_iris_columns=x_iris_columns
print(x_iris.head(5))

y_iris
print(y_iris['variety'].unique())

print("x_axis",x_iris_columns)
print("y_axis",y_iris)

#함수를 이용해서 나누기------------------------------------------------------------
from sklearn.model_selection import train_test_split
x_train,x_test,y_train,y_test=train_test_split(x_iris,y_iris,test_size=0.3,random_state=0)

print("x_train 크기: {}".format(x_train.shape))
print("y_train 크기: {}".format(y_train.shape))

print("x_test 크기: {}".format(x_train.shape))
print("y_test 크기: {}".format(y_train.shape))

#machine learning modeling------------------------------------------------------
from sklearn.neighbors import KNeighborsClassifier
knn=KNeighborsClassifier(n_neighbors=3)

#training----------------------------------------------------------------------------
# print(x_train)

# print(y_train)

print(y_train.shape)
print(y_train.values.ravel().shape)

#prediction------------------------------------------------------------------------------
##knn 알고리즘 training
knn.fit(x_train, y_train.values.ravel())

import numpy as np

#'sepal length (cm)', 'sepal width (cm)', 'petal length (cm)','petal width (cm)' 을 임의로 정한
#5,2.9,1,0.2의 수치로 정함
Our_x=np.array([[5,2.9,1,0.2]])
# Our_x

#임의의 데이터로 prediction
prediction=knn.predict(Our_x)
print("예측: {}".format(prediction))

y_pred=knn.predict(x_test)
print("테스트 세트에 대한 예측값:\n {}".format(y_pred))

#Accuracy----------------------------------------------------------------------------------
#y_test 를 1차원 matrix로 변경
y_test_flatten=np.array(y_test).flatten()

print("테스트 세트의 정확도: {:.2f}".format(np.mean(y_pred == y_test_flatten)))

print("테스트 세트의 정확도: {:.2f}".format(knn.score(x_test , y_test_flatten)))



###전산물리 1105===========================================================================
##머신러닝2---------------------------------------------------------------------------------
#linear regression 1: linear fit from given data---------------------------------------------

#start by drawing a scatter plot-----------------------
import matplotlib.pyplot as plt

x=[5,7,8,7,2,17,2,9,4,11,12,9,6]
y=[99,86,87,88,111,86,103,87,94,78,77,85,86]

plt.scatter(x,y)
plt.show()


#from scify statistics-------------------
import matplotlib.pylab as plt
from scipy import stats

#sample data
x=[5,7,8,7,2,17,2,9,4,11,12,9,6]
y=[99,86,87,88,111,86,103,87,94,78,77,85,86]

#perform linear regression
slope, intercept, r, p, std_err = stats.linregress(x,y)

#define the regressoin function
def myfunc(x):
    return slope*x+intercept

#generate model values
mymodel=list(map(myfunc,x))
#-----------------------------------------
plt.scatter(x,y)
plt.plot(x,mymodel)
plt.show()
#-----------------------------------------

#scatter plot of data points
plt.scatter(x,y,color='blue',label='Data Points')

#plot the regression line
plt.plot(x,mymodel,color='red',label=f"Regression Line (r={r:.2f}, std_err={std_err:.2f})")

#add legend
plt.legend()

#display plot
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Linear Regression Plot')
plt.show()

#predict future values------------------
from scipy import stats

x=[5,7,8,7,2,17,2,9,4,11,12,9,6]
y=[99,86,87,88,111,86,103,87,94,78,77,85,86]

slope, intercept, r, p, std_err = stats.linregress(x,y)

def myfunc(x):
    return slope*x+intercept

prediction=myfunc(10)

print(prediction)

#polynomial regression---------------------------------------------------------------
#start by drawing a scatter plot------------
import matplotlib.pyplot as plt

x=[1,2,3,5,6,7,8,9,10,12,13,14,15,16,18,19,21,22]
y=[100,90,80,60,60,55,60,65,70,70,75,76,78,79,90,99,99,100]

plt.scatter(x,y)
plt.show()

#from numpy polyfit & scikitlearn metrics---------------------
import numpy
import matplotlib.pyplot as plt
from sklearn.metrics import r2_score

#sample data
x=[1,2,3,5,6,7,8,9,10,12,13,14,15,16,18,19,21,22]
y=[100,90,80,60,60,55,60,65,70,70,75,76,78,79,90,99,99,100]

#fit a polynomial regression model (degree 3)
mymodel=numpy.poly1d(numpy.polyfit(x,y,3))

#generate line points for the polynomial curve
myline=numpy.linspace(1,22,100)

#calculate R-squared score
r2=r2_score(y,mymodel(x))

#plot scatter points and regression line
plt.scatter(x,y,color='blue',label='Data Points')
plt.plot(myline,mymodel(myline),color='red',label=f"Regression Line (R^2 = {r2:.2f})")

#add labels, title, and legend
plt.xlabel('X')
plt.ylabel('Y')
plt.title('Polynomial Regression with R^2 Score')
plt.legend()
plt.show()

##linear regression 2: polynomial regression (linear fit) using sine function with random noise
import numpy as np
from matplotlib import pyplot as plt

print(np.pi)

#true data
N=100

#reshape=기존 데이터는 유지하고 차원과 형상을 바꿈
#ex) 3개의 행과 4개의 열로 구성된 배열로 재설정하고 싶으면 reshape(3,4)
#reshape(N,1)=N개의 행, 1개의 열

X=np.linspace(0,2*np.pi,N).reshape(N,1)
print(X[:5])

#plot 그리기
y=np.sin(X)
plt.plot(X,y)
plt.scatter(X,y)
plt.show()

#랜덤 노이즈 만들어주기
np.random.seed(1)
y += 0.3*np.random.rand(N,1)

plt.scatter(X,y)
plt.title('sine save noise data')
plt.show()

#기존 그래프와 함께 plotting
y = np.sin(X)
plt.plot(X,y)

#add noise
np.random.seed(1)
y += 0.3*np.random.rand(N,1)

plt.scatter(X,y)
plt.title('sine save noise data')
plt.show()

#shuffle data
np.random.seed(10)

#N은 100이므로 0~99까지의 수를 섞어준다
idx=np.random.permutation(N)
print(idx)

#shuffling dataset
shuffle_X=X[idx]
shuffle_y=y[idx]

print(shuffle_X[:3])
print(shuffle_y[:3])

#split train and test(3:1)
#3:1의 비율로 train test를 나눔
n=int(N*(3/4))

#train data
X_train=shuffle_X[:n]
y_train=shuffle_y[:n]

#test data
X_test=shuffle_X[n:]
y_test=shuffle_y[n:]

#plot
plt.scatter(X_train,y_train,label='train')
plt.legend()
plt.title('sine wave train data')
plt.show()

plt.scatter(X_test,y_test,label='test')
plt.legend()
plt.title('sine wave test data')
plt.show()

#Perform linear regression
from sklearn.linear_model import LinearRegression

reg=LinearRegression()
reg.fit(X_train, y_train)

print('w0: ',reg.intercept_)
print('w1: ',reg.coef_)

Pred=reg.predict(X_train)

plt.figure()
plt.scatter(X_train, Pred, label='pred')
plt.scatter(X_train, y_train, label='target')
plt.legend()
plt.title('train data')
plt.show()

plt.figure()
plt.scatter(X_test, reg.predict(X_test),label='pred')
plt.scatter(X_test,y_test,label='target')
plt.legend()
plt.title('test data')
plt.show()



###전산물리 1110=======================================================================
##Linear regression 3: polynomial regression training and test--------------------------
#predict the sine function with polynomial regression---------------
import numpy as np
from matplotlib import pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

N=100

X=np.linspace(0,2*np.pi,N).reshape(N,1)

y=np.sin(X)
y+=0.2*np.random.rand(N,1)

polynomial=PolynomialFeatures(degree=3,include_bias=False)
sin_new_feature=polynomial.fit_transform(X)

print('기존의 x[0]:',X[1])
print('Feature가 추가된 x[0]:',sin_new_feature[1])

print(sin_new_feature)

#shuffle data
idx=np.random.permutation(N)

shuffle_X=sin_new_feature[idx]
shuffle_y=y[idx]

print(shuffle_X[:3]) #3*100???
print(shuffle_y[:3])

n=int(N*(3/4))

#train data
X_train=shuffle_X[:n]
y_train=shuffle_y[:n]

#test data
X_test=shuffle_X[n:]
y_test=shuffle_y[n:]

reg=LinearRegression()
reg.fit(X_train,y_train)

print('w0: ',reg.intercept_)
print('w1: ',reg.coef_)

Pred=reg.predict(X_train)

plt.figure()
plt.scatter(X_train[:,0], Pred, label='pred')
plt.scatter(X_train[:,0], y_train, label='target')
plt.legend()
plt.title('train data')
plt.show()

test_Pred=reg.predict(X_test)

plt.figure()
plt.scatter(X_test[:,0], test_Pred,label='pred')
plt.scatter(X_test[:,0],y_test,label='target')
plt.legend()
plt.title('test data')
plt.show()

X_all=shuffle_X[:]
y_all=shuffle_y[:]

all_Pred=reg.predict(X_all)


plt.figure()
plt.scatter(X_all[:,0], all_Pred,label='pred')
plt.scatter(X_all[:,0],y_all,label='target')
plt.legend()
plt.title('all data')
plt.show()



###전산물리 1112========================================================================
##machine learning practice 3: overfitting and ridge regression========================
##1차원 regression--------------------------------------
#graph 상에 임의로 dot을 찍어서 차수에 따른 그래프의 변화를 확인한다
#데이터와 1차(선형) 회귀

from sklearn.linear_model import LinearRegression
import numpy as np
import matplotlib.pyplot as plt

x=np.arange(1,11).reshape(10,1)
y=np.array([7,8,7,13,16,15,19,23,18,21]).reshape(10,1)

plt.plot(x,y,'ro') #bo=blue+circle / use go (green circle)

axes=plt.gca() #현재 figure의 축을 가져옴
axes.set_ylim([0,30])

plt.show()

reg=LinearRegression()
reg.fit(x,y)

w0=reg.intercept_
w1=reg.coef_

print('w0: ',w0)
print('w1: ',w1)

y_pred=reg.predict(x)

plt.plot(x,y,'ro')
plt.plot(x,y_pred)

#gca(get current axes)=그래프의 축을 설정
axes=plt.gca()
axes.set_xlim([0,11])
axes.set_ylim([0,30]) #gca
plt.show()


##2차원 regression------------------------------
#2차원 그래프, 2차(quadratic) 다항 회귀
#np_c => 1차원 배열 두 개를 col 방향으로 나열해서 concatenation
x_2=np.c_[x,x**2] #다항 회귀(polynomial regression)에서 기존 입력값 x에 '제곱항'을 추가
#print(x_2)

reg=LinearRegression()
reg.fit(x_2,y)

w0=reg.intercept_
w=reg.coef_

print('w0: ',w0)
print('w1: ',w[0][0])
print('w2: ',w[0][1])

print(reg.coef_)

y_pred_2=reg.predict(x_2)

plt.plot(x,y,'ro')
plt.plot(x_2[:,0],y_pred_2)

#gca=그래프의 축을 설정
axes=plt.gca()
axes.set_xlim([0,11])
axes.set_ylim([0,30]) #gca를 이용해 y의 범위를 0-30으로 늘려준다
plt.show()


##3차원 regression---------------------------------
#3차원 그랲, 3차(cubic) 다항 회귀 - PolynomialFeatures 사용
#np_c => 1차원 배열 두 개를 col 방향으로 나열해서 concatenation
x_3=np.c_[x,x**2,x**3]
#print(x_3)

from sklearn.preprocessing import PolynomialFeatures

polynomial = PolynomialFeatures(degree=3,include_bias=False)
x_3_poly=polynomial.fit_transform(x)

reg=LinearRegression()
reg.fit(x_3_poly,y)

w0=reg.intercept_
w=reg.coef_

print(w)

print('w0: ',w0)
print('w1: ',w[0][0]) #x^1에 곱해지는 w1
print('w2: ',w[0][1]) #x^2에 곱해지는 w2
print('w3: ',w[0][2]) #x^3에 곱해지는 w3

x_2=np.array([2,4,8])
#print(x_2)

y_2=(np.array([2,4,8]) @ w.reshape(-1,1))+w0
#print(y_2)

print(w[0][2]*8+w[0][1]*4+w[0][0]*2+7.2)

y_pred_3=reg.predict(x_3_poly) #x_3_poly @ w.reshape(-1,1)+w0

plt.plot(x,y,'ro')
plt.plot(x,y_pred_3)

#gca=그래프의 축을 설정
axes=plt.gca()
axes.set_xlim([0,11])
axes.set_ylim([0,30]) #gca를 이용해 y의 범위를 0-30으로 늘려준다
plt.show()

x_new=np.arange(-5,15,0.01).reshape(-1,1)

from sklearn.preprocessing import PolynomialFeatures

polynomial=PolynomialFeatures(degree=3,include_bias=False)
x_new_3=polynomial.fit_transform(x_new)

y_pred_3=(x_new_3 @ w.reshape(-1,1))+w0

plt.plot(x_new,y_pred_3)

plt.plot(x,y,'ro')
plt.plot(x_new,y_pred_3)

#gca=그래프의 축을 설정
axes=plt.gca()
axes.set_xlim([0,11])
axes.set_ylim([0,30]) #gca를 이용해 y의 범위를 0-30으로 늘려준다
plt.show()

##7차원 regression--------------------------------------
polynomial=PolynomialFeatures(degree=7,include_bias=False)
x_7=polynomial.fit_transform(x)
#print(x_7)

reg=LinearRegression(tol=1e-15)
reg.fit(x_7,y)

w0=reg.intercept_
w=reg.coef_

print(w,"\n")

print('w0: ',w0)
print('w1: ',w[0][0]) #x^1에 곱해지는 w1
print('w2: ',w[0][1]) #x^2에 곱해지는 w2
print('w3: ',w[0][2]) #x^3에 곱해지는 w3
print('w4: ',w[0][3]) 
print('w5: ',w[0][4]) 
print('w6: ',w[0][5])
print('w7: ',w[0][6])

#x=2일 때의 값을 구해보자
y_2=(np.array([2,4,8,16,32,64,128]) @ w.reshape(-1,1))+w0
#print(y_2)

print(w[0][6]*128+w[0][5]*64+w[0][4]*32+w[0][3]*16+w[0][2]*8+w[0][1]*4+w[0][0]*2+w0)

#coef_.reshape를 알아볼 수 있게 다시 표현
print(["{:0.3f}".format(x) for x in reg.coef_.reshape(-1,)])

#w값이 기형적으로 변하는 것을 볼 수 있다.

#w와 intercept 값을 이용해서 그래프를 새로 그려보자
#그래프를 그릴 y값 구하기
y_7=(x_7 @ w.reshape(-1,1))+w0

plt.plot(x,y,'ro')
plt.plot(x,y_7)

#gca=그래프의 축을 설정
axes=plt.gca()
axes.set_ylim([0,30]) #gca를 이용해 y의 범위를 0-30으로 늘려준다
plt.show()

#x값의 범위를 좁게해서 그래프를 연결되게 그려보자
x_new=np.arange(1,10.5,0.01).reshape(-1,1)

polynomial=PolynomialFeatures(degree=7,include_bias=False)
x_new_7=polynomial.fit_transform(x_new)

#그래프를 그릴 y갑 구하기
y_7_new=(x_new_7 @ reg.coef_.reshape(-1,1)) + reg.intercept_

plt.plot(x,y,'ro')
plt.plot(x_new,y_7_new)

#gca=그래프의 축을 설정
axes=plt.gca()
axes.set_ylim([0,30]) #gca를 이용해 y의 범위를 0-30으로 늘려준다
plt.show()



###1124 전산물리학=========================================================================
##ridge method로 overfitting 완화------------------------------------------
from sklearn.linear_model import Ridge

ridge=Ridge(alpha=1.0) #수업에서는 람다

ridge.fit(x_7,y)
y_pred_ridge = ridge.predict(x_7)

w0=ridge.intercept_
#w=ridge.coef_
w=ridge.coef_.reshape(1,-1) #아래 w를 2D로 일관성을 맞추려면 reshape을 해야함
#reshape(1,-1)1:행(row) 수를 1로 고정, -1: 열(column) 수는 '자동계산'
print(w,"\n")

print('w0: ',w0) # x^0에 곱해지는 w0 ridge.coef_ 또는 reg.coef_가 1차원이라 인덱싱을 하나만 해야함
print('w1: ',w[0][0]) #x^1에 곱해지는 w1
print('w2: ',w[0][1]) #x^2에 곱해지는 w2
print('w3: ',w[0][2]) #x^3에 곱해지는 w3
print('w4: ',w[0][3]) 
print('w5: ',w[0][4]) 
print('w6: ',w[0][5])
print('w7: ',w[0][6])

#coef_.reshape를 알아 볼 수 있게 다시 표현
print(["{:0.3f}".format(x) for x in w.reshape(-1)])

#그래프가 부드러운 모양이 되도록 X_new_7을 이용
y_pred_ridge=ridge.predict(x_new_7)

plt.plot(x,y,'ro')
plt.plot(x_new, y_pred_ridge)

#gca=그래프의 축을 설정
axes=plt.gca()
axes.set_xlim([0,11])
axes.set_ylim([0,30]) #gca를 이용해 y의 범위를 0-30으로 늘려준다
plt.show()

plt.figure(figsize=(13,7))

plt.plot(x,y,'ro')
plt.plot(x_new, y_7_new)
plt.plot(x_new, y_pred_ridge)

plt.legend(['Original', 'Without Ridge', 'Ridge Regression'])

#gca=그래프의 축을 설정
axes=plt.gca()
axes.set_ylim([0,30]) #gca를 이용해 y의 범위를 0-30으로 늘려준다
plt.show()



### Machine learning practice 4=========================================================
##Boston housing
##ridge and LASSO

#Boston housing data
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import fetch_openml
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression, Ridge

#0) Boston 데이터 불러오기(openml)
#- target 컬럼명은 'MEDV': 집값
boston=fetch_openml(name="boston", version=1, as_frame=True)
x_df=boston.data
y_data=boston.target.to_numpy(dtype=float) #(n_samples,)

print(x_df)
print("원 특성 수:", x_df.shape[1], "행:", x_df.shape[0]) #13개의 feature

#1) Extended features (mglearn의 load_extended_boston과 동일 컨셉)
poly=PolynomialFeatures(degree=2, include_bias=False) #제곱+모든 상호작용=104개의 w가 나옴
x_data=poly.fit_transform(x_df.values)
feature_names=poly.get_feature_names_out(x_df.columns)

print("x data의 shape:", x_data.shape)
print("y data의 shape:", y_data.shape)
print(pd.DataFrame(x_data, columns=feature_names).head())

#2) 셔플 및 3:1 분할
N=x_data.shape[0]
np.random.seed(3)
idx=np.random.permutation(N)
print("셔플 인덱스 길이:", len(idx))

shuffle_x=x_data[idx]
shuffle_y=y_data[idx]

n=int(N*(3/4))
x_train=shuffle_x[:n]
y_train=shuffle_y[:n]
x_test=shuffle_x[n:]
y_test=shuffle_y[n:]

print("x_train:", x_train.shape, "x_test:", x_test.shape, "합:", x_train.shape[0] + x_test.shape[0])

#2-1) 수동 표준화(훈련 통계로만)
x_mean = x_train.mean(axis=0)
x_std=x_train.std(axis=0)
x_std[x_std==0]=1.0 #분산 0 보호: '표준편차가 0인 데이터는 표준편차 값을 1로 해라' 라는 뜻

x_train_s = (x_train - x_mean)/x_std
x_test_s = (x_test - x_mean)/x_std

#x_train_s : training 데이터 값들의 평균을 0, 표준 편차를 1로 만드는 작업
#뒤에 각 feature에 대한 w 값들을 서로 비교할 수 있도록 하기 위함

#3) OLS(linear regression) 학습/평가- 비표준화 공간
reg = LinearRegression(tol=1e-15)
reg.fit(x_train, y_train)
y_pred = reg.predict(x_test)

def MSE(real, predict):
    return((real-predict)**2).mean()

def get_top_bottom(data, count):
    idx_sorted=np.argsort(data)
    top_idx=idx_sorted[-count]
    bottom_idx=idx_sorted[:count]
    top_vals=[data[i] for i in top_idx]
    bottom_vals=[data[i] for i in bottom_idx]
    return top_vals, bottom_vals

print("\n=== OLS (LinearRegression) ===")
print('Training R^2 score:{:0.2f}'.format(reg.score(x_train, y_train)))
print('Test R^2 score:{:0.2f}'.format(reg.score(x_test, y_test)))
print('Mean squared error:{:0.2f}'.format(MSE(y_test, y_pred)))

W=reg.coef_
top_3_idx=np.argsort(W)[-3:]
bottom_3_idx=np.argsort(W)[:3]
print("OLS 가장 높은 W 3개 =>", ["{:0.2f}".format(W[i]) for i in top_3_idx])
print("OLS 가장 낮은 W 3개 =>", ["{:0.2f}".format(W[i]) for i in bottom_3_idx])

#4) Ridge (lambda-->alpha = 0.1, 0.5. 1. 10) - 수동 표준화 사용
ridge00=Ridge(alpha=0.0).fit(x_train_s, y_train)
ridge005=Ridge(alpha=0.05).fit(x_train_s, y_train)
ridge01=Ridge(alpha=0.1).fit(x_train_s, y_train)
ridge05=Ridge(alpha=0.5).fit(x_train_s, y_train)
ridge1=Ridge(alpha=1.0).fit(x_train_s, y_train)
ridge10=Ridge(alpha=10.0).fit(x_train_s, y_train)

def report_ridge(name, model):
    pred = model.predict(x_test_s)
    print(f"[alpha={name}] Training R^2: {model.score(x_train_s,y_train):0.2f} | "
          f"Test R^2: {model.score(x_test_s, y_test):0.2f} | "
          f"MSE: {MSE(y_test, pred):0.2f}")

print("\n lambda 값에 대한 train-test R^2, MSE값")
report_ridge("0.0", ridge00)
report_ridge("0.05", ridge005)
report_ridge("0.1", ridge10)
report_ridge("0.5", ridge05)
report_ridge("1.0", ridge1)
report_ridge("10.0", ridge10)

# 5) alpha 스윕 (0.1 ~ 10.0 까지 0.1 간격)
alpha=[i/10 for i in range(0, 101)]
train_score, test_score = [], []

for a in alpha:
    m = Ridge(alpha=a)
    m.fit(x_train_s, y_train)
    train_score.append(m.score(x_train_s, y_train))
    test_score.append(m.score(x_test_s, y_test))

plt.figure()
plt.grid(linestyle='--')
plt.plot(alpha, train_score, label="Train Score")
plt.plot(alpha, test_score, label="Test Score")
plt.title("Ridge Score (Boston, degree=2, manual standardization)")
plt.legend(loc='best')
plt.xlabel("Alpha")
plt.ylabel("R^2 Score")
plt.ylim(0, 1)
plt.show()


# 6) 계수 크기 비교 (표준화 공간 계수)
coef_ridge01=ridge01.coef_
coef_ridge05=ridge05.coef_
coef_ridge1=ridge1.coef_
coef_ridge10=ridge10.coef_

# 공정 비교용: OLS도 표준화 공간에서 다시 학습
reg_std=LinearRegression().fit(x_train_s, y_train)
W_std=reg_std.coef_

# reg_std, W_std: 모든 feature들의 값이 다르기 때문에 각 feature의 평균을 0, 표준 편차를 1로 해서 각 feature에 대한 w 값들을 서로 비교할 수 있도록 하는 작업

plt.figure(figsize=(13, 7))
plt.plot(W,         'p', label="OLS (no scaling)") # 비표준화 공간
plt.plot(W_std,     'x', label="OLS (std space)") # 표준화 공간
plt.plot(coef_ridge01, '.', label = "Ridge alpha=0.1 (std)")
plt.plot(coef_ridge05, 'v', label="Ridge alpha=0.5 (Std)")
plt.plot(coef_ridge1, 'o', label="Ridge alpha=1 (std)")
plt.plot(coef_ridge10, 'P', label="Ridge alpha=10 (std)")

# 다양한 계수들을 하나로 모아 범위 산정
stacked=np.concatenate([W, W_std, coef_ridge01, coef_ridge05, coef_ridge1, coef_ridge10])
max_abs=np.max(np.abs(stacked))
plt.ylim(-1.1 * max_abs, 1.1*max_abs)

plt.legend(loc='center', bbox_to_anchor=(1.2, 0.5))
plt.ylabel("W values")
plt.title("Coefficient Comparison (Boston degree=2, std space)")
plt.tight_layout()
plt.show()



###전산물리 1201============================================================================
##Machine learning practice 5 =================================================
# 1. A simple example------------------------------------------
import numpy as np
import matplotlib.pylab as plt
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

# X represents the size of a tumor in centimenters.
X=np.array([3.78, 2.44, 2.09, 0.14, 1.72, 1.65, 4.92, 4.37, 4.96, 4.52, 3.69, 5.88]).reshape(-1,1) #reshape(-1,1): 크기를 자동으로 계산

#  represents whether or not the tumor is cancerous (0 for "No", 1 for "Yes").
y=np.array([0,0,0,0,0,0,1,1,1,1,1,1])

#standardize the feature
scaler=StandardScaler()
X_scaled=scaler.fit_transform(X)

##logistic regression 수행
#Train logistic regression on single feature
logreg=LogisticRegression(solver='lbfgs', max_iter=1000, C=1000)
logreg.fit(X_scaled,y)

#generate prediction probabilities for plotting
X_range=np.linspace(X_scaled.min(),X_scaled.max(),100).reshape(-1,1)
y_prob=logreg.predict_proba(X_range)[:,1] #probabilities for class 1

##그래프 그리기 및 prediction
#plot the data points and logistic regression curve
plt.scatter(X_scaled,y,label='Data points', alpha=0.7)
plt.plot(X_range, y_prob, color='red',label='Logistic Regression', linewidth=2)
plt.ylabel('Cancer (1) or Not (0)', fontsize=12)
plt.xlabel('Tumor Size (scaled)',fontsize=12)
plt.title('Logistic Regression Predictions', fontsize=14)
plt.legend()
plt.show()

#predict if tumor is cancerous where the size is 3.46cm
size_to_predict=np.array([3.46]).reshape(-1,1)
size_to_predict_scaled=scaler.transform(size_to_predict)
predicted=logreg.predict(size_to_predict_scaled)
print(f"Prediction for tumor size 3.46cm:; {predicted[0]} (0=Not Cancerous, 1=Cancerous)")


# 2. wisconsin breast cancer data from scikit-learn
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# 1) Load the breast cancer dataset
br_cancer=load_breast_cancer()

print(br_cancer['DESCR'])
print(br_cancer.feature_names)
print(br_cancer.target_names)

#data frame 설정 및 data scaling
#2) convert data to pandas dataframe
x=pd.DataFrame(br_cancer.data, columns=br_cancer.feature_names)

#target 변경: malignant=1, benign=0 (1이 악성, 0이 양성)
y=pd.Series(1-br_cancer.target)

print(x.head())

#3) split data into train and test sets
x_train, x_test, y_train, y_test=train_test_split(x,y,test_size=0.3,random_state=1234,stratify=y)

#4) scale the data (30 features)
scaler=StandardScaler()

x_train_scaled=scaler.fit_transform(x_train)
x_test_scaled=scaler.transform(x_test)

##data frame 중에서 breast cancer를 감지하는 중요한 지표(worst concave points)와 target(diagnosis) 값에 대한 그래프 그리기
#Figure 1: original data

plt.figure()
plt.scatter(x['worst concave points'],y,alpha=0.5,label='Data points')
plt.ylabel('malignant (1) or benign (0)',fontsize=12)
plt.xlabel('worst concave points', fontsize=12)
plt.title('Breast Cancer Diagnosis vs. Worst Concave Points')

plt.yticks([0,1])
plt.legend()
plt.grid(alpha=0.3)
plt.show()


##sigmoid 함수 그리기
#Figure 2: Sigmoid function

def sigmoid(x):
    return 1/(1+np.exp(-x))
x_sigmoid=np.arange(-10.,10.,0.2)
sig=sigmoid(x_sigmoid)

plt.figure()
plt.plot(x_sigmoid, sig)

plt.title('Sigmoid Function')
plt.axhline(0.5,color='gray', linestyle='--')
plt.axvline(0,color='gray', linestyle='--')
plt.grid(alpha=0.3)
plt.show()

#5) Logistic regression model
model=LogisticRegression(solver='lbfgs',max_iter=1000).fit(x_train_scaled, y_train)
#'lbfgs'는 "Limited-memory Broyden-Fletcher-Goldfarb-Shanno (L-BFGS)" 알고리즘
#효율적이고 대규모 데이터셋에서도 빠르게 동작하는 알고리즘. 기본적으로 사용되는 옵션 중 하나
#x_train 데이터는 **StandardScaler**를 사용해 정규화(평균0, 표준편차1로 변환)됨

#define X and y
X=x[['worst concave points']].values #Select feature and reshape
y=y.values

#scale X
X_scaled=scaler.fit_transform(X)

#Train logistic regression on single feature
logreg=LogisticRegression(C=1000, max_iter=1000)
logreg.fit(X_scaled, y)

#create example dataframe
example_df=pd.DataFrame({'worst_concave_points': X.flatten(),'dignosis':y})

#X.flatten()을 통해 'worst_concave_pints' 데이터를 1차원 배열로 변환

#Add logistic regression predictions
example_df['logistic_preds']=logreg.predict_proba(X_scaled)[:,1]  #extract probabilities for class 1
example_df=example_df.sort_values(by='worst_concave_points')
#sort_values를 통해 'worst_concave_points' 데이터를 오름차순으로 정렬

#6)plot logistic regression predictions
plt.scatter(example_df['worst_concave_points'], example_df['dignosis'], label='Data points')
plt.plot(example_df['worst_concave_points'], example_df['logistic_preds'], color='red', label='Logistic Regression')
plt.ylabel('malignant (1) or benign (0)', fontsize=12)
plt.xlabel('worst concave points', fontsize=12)
plt.title('Logistic Regression Predictions')
plt.legend()
plt.show()

#학습된 모델로 예측값 생성
y_pred=model.predict(x_test_scaled) # 테스트 데이터에 대한 클래스 예측

#모델의 정확도 평가
accuracy=model.score(x_test_scaled,y_test) #정확도 계산
print(f"Model accuracy: {accuracy:.2f}")
