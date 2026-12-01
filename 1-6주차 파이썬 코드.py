#### 전산물리학 0908---------------------------------------------------------
#print('hello world')
#print(10)
#print('풍선')
#print(3>5)

#### 전산물리학 0910--------------------------------------------------------------
## string'''''''''''''''''''''''''''''''''''''''''''''
#  애완동물을 소개해 주세요
animal = "고양이"
name = "해피"
age = 4
hobby = "낮잠"
is_adult = age >= 3

print("우리집" + anmal + "의 이름은" + "에요")
print(name + "는" + str(age) + "살이며," + hobby + "을 아주 좋아해요")
print(name + "는 어른일까요?" + str(is_adult))

## 간단한 수식 / 숫자처리함수''''''''''''''''''''''''''''
print(1+1)
print(3-2)
print(5*2)
print(6/3)

print(2**3)
print(5%3)
print(5//3)

print(10>3)
print(4>=7)
print(10<3)
print(5<=3)

print(3==3)
print(4==2)
print(3+4==7)

print(1!=3)
print(not(1!=3))

print((3>0)and(3<5))
print((3>0)&(3<5))

print((3>0)or(3<5))

print(3<5<7)
print(3<5<4)

#추가
number = 2+3*4
print(number)

number=number+2
print(number)

number+=2
print(number)

number*=2
print(number)

##문자열&문자열처리'''''''''''''''''''''''''''''''''''''''
sentence = '나는 소년입니다'
print(sentence)

sentence2="""
나는 소년이고, 파이선은 쉬워요
"""
#줄바꿈 할 때는 """
#나는 소년입니다 엔터 나는 소년이고, 파이선은 쉬워요 로 출력
#백슬래쉬도 사용 가능
print(sentence2)

##string function'''''''''''''''''''''''''''''''''''''''''
python = "Python is Amazing"

print(python.lower())
print(python.upper())
print(python[0].isupper())
#python의 0번째 (첫번째) 글자가 upper(대문자)인가?
print(len(python))#글자가 몇 글자?
print(python.replace("Python", "Sang Wook"))

index = python.index("n")#문자 n이 몇 번째에 있는가
print(index)
index = python.index("n", index+1)
print(index)

print(python.find("n"))
print(python.find("Java"))
#python에 원하는 값(내용이 없으면 (안찾아지면)) -1을 표시
print(python.index("Java"))
#python에 원하는 값(내용)이 없으면 오류가 나면서 더 이상 실행을 하지 않고 종료됨
#위에서 종료되었으므로 그 아래 명령들은 실행 안됨

print(python.count("n"))
#python에 n이 총 몇번 나오는지 세기

##리스트''''''''''''''''''''''''''''''''''''''''
#지하철 칸 별로 10, 20, 30명
subway1=10
subway2=20
subway3=30

#아래처럼 리스트를 사용하면 위처럼 지정하지 않아도 됨
subway = [10, 20, 30]
print(subway)

subway = ['최유정','문소연','김나연']
print(subway)

#문소연이 몇 번째 칸에 타고 있는가?
print(subway.index('문소연'))

#강유민이 다음 정류장에서 다음 칸에 탐
subway.append("강유민")
print(subway)

#김유민을 최유정 / 문소연 사이에 태워봄
subway.insert(1,"김유민")
print(subway)

#지하철에 있는 사람을 한 명씩 뒤에서 꺼냄(2는 뒤에서 두 개 꺼내는 거 인듯?)
print(subway.pop(2))
print(subway)

##dictionary'''''''''''''''''''''''''''''''''''''''
cabinet = {3: "유재석", 100:"김태호"}
print(cabinet[3])
print(cabinet[100])

print(cabinet.get(3))

print(cabinet[5])
print("hi")

cabinet = {"A-3":"유재석", "B-100":"김태호"}
print(cabinet["A-3"])
print(cabinet["B-100"])
#새손님
print(cabinet)
cabinet["A-3"]="김종국"
cabinet["C-20"]="조세호"
print(cabinet)

##set'''''''''''''''''''''''''''''''''''''''''''''''''''
#집합 set
#중복 안됨, 순서 없음
my_set={1,2,3,3,3}
print(my_set)

java={'유재석','김태호','양세형'}
python=set(['유재석','박명수'])

#교집합(java와 python을 모두 할 수 있는 개발자)''''''''''''
print(java&python)
print(java.union(python))

#합집합(java를 할 수 있거나 python을 할 수 있는 개발자)''''''''''''
print(java | python)
print(java.intersection(python))

#차집합(java는 할 수 있지만 python은 할 줄 모르는 개발자)''''''''''
print(java-python)
print(java.difference(python))

#교육받아서 python을 할 줄 아는 사람이 늘어남
python.add('김태호')
print(python)

#java를 까먹은 사람
java.remove('김태호')
print(java)


##structure change(자료구조의 변경)'''''''''''''''''''''''''''''''''''
#커피숍
menu={'커피','우유','주소'}
print(menu,type(menu))

menu=list(menu) #메뉴 타입을 리스트로
print(menu, type(menu))

menu=tuple(menu) #메뉴 타입을 튜플로
print(menu, type(menu))

menu=set(menu) #메뉴 타입을 set로
print(menu,type(menu))

##if-------------------------------------------------------
weather=input('오늘 날씨는 어때요?')

if weather=='비' or weather=='눈'
    print('우산을 챙기세요')
elif weather=='미세먼지'
    print('마스크를 챙기세요')
else:
    print('준비물 필요 없어요')

temp = int(input('기온은 어때요?'))
if 30<=temp:
    print('너무 더워요. 나가지 마세요')
elif 10<=temp and temp<30:
    print('괜찮은 날씨에요')
elif 10<=temp<10:
    print('외투를 챙기세요')
else:
    print('너무 추워요. 나가지 마세요')

##for''''''''''''''''''''''''''''''''''''''''''''
print('대기번호:1')
print('대기번호:2')
print('대기번호:3')
print('대기번호:4')

for waiting_no in [1,2,3,4]:
    print('대기번호:{0}'.format(waiting_no))

for waiting_no in range(5): #0,1,2,3,4
    print('대기번호:{0}'.format(waiting_no))

for waiting_no in range(1,6): #1부터 6미만까지
    print('대기번호:{0}'.format(waiting_no))

starbucks=['아이언맨','토르','아이엠 그루트']
for customer in starbucks: #스타벅스의 손님을 한 명씩 부르는 것
    print('{0}, 커피가 준비되었습니다.'.format(customer))


#### 전산물리학 0915 ------------------------------------------
##while'''''''''''''''''''''''''''''''''''''''''''
#손님 5번 불러서 안 오면 커피를 버린다
customer = '토르'
index=5
while index >= 1:
    print("{0}, 커피가 준비되었습니다. {1}번 남았어요.".format(customer,index))
    index-=1
    if index==0:
        print("커피는 폐기처분 되었습니다")

customer = '아이언맨'
index=1
while True:
    print("{0}, 커피가 준비되었습니다. 호출 {1}회".format(customer,index))
    index +=1

customer = '토르'
person='unknown'

while person !=customer : #person=customer일때까지 반복
    print(print("{0}, 커피가 준비되었습니다.".format(customer))
    person=input('이름이 어떻게 되세요?')


##함수''''''''''''''''''''''''''''''''''''''''''''
def open_account():
    print('새로운 계좌가 생성되었습니다.')

#open_account()

def deposit(balance, money): #입금
    print('입금이 완료되었습니다. 잔액은 {0} 원입니다.'.format(balance+money))
    return balance+money

def withdraw(balance, money): #출금
    if balance >= money: #잔액이 출금보다 많으면
        print('출금이 완료되었습니다. 잔액은 {0} 원입니다.'.format(balance-money))
        return balance-money
    else:
        print('출금이 완료되지 않았습니다. 잔액은 {0} 원입니다.'.format(balance))
        return balance

def withdraw_night(balance, money): #저녁에 출금
    commission = 100 #수수료 100원
    if balance >= money + commission: #잔액이 출금+수수료보다 많으면
        print('출금이 완료되었습니다. 수수료 {0}원이며, 잔액은 {1}원입니다.'.format(commission, balance - money - commission))
        return commission, balance - money - commission
    else:
        print('출금이 완료되지 않았습니다. 잔액은 {0}원입니다.'.format(balance))
        return balance


balance = 0 #잔액
# balance = deposit(balance, 1000) #balance=1000이 됨
# balance=withdraw(balance, 2000)
# balance=withdraw(balance, 500)
# balance=withdraw_night(balance, 500)



##가변인자'''''''''''''''''''''''''''''''''''''''''''''''''
def profile(name, age, lang1, lang2, lang3, lang4, lang5):
    print('이름:{0}\t나이:{1}\t'.format(name, age), end='') #end='' 띄어쓰기만 하고 줄 바꾸진 않음
    print(lang1, lang2,lang3,lang4,lang5)

profile('유재석', 20, 'python', 'Java', 'c','c++', 'c#')
profile('나영석', 25, 'Kotlin', 'Swift', '','', '')

def profile(name, age, *language):
    print('이름:{0}\t나이:{1}\t'.format(name, age), end='')
    for lang in language:
        print(lang, end='')
    print()

profile('유재석', 20, 'python', 'Java', 'c','c++', 'c#','Javascript')
profile('나영석', 25, 'Kotlin', 'Swift')


##지역변수와 전역변수'''''''''''''''''''''''''''''''''''''''''
gun=10

def checkpoint(soldiers): #경계근무
    gun=20
    gun=gun-soldiers
    print('[함수 내] 남은 총:{0}'.format(gun))

print('전체 총:{0}'.format(gun))
checkpoint(2) #2명이 경계 근무 나감
print('남은 총:{0}'.format(gun))

gun=10

def checkpoint(soldiers): #경계근무
    global gun #전역 공간에 있는 gun 사용
    gun=gun-soldiers
    print('[함수 내] 남은 총:{0}'.format(gun))

def checkpoint_ret(gun,soldiers):
    gun=gun-soldiers
    print('[함수 내] 남은 총:{0}'.format(gun))
    return gun

print('전체 총:{0}'.format(gun))
gun=checkpoint_ret(gun,2) #2명이 경계 근무 나감
print('남은 총:{0}'.format(gun))


##표준입출력, 출력포맷-----------------------------------------------------------------
print('Python', 'Java', sep=',',end='?')
print('무엇이 더 재미있을까요?')

import sys
print('Python','Java',file=sys.stdout)
print('Python','Java', file=sys.stderr)

#시험 성적
scores={'수학':0, '영어':50, '코딩':100}
for subject, score in scores.items():
    print(subject, score)
    print(subject.ljust(8),str(score).rjust(4), sep=':')

#은행 대기 순번표
#001,002,003,...
for num in range(1,21):
    print('대기번호:'+str(num).zfill(3))

answer=input('아무값이나 입력하세요:')
answer=10
print(type(answer))
print('입력하신 값은',answer,'입니다')
#강의노트에는 ,가 아니라 +로 연결되어 있는데, answer는 int, 나머지는 str이라서
# str(answer)로 쓰거나, +를 ,로 바꿔주면 알아서 str로 인식해서 출력해줌.


##파일 입출력'''''''''''''''''''''''''''''''''''''''''''''''''''''''''
score_file=open('score.txt','w',encoding='utf8')
print('수학:0',file=score_file)
print('영어:50',file=score_file)
score_file.close()

score_file=open('score.txt','a',encoding='utf8') #a는 add
score_file.write('과학:80')
score_file.write('\n코딩:100') #줄바꿔서 집어넣어
score_file.close()

score_file=open('score.txt','r',encoding='utf8') #r은 read
print(score_file.readline(),end='') #줄별로 읽기, 한?
print(score_file.readline(),end='')
print(score_file.readline())
print(score_file.readline())
score_file.close()

score_file=open('score.txt','r',encoding='utf8')
while True:
    line=score_file.readline()
    if not line:
        break
    print(line, end='')
score_file.close()

score_file=open('score.txt','r',encoding='utf8')
lines=score_file.readlines() #list 형태로 저장
for line in lines:
    print(line)
score_file.close()


##pickle''''''''''''''''''''''''''''''''''''''''''''''''''''
import pickle
profile_file=open('profile.pickle','wb') #저장 write, binary
profile={'이름': '박명수', '나이':30, '취미':['축구','골프','코딩']}
print(profile)
pickle.dump(profile, profile_file) #profile에 있는 정보를 file에 저장
profile_file.close()

profile_file=open('profile.pickle', 'rb') #불러오기 read, binary
profile=pickle.load(profile_file)
print(profile)
profile_file.close()


##with'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
import pickle
with open('profile.pickle', 'rb') as profile_file:
    print(pickled.load(profile_file))

with open('study.txt', 'w', encoding='utf8') as study_file:
    study_file.writhe('파이썬을 열심히 공부하고 있어요')

with open('study.txt', 'w', encoding='utf8') as study_file:
    print(study_file.read())


##클래스, _init_, 멤버변수''''''''''''''''''''''''''''''''''''''''''''''''''''''
class Student:
    def __init__(self,name,age,location):
        self.name=name
        self.age=age
        self.location=location

    def __str__(self):
        return f"Name:{self.name}, Age:{self.age}, Location:{self.location}"

# #학생들 정보를 한꺼번에 가져온다면 아래처럼 함수로도 만들 수 있긴 함.
# def student_info(name,age,location):
#     return "Name: {0},Age:{1},Location:{2}".format(name,age,location)

#학생 객체 생성?
# student1=Student('최유정',47,'서울')
# student2=Student('유정최',74,'메롱')
# student3=Student('정최유',77,'집')

# 학생 정보 출력
# print(student1)
# print(student2)
# print(student3)

# #class에서는 각 객체의 속성을 따로 뽑아낼 수 있음
# print(student1.name)
# print(student1.age)
# print(student1.location)

class Classroom:
    def __init__(self, *students_info):
        self.students=[]
        for info in students_info:
            self.add_student(*info)

    def add_student(self,name,age,location):
            student=Student(name,age,location)
            self.students.append(student)

    def list_students(self):
        for student in self.students:
            print(student)

#여러 학생 정보를 넣어 클래스룸 인스턴스를 생성합니다.
classroom=Classroom(('최유정',23,'남양주'),('김나연',23,'포항'),('문소연',23,'제주'))
#학생들의 목록을 출력합니다.
classroom.list_students()

#두 번째 클래스룸 인스턴스를 생성합니다.
classroom2=Classroom(('최정유',32,'마석'),('김연나',22,'포항항'),('문연소',13,'서귀포'))

#클래스룸2에 있는 학생들의 목록을 출력합니다.
classroom2.list_students()


##메소드, 상속''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
#부모 클래스
class Animal:
    def __init__(self,name,sound):
        self.name=name
        self.sound=sound

    def make_sound(self):
        print(f"{self.name} makes a {self.sound} sound.")

#자식 클래스
class Dog(Animal):
    def __init__(self,name,sound,breed):
        Animal.__init__(self,name,sound) #부모 클래스의 __init__ 직접호출
        self.breed=breed

    def info(self):
        print(f"{self.name} is a {self.breed} and it barks.")

#자식 클래스
class Cat(Animal):
    def __init__(self,name,sound,color):
        Animal.__init__(self,name,sound) #부모 클래스의 __init__ 직접호출
        self.color=color

    def info(self):
        print(f"{self.name} is a {self.color} cat and it meows.")

#객체 생성
dog=Dog('Buddy', 'bark', 'Golden Retriever')
cat=Cat('Whiskers','meow','black')

#메서드 호출
dog.make_sound() #Buddy makes a bark sound.
dog.info() #Buddy is a Goledn Retriever and it barks.

cat.make_sound() #Whiskers makes a meow sound.
cat.info() #whiskers is a black cat and it meows.


##예외처리------------------------------------------------------------------------------------
try:
    print('나누기 전용 계산기 입니다.')
    num1=int(input('첫번째 숫자를 입력하세요:'))
    num2=int(input('두번째 숫자를 입력하세요:'))
    print("{0}/{1}={2}".format(num1,num2,float(num1/num2))) #float을 int로 두기도?
except ValueError:
    print("에러! 잘못된 값을 입력하였습니다.")
except ZeroDivisionError as err:
    print(err)
except Exception as err:
    print('알 수 없는 에러가 발생하였습니다.')
    print(err)



###0922 화요일-----------------------------------------------------------------------------------
##모듈''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
import theater_module
theater_module.price(3) #3명이 영화 보러 갔을 때 가격
theater_module.price_morning(4)
theater_module.price_soldier(5)

#일반 가격
def price(people):
    print("{0}명 가격은 {1}원 입니다.".format(people, people*10000))

#조조 할인 가격
def price_morning(people):
    print("{0}명 조조 할인 가격은 {1}원 입니다.".format(people, people*6000))

#군인 할인 가격
def price_soldier(people):
    print("{0}명 가격은 {1}원 입니다.".format(people, people*4000))

#패키지'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
import travel.thailand
trip_to=travel.thailand.ThailandPackage()
trip_to.detail()

from travel.thailand import ThailandPackage
trip_to=ThailandPackage()
trip_to.detail()

from travel import vietnam
trip_to=vietnam.VietnamPackage()
trip_to.detail()

class ThailandPackage:
    def detail(self):
        print("[태국 패키지 3박 5일] 방콕, 파타야 여행(야시장 투어)")

if__name__=="__main__":
    print("Thailand 모듈을 직접 실행")
    print("이 문장은 모듈을 직접 실행할 때만 실행돼요")
    trip_to=ThailandPackage()
    trip_to.detail()
else:
    print("Thailand 외부에서 모듈 호출")


##pip: package install path''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
#내장함수 외장함수'''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''''
#외장함수: import 필요
#glob:경로내의 폴더 / 파일 목록 조회(윈도우 dir)
import glob
print(glob.glob("*.py")) #확장자가 py인 모든 파일

#os: 운영체제에서 제공하는 기본 기능
import os
print(os.getcwd()) #현재 디렉토리 표시 #cwd: current work directory

folder='sample_dir'

if os.path.exists(folder):
    print("이미 존재하는 폴더입니다.")
    os.rmdir(folder)
    print(folder, "폴더를 삭제하였습니다.")
else:
    os.makedirs(folder) #폴더 생성
    print(folder, "폴더를 생성하였습니다.")
print(os.listdir())

import time
print(time.localtime())
print(time.strftime("%Y-%m-%d %H:%M:%S"))

import datetime
print("오늘 날짜는", datetime.date.today())
today= datetime.date.today() #오늘 날짜 저장
td= datetime.timedelta(days=100) #100일 저장
print("우리가 만난지 100일은", today+td) #오늘부터 100일 후


##python 모듈, 패키지를 이용한 그래프 그리기------------------------------------------------
#그래프 그리기
import matplotlib.pyplot as plt

x=[1,2,3]
y=[3,1,4]
z=[3,2,3]
plt.plot(x,y)
plt.show()

#"""함수 그래프 그리기"""''''''''''''''''''''''''''''''''''''''''''''''''''
#""sin(x) 함수를 지정한 범위 [0,3pi]의...""

import numpy as np
import matplotlib.pyplot as plt

def func(x):
    return np.sin(x)

if __name__=="__main__":
    x=np.linspace(0,np.pi*3)
    plt.plot(x,func(x))
    plt.grid(True)
    plt.show()

#여러종류의 함수를 그리기'''''''''''''''''''''''''''''''''''''''''''''''''''''
#y=3x+2 그래프 그리기
#함수를 지정한 범위 [0,10]의 그래프

import numpy as np
import matplotlib.pyplot as plt

def func(x):
    return np.sin(x) #sin 그래프 그리기

if __name__=="__main__":
    x=np.linspace(0,10)
    y=3*x+2
    plt.plot(x,y)
    x=np.linspace(0,np.pi*3)
    plt.plot(x,func(x))
    plt.grid(True)
    plt.show()


#파일의 데이터로 그래프 그리기'''''''''''''''''''''''''''''''''''''''''''''''''
#input.csv로부터 데이터를 읽어들여서 그래프로 출력

import os

os.chdir(os.path.abspath(os.path.dirname(__file__)))

#소스코드의 실행 디렉토리와 데이터파일의 디렉토리가 일치하도록 조정

import matplotlib.pyplot as plt

x=[]
y=[]

with open("input.csv", "r") as f:
    for line in f.readlines():
        items=line.split(" ")
        x.append(float(items[0]))
        y.append(float(items[1]))

if __name__=="__main__":
    plt.scatter(x,y)
    plt.xlim(0,1)
    plt.ylim(-1.5,1.5)
    plt.grid(True)
    #plt.savefig("data_plot_1.png", bbox_inches="tight")
    plt.show()


#해석함수의 곡선 그리기''''''''''''''''''''''''''''''''''''''''''''''''''''''''
import numpy as np
import matplotlib.pyplot as plt

x=np.linspace(0,5)
f=lambda x: np.cos(x)*np.cosh(x)-1
plt.plot(x,f(x))
plt.show()

plt.grid()
plt.xlabel('x')
plt.ylabel('f(s)')
plt.title('Plot of cos(x)*cosh(x) -1')
plt.plot(x,f(x),color='b',linestyle='-.',linewidth='2.5')
plt.show()

#데이터를 다운로드해서 그래프 그리기
import numpy as np
import matplotlib.pyplot as plt

year, nspots, sd, n1, n2 = np.loadtxt(r'c:\Users\user\Desktop/SN_d_tot_V2.0.csv', delimiter=';', unpack=True)

plt.plot(year, nspots)
plt.show()

#마커 스타일
import matplotlib.pyplot as plt

x=[1,2,3]
y=[3,1,4]
z=[3,2,3]

plt.scatter(x,y,marker='s',c='b',edgecolors='r')
plt.plot(x,y,marker='s',markeredgecolor='g', markerfacecolor='y', label='c')
plt.plot(x,z,marker='s',ls='--',mec='k',mfc='w',label='z')


### 전산물리 0929==============================================================
##데이터를 다운로드해서 그래프 그리기

import numpy as np
import matplotlib.pyplot as plt

year, nspots, sd, n1, n2 = np.loadtxt('c:\Users\user\Desktop\SN_y_tot_V2.0.csv',delimiter=';',unpack=True)

plt.plot(year,nspots)
plt.show()

#눈금선, 축 및 플롯 제목 넣기
import numpy as np
import matplotlib.pyplot as plt

x=np.linspace(0,5)
f=lambda x: np.cos(x)*np.cosh(x)-1
plt.plot(x,f(x))
plt.show()

#-------------------------------------------------------------
plt.grid()
plt.xlabel('x')
plt.ylabel('y')
plt.title('Plot of cos(x)*cosh(x) -1')
plt.plot(x,f(x),color='b',linestyle=':',linewidth='2.5')

plt.show()


#scatter 그래프에서 마커 스타일
import matplotlib.pyplot as plt

x=[1,2,3]
y=[3,1,4]
plt.scatter(x,y,marker='s',c='b',edgecolors='y')
plt.show()

#
import matplotlib.pyplot as plt

x=[1,2,3]
y=[3,1,4]
z=[3,2,3]

#plt.scatter(x,y,marker='s',c='b',edgecolors='r')
plt.plot(x,y,marker='s',markeredgecolor='r',markerfacecolor='g', label='y')
plt.plot(x,z,marker='s', ls='--',mec='k',mfc='w',label='z')
plt.legend(loc='lower right')
plt.show()

##9월 서울 평균 기온
import matplotlib.pyplot as plt

date = []
temp = []

with open('OBS_ASOS_DD_20260929132052.csv', 'r') as f:
    f.readline()    # 첫 번째 줄(제목) 건너뛰기

    for line in f.readlines():
        items = line.split(',')

        date.append(items[2])
        temp.append(float(items[3]))

plt.plot(date, temp)
plt.grid(True)
plt.xlabel('Date')
plt.ylabel('Temperature')
plt.title('Seoul Average Temperature in September 2026')
plt.show()



###전산물리 1001=============================================================
##그래프 그리기2
#figure object------------------------------------------------
import numpy as np
import matplotlib.pyplot as plt

x=np.linspace(0,np.pi, 100)
fun1=lambda x: np.sin(x)
fun2=lambda x: np.cos(x)

plt.figure()
plt.plot(x,fun1(x),c='k',label='sin(x)')
plt.plot(x,fun2(x),c='k',ls='--',label='cos(x)')

plt.grid()
plt.xlabel('x')
plt.ylabel('sin(x) and cos(x)')
plt.title('trig functions')
plt.legend()

plt.figure()
plt.plot(fun1(x),fun2(x),c='k')
plt.grid()
plt.xlabel('sin(x)')
plt.ylabel('cos(x)')
plt.title('cos(x) vs sin(x) for x=0 to pi')

plt.show()


#histogram-------------------------------------------------------
import os
os.chdir(os.path.abspath(os.path.dirname(__file__)))

import numpy as np
import matplotlib.pyplot as plt

data=np.loadtxt("hist.csv")
n,bins,p=plt.hist(data,bins=40,color="k")
plt.xlim(0,12)
plt.title("Energy Spectrum")
plt.xlabel("Energy(keV)")
plt.ylabel("Intensity #")
plt.grid()
plt.show()

#2021 국가별 풍력발전 용량 순위 csv 직접 작성---------------------------
import os
os.chdir(os.path.abspath(os.path.dirname(__file__)))

import numpy as np
import matplotlib.pyplot as plt

data = np.loadtxt("2021GW.csv")

country = ["China", "USA", "Germany", "India", "Spain",
           "UK", "France", "Brazil", "Canada", "Italy"]

plt.bar(country, data, color="k")

plt.title("Wind Power Capacity by Country in 2021")
plt.xlabel("Country")
plt.ylabel("Capacity (GW)")
plt.grid()

plt.show()

#2021 국가별 풍력발전 용량 순위 가로막대 그래프--------------------------
import os
os.chdir(os.path.abspath(os.path.dirname(__file__)))

import numpy as np
import matplotlib.pyplot as plt

country = ['China', 'USA', 'Germany', 'India', 'Spain',
           'UK', 'France', 'Brazil', 'Canada', 'Italy']

power = [221.0, 96.4, 59.3, 35.0, 23.0,
         21.7, 15.3, 14.5, 12.8, 10.0]

plt.barh(country, power)

plt.gca().invert_yaxis()

plt.title("Wind Power Capacity in 2021")
plt.xlabel("Capacity (GW)")
plt.ylabel("Country")
plt.grid()

plt.show()

#2021 국가별 풍력발전 용량 순위 세로막대 그래프-----------------------------
import os
os.chdir(os.path.abspath(os.path.dirname(__file__)))

import numpy as np
import matplotlib.pyplot as plt

country = ['China', 'USA', 'Germany', 'India', 'Spain',
           'UK', 'France', 'Brazil', 'Canada', 'Italy']

power = [221.0, 96.4, 59.3, 35.0, 23.0,
         21.7, 15.3, 14.5, 12.8, 10.0]

plt.bar(country, power)

plt.title("Wind Power Capacity in 2021")
plt.xlabel("Country")
plt.ylabel("Capacity (GW)")
plt.grid()

plt.show()

#2차원 히스토그램--------------------------------------------------------------------
#libraries
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

#creat data
size=100000
df=pd.DataFrame({'x':np.random.normal(size=size),'y':np.random.normal(size=size)})
print(df.head())

#df에서 x와 y를 가져옵니다.
x=df['x']
y=df['y']

#2D 히스토그램을 axs[0,0]에 그리기
plt.hist2d(x,y,bins=(100,100), cmap=plt.cm.jet)
plt.title('2D Histogram')

plt.show()


#polar plot-------------------------------------------------------------------
import numpy as np
import matplotlib.pyplot as plt

theta = np.linspace(0,np.pi*1,100)

f=lambda th:np.sin(th)*np.cos(th)
plt.polar(theta, f(theta),c='k')
plt.title('Polar Plot of sin(x)*cos(x)')
plt.show()


##data fiting----------------------------------------------------------------------------
import os
os.chdir(os.path.abspath(os.path.dirname(__file__)))

import numpy as np
import matplotlib.pyplot as plt
x=[]
y=[]

with open('input.csv','r') as f:
    for line in f.readlines():
        _x,_y =[float(i) for i in line.split(" ")]
        x.append(_x)
        y.append(_y)
coefficients=np.polyfit(x,y,2) #2는 다항식의 차수를 의미(2차 다항식)
poly_eq=np.poly1d(coefficients) #다항식을 생성

#피팅된 함수에 따라 y값을 계산
y_fit=poly_eq(x)

#원래 데이터와 피팅된 함수를 그래프로 표현
plt.scatter(x,y,label='Original Data', color='blue') #원본 데이터(산점도)
plt.plot(x,y_fit,label='Fitted Polynomial',color='red') #피팅된 다항식

#그래프 꾸미기
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.title(f'Polynomial Fit (Degree: 2)\nEquation: {coefficients[0]:.2f}x^2 + {coefficients[1]:.2f}x + {coefficients[2]:.2f}') # :.2f 는 소수점 둘째자리까지만
plt.grid(True)

plt.show()

#
import os
os.chdir(os.path.abspath(os.path.dirname(__file__)))

import numpy as np
import matplotlib.pyplot as plt
x=[]
y=[]

with open('input.csv','r') as f:
    for line in f.readlines():
        _x,_y =[float(i) for i in line.split(" ")]
        x.append(_x)
        y.append(_y)

degs=[1,2,3,4,5,8,14,18] #fitting을 1,2,3,4,5,8,14,18차 함수로 한다.
new_x=np.linspace(0,1)
plt.figure(figsize=(8,10))
for idx, deg in enumerate(degs): #enumerate는 첫번째에 1차함수 피팅, 두번째에 2차 ... 를 해라
    #계수 연산
    coef=np.polyfit(x,y,deg)
    #연산한 계수를 함수로 만듦
    fit=np.poly1d(coef)
    #R^2값 계산
    sst=np.sum(np.power(y-np.average(y),2))
    sse=np.sum(np.power(y-fit(x),2))
    sqr=1-(sse/sst)
    print(f"====== DEG: {deg}, R^2:{sqr:.3f} ======")
    print(coef)

    #서브플롯 명령
    ax=plt.subplot(4,2,idx+1) # 4x2로 그래프를 나타내라
    ax.set_xlim(0,1)
    ax.set_ylim(-1,1)
    ax.text(0.05,-0.9,f"DEG: {deg}, $R^2$:{sqr:.3f}",fontsize=10)
    ax.plot(x,y,".k")
    ax.plot(new_x,fit(new_x), "--r",label="DEF: {}".format(deg))
plt.savefig("01_data_fitting.png", bbox_inches="tight")
plt.show()

#결정계수가 1에 가까울수록 피팅이 잘 된 것인데, 18차..? 흠...... 예측을 할 때 기본적인 모델을 가지고 함 3차함수 같은? 우리가 아는?? 핵심이 뭐지
#회귀분석.. 예측한 값이 원래 값과 비슷할수록 결정계수가 작아짐(당연)
#결정계수 구하기: ssr/sst
#18차 함수를 쓰더라도 피팅을 잘하는 게 중요한가?


###전산물리학 1006=========================================================================
##함수의 미분------------------------------------------------------------------------------
#도함수 구하기
import matplotlib.pyplot as plt
import numpy as np

def f(x):
    return 3*x**2+2*x+6

def g(func, x):
    y=[]
    h=0.01
    for _x in x:
        y.append((func(_x+h) - func(_x))/h)
    return np.array(y)

if __name__ == "__main__":
    x = np.linspace(0,10)
    ax1 = plt.subplot(2,1,1)
    ax1.set_title("Original function")
    ax1.set_xlim(0,10)
    ax1.set_ylim(0,400)
    ax1.axes.xaxis.set_ticklabels([]) #함수 두개가 위아래로 그려지는데 가로축을 맨 아래에만 표시
    ax1.plot(x,f(x))
    ax1.grid(True)
    ax2=plt.subplot(2,1,2)
    ax2.set_title("Differential function")
    ax2.set_xlim(0,10)
    ax2.set_ylim(0,200)
    ax2.plot(x,g(f,x))
    ax2.grid(True)
    plt.show()

#sin(x)의 도함수 구하기: 색깔, 점선, 범례 추가 수정 필요
import matplotlib.pyplot as plt
import numpy as np

def f(x):
    #return 3*x**2+2*x+6
    return np.sin(x) #sin(x) 함수를 미분하기

def g(func, x):
    y=[]
    h=0.01
    for _x in x:
        y.append((func(_x+h) - func(_x))/h)
    return np.array(y)

if __name__ == "__main__":
    x = np.linspace(0,30,500)
    ax1 = plt.subplot(1,1,1)
    ax1.set_title("Original function")
    ax1.set_xlim(0,30)
    ax1.set_ylim(-1,1)
    ax1.plot(x,f(x))
    ax1.grid(True)

    ax1.set_title("Differential function")
    ax1.set_xlim(0,30)
    ax1.set_ylim(-1,1)
    ax1.plot(x,g(f,x))
    ax1.grid(True)
    plt.show()

#교수님의 sin(x) 도함수
#도함수 구하기
import matplotlib.pyplot as plt
import numpy as np

def f(x):
    #return 3*x**2+2*x+6
    return np.sin(x) #sin(x) 함수를 미분하기

def g(func, x):
    y=[]
    h=0.01
    for _x in x:
        y.append((func(_x+h) - func(_x))/h)
    return np.array(y)

x=np.linspace(0,np.pi*10,500)
plt.plot(x,f(x),"k--",label="sin(x)")
y=g(f,x)
plt.plot(x,y,"r",label="Derivative of sin(x)")

plt.grid(True)
plt.legend()
plt.show()

##데이터의 미분---------------------------------------------------------------
#데이터를 불러오고 불러온 데이터를 미분하기
import os
os.chdir(os.path.abspath(os.path.dirname(__file__)))

import matplotlib.pyplot as plt
import numpy as np

x=[]
y=[]

with open("input.csv","r") as f:
    for line in f.readlines():
        _x,_y = [float(i) for i in line.split(" ")]
        x.append(_x)
        y.append(_y)

def g(x,y):
    new_x =[]
    new_y =[]
    for idx in range(len(x)-1):
        new_x.append((x[idx] + x[idx+1])/2)
        new_y.append((y[idx+1] - y[idx])/(x[idx+1] -x[idx]))
    return new_x, new_y

if __name__ == "__main__":
    fit = np.poly1d(np.polyfit(x,y,2))
    fit_x = np.linspace(0,1)
    fit_y = fit(fit_x)

    #그래프1: 원시데이터
    ax1 = plt.subplot(2,1,1)
    ax1.set_title("Original function")
    ax1.set_xlim(0,1)
    ax1.set_ylim(-2,2)
    ax1.axes.xaxis.set_ticklabels([])
    ax1.plot(fit_x,fit_y,"k--")
    ax1.scatter(x,y)
    ax1.grid(True)

    #그래프2: 미분한 데이터
    ax2 = plt.subplot(2,1,2)
    ax2.set_title("Differential function")
    ax2.set_xlim(0,1)
    ax2.set_ylim(-20,20)
    ax2.plot(fit_x[:-1],np.diff(fit_y)/(fit_x[1]-fit_x[0]),"k--")

    new_x, new_y = g(x,y) #g(x,y) 함수의 결과를 두 개의 변수로 저장
    ax2.scatter(new_x,new_y) #ax2.scatter에 두 변수를 튜플 형태로 전달

    ax2.grid(True)

    plt.show()


##함수의 적분---------------------------------------------------------------------------
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import trapezoid

h=0.01
min_x=1
max_x=5+h #5.01(h를 더한 값)으로 해주면 1부터 5까지의 값이 다 들어가서 적분. 그냥 5라고 하면 1부터 4.99까지임

def f(x):
    return 3*x**2+2*x+6

def int_f(func,x_min,x_max,h):
    output=0
    x=np.arange(x_min,x_max,h) #x_min과 x_max 사이를 h로 나눈다
    for idx in range(len(x)-1):
        output += (func(x[idx])+func(x[idx+1]))*h/2
    return output

if __name__ == "__main__":
    x=np.linspace(0,8)
    x_inf=np.arange(min_x,max_x,h)
    y_inf=f(x_inf)
    x_inf=np.concatenate(([x_inf[0]],x_inf,[x_inf[-1]])) #concatenate: 주변의 애들을 묶어? [x_inf[0]],x_inf,[x_inf[-1]] 이 사이 값을 묶어??
    y_inf=np.concatenate(([0],y_inf,[0]))

    plt.plot(x,f(x))
    plt.fill(x_inf,y_inf,"r",alpha=0.5)
    plt.text(0.1,55,f"TZ int: {int_f(f,min_x,max_x,h):.3f}")
    plt.text(0.1,65,f"SCIPY: {trapezoid(f(x_inf),x_inf,h):.3f}")
    plt.grid(True)
    plt.xlim(0,8)
    plt.ylim(0,200)
    plt.show()

import numpy as np

#1차원 배열 결합
arr1=np.array([1,2,3])
arr2=np.array([4,5,6])
result=np.concatenate((arr1,arr2))
print(result) #출력: [1 2 3 4 5 6]

#2차원 배열 결함
arr3=np.array([[1,2],[3,4]])
arr4=np.array([[5,6],[7,8]])
result_axis0=np.concatenate((arr3,arr4),axis=0)
result_axis1=np.concatenate((arr3,arr4),axis=1)
print(result_axis0)
#출력:
#[[1 2]
# [3 4]
# [5 6]
# [7 8]]

print(result_axis1)
#출력:
#[[1 2 5 6]
# [3 4 7 8]]


#사다리꼴 합을 이용한 연속함수 적분----------------------------------------------
#사다리꼴 합을 통한 적분식 모듈 만들기
def trap1(f,a,b,n=100):
    x=a #x를 구간 왼쪽 a로 설정
    h=(b-a)/n #간격 계산
    sm=0 #적분 합을 0으로 설정
    integral_values=[0] #초기 적분 값은 0으로 시작

    for i in range(n-1): #면적을 누적하여 합하기 위한 for loop
        ar = (f(x) + f(x+h))/2*h #현재 간격에서의 면적
        sm += ar #면적의 누적 합
        integral_values.append(sm) #누적된 적분 값을 리스트에 추가
        x += h #다음 간격으로 x를 진행

    return np.linspace(a,b,n), integral_values #적분 값을 변환

#사다리꼴 합을 통한 적분식 모듈 만들기
import matplotlib.pyplot as plt
import numpy as np

from Trap1 function import trap1

def f(t):
    return t*np.cos(t) #t*cos(t) 임..

#적분 결과를 y에 저장합니다.
t,y=trap1(f,0.,np.pi/2) #0에서 pi/2까지 코사인 적분

#t에 대한 f(t)와 적분 값을 함께 플로팅합니다.
plt.plot(t,y,label='Integral of f(t)')
plt.plot(t,f(t), label='f(t)',linestyle='--')
plt.xlabel('t')
plt.ylabel('Value')
plt.title('Plot of f(t) and its integral over time')
plt.legend()
plt.grid()
plt.show()


###전산물리학 1008=====================================================================
##python을 이용해서 테이블을 사용하지 않고 Gaussian 계산 결과를 확인----------------------
#Numpy의 trap 함수를 사용--------------------------------------
import numpy as np

from Trap1_function import trap2

stdnormdens = lambda z: 1 / np.sqrt(2*np.pi)*np.exp(-1/2*z**2)
a=-1.3
b=-0.3
p=trap2(stdnormdens,a,b)
print('probability={0:6.1f}%'.format(p*100))

import numpy as np

return np.linspace(a,b,n), integral_values #적분값을 반환

def trap2 (f,a,b,n=100):
    x=a #x를 구간 왼쪽 a로 설정
    h=(b-a)/n #간격 계산
    sm=0 #적분 합을 0으로 설정
    for i in range (n-1) :  #면적을 누적하여 합하기 위한 for loop
        ar = (f(x) + f(x+h))/2*h #현재 간격에서의 면적
        sm = sm+ar #면적 누적의 합
        x=x+h #다음 간격으로 x를 진행
    return sm #전체 면적 반환

#SCIPY의 stats 함수를 사용--------------------------------------------------
import scipy.stats

print(scipy.stats.norm(0,1).cdf(0.32))
#cdf: cumulative distribution function 누적 분포 함수
print(scipy.stats.norm(0,1).ppf(0.6255158367233201))
#ppf: percent point function cdf의 역함수
from scipy import stats

mu = 100
sigma = 10
a =75
b=95

f=stats.norm.pdf(b,mu,sigma)
print('normal density = {0:6.4f}'.format(f))

cp1=stats.norm.cdf(b,mu,sigma)
cp2=stats.norm.cdf(a,loc=mu,scale=sigma)
p=cp1-cp2
print('probability={0:5.1f}%'.format(p*100))


##적분2: 데이터의 피팅 후 적분------------------------------------------------------
import os

os.chdir(os.path.abspath(os.path.dirname(__file__)))

import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import curve_fit
from scipy.integrate import trapezoid

#데이터 읽어들이기
bins, count = [], []
with open("hist2.csv","r") as f:
    for line in f.readlines():
        _b, _c = [float(i) for i in line.split(",")]
        bins,append(_b)
        count.append(_c)

#모델 함수
def particle(x,a,b,c):
    return a*np.exp(-((x-b)**2)/(2*c**2)) #가우시안 함수
