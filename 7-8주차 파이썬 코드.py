###전산물리학 1013===========================================================
##시뮬레이션:미분방적식 풀이를 통한 물리학 모델 시뮬레이션
#오일러-뉴턴 방식을 통한 방정식 풀이
import numpy as np
import matplotlib.pyplot as plt

G=9.81
m=1
c=0.1

def terminal_velocity(t,v):
    dvdt=(m*G-c*(v**2))/m
    return dvdt

def euler(f,x0,xmax,y0,h):
    x=x0
    y=y0
    xsol=np.array([x])
    ysol=np.array([y])
    n=int((xmax-x0)/h)
    for i in range(n):
        y=y+h*f(x,y)
        x=x+h
        xsol=np.append(xsol,x)
        ysol=np.append(ysol,y)
    return xsol, ysol

h=[0.5,0.1,0.01]
x1,y1 = euler(terminal_velocity,0,5,0,h[0])
x2,y2 = euler(terminal_velocity,0,5,0,h[1])
x3,y3 = euler(terminal_velocity,0,5,0,h[2])

plt.plot(x1,y1,color='red',linestyle='dotted',label=r'h=0.5')
plt.plot(x2,y2,color='green',linestyle='--',label=r'h=0.1')
plt.plot(x3,y3,color='blue',linestyle='-',label=r'h=0.01')
plt.xlabel(r'$t$')
plt.ylabel(r'velocity')
plt.ylim([-0.5,12])
plt.title("Terminal Velocity")
plt.legend()
plt.show()

#일반적인 Euler 함수를 모듈로 만들어서 적용하기
def euler(f,y0,t0,tf,h):
    t=[]
    t.append(t0)
    y=[]
    y.append(y0)
    i=0
    while True:
        i=i+1
        t.append(t[i-1]+h)
        if t[i] >tf:
            t[i]=tf
            h=t[i]-t[i-1]
        y.append(y[i-1]+f(t[i-1],y[i-1])*h)
        if t[i] >= tf: break
    return t,y

import numpy as np
import matplotlib.pyplot as plt
from Euler_function import euler

def f(t,y):
    dy=-0.05*y+2.
    return dy

t0=0
tf=80
y0=0
h=10
t,y=euler(f,y0,t0,tf,h)

def fa(t):
    return 40*(1-np.exp(-0.05*t))

ta=np.linspace(t0,tf)

plt.scatter(t,y,c='k',marker='o',label='Euler Method')
plt.plot(ta,fa(ta),c='k',ls='--',label='True Solution')
plt.grid()
plt.title('Comparison of True solution and quadrature by Euler method')
plt.xlabel('$t$')
plt.ylabel('$y$')
plt.legend()
plt.show()


#
import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return 3*x-np.cos(x)

def df(x):
    return 3+np.sin(x)

def newton_method(x0,f,df):
    return x0 - (f(x0)/df(x0))*0.2

if __name__ == "__main__":
    x=np.linspace(0,1)
    solution_0=0.5
    solutions=[]
    for idx in range(11):
        solution_0=newton_method(solution_0,f,df)
        solutions.append(solution_0)
    plt.figure()
    plt.stem(solutions,np.cos(np.array(solutions)),linefmt="k--",markerfmt="ko",basefmt=" ",label=f"[{idx: 2d}] Newton method",)
    plt.plot(x, 3*x,label='$3x$')
    plt.plot(x,np.cos(x),label='$\cos x$')
    plt.xlim(0,1)
    plt.ylim(0,2.5)
    plt.grid(True)
    plt.legend()
    plt.savefig(f"newton_method_1.png",bbox_inches="tight")
    plt.show()


###전산물리 1015=============================================================================
##시뮬레이션: 연립 미분방정식 풀이를 통한 물리학 모델 시뮬레이션
#룽게-쿠타 함수를 통한 (연립) 미분 방정식 풀이-------------------------------------------------
#호인(Heun) 함수의 파이썬 코드 [모듈 만들기]--------------------------------------
import numpy as np

def heun (f, y0, t0, tf, h, ea=1.e-7):
    n=int((tf-t0)/h) #간격의 수 계산
    t=np.zeros(n) # t와 y에 빈 열(array) 생성
    y=np.zeros(n)

    y[0]=y0 #초기값 부여
    t[0]=t0 #초기값 부여

    for i in range(n): #열(array) 채우기
        t[i] = i*h
    if t[n-1] < tf: #고려해야할 간격이 남았는지 확인
        t=np.append(t,tf)
        y=np.append(y,0)
    for i in range(n):
        h=t[i+1] - t[i] #이번 간격에서의 h
        y1=y[i] + f(t[i], y[i]*h) #예측기 단계
        while True: #반복 loop
            fbar=(f(t[i],y[i])+f(t[i+1],y1))/2 #평균 기울기
            y2=y[i]+fbar*h #수정기 단계
            if abs((y1-y2)/y2)<ea:break #수렴 확인
            y1=y2 #아직 수렴 안되었으면 반복
        y[i+1]=y2 #수렴되었으면 y값 설정
    return t,y

#호인 방법으로 미분방정식 풀기
import numpy as np
import matplotlib.pyplot as plt
from Heun_function import heun

def f(t,y):
    dy=-0.05*y+2
    return dy

t0=0
tf=80
y0=0
h=10
t,y=heun(f,y0,t0,tf,h)

def fa(t):
    return 40*(1-np.exp(-0.05*t))

ta=np.linspace(t0,tf)

plt.scatter(t,y,c='b',marker='o',label='Heun Method')
plt.plot(ta,fa(ta),c='k',ls='--',label='True Solultion')
plt.grid()
plt.title('Comparison of True solution and quadrature by Heun method')
plt.xlabel('$t$')
plt.ylabel('$y$')
plt.legend()
plt.show()

#연립 미분방정식 풀기- (확장된) 오일러 방정식 이용 [모듈 만들기]-----------------------------------
import numpy as np

def eulerm(f,y0,t0,tf,h):
    n=len(y0) #방정식의 수
    m=int((tf-t0)/h)+1 #간격의 수
    t=np.zeros(m) #빈 열 (array)
    y=np.zeros((m,n)) #빈 2차원 열(array)
    y[0,:]=y0 #y에 할당된 초기조건 (y0) y[0,:]는 배열 y의 ....?? - 모든 열에 대한 맨 첫번째 행을 y0로 설정
    for i in range(1,m): #단계별 해에 대한 loop
        t[i]=t0+i*h #현재 간격 끝에서 t
        if t[i]>tf: #tf를 초과하는지 확인
            t[i]=tf #초과하면, t[i]를 tf로 설정
            h=t[i]-t[i-1] #이후 h를 조정
        y[i]=y[i-1,:]+f(t[i-1],y[i-1,:])*h #오일러 방식 ...?
    return t,y

#
import numpy as np
import matplotlib.pyplot as plt
from Euler_m_function import eulerm

def f(t,y):
    dy=np.zeros(2)
    dy[0]=-2*y[0]**2 + 2*y[0] + y[1] -1
    dy[1]=-y[0]-3*y[1]**2 + 2*y[1] + 2
    return dy

t0=0
tf=2
y0=np.array([2.,0.])
h=0.01
t,y=eulerm(f,y0,t0,tf,h)

plt.plot(t,y[:,0],c='k',label='x1')
plt.plot(t,y[:,1],c='k',ls='--',label='x2')
plt.grid()
plt.title('Modified Euler method to solve multi diff eqs')
plt.xlabel('$t$')
plt.ylabel('x1 and x2')
plt.legend()
plt.show()

#연립 미분 방정식의 물리 시스템에 적용------------------------------------------------------
import numpy as np
import matplotlib.pyplot as plt
from Euler_m_function import eulerm

g=9.801 #m/s^2
m=10 #kg
b=5 #N/[m s]
k1=1 #N/m
k2=1
x1eq=0
x2eq=0
v0=0 #m/s
x0=1 #m

def f(t,y):
    v=y[0]
    x=y[1]
    dy=np.zeros(2)
    dy[0]=1/m*(-b*v-k1*(x-x1eq))-k2*(x-x2eq)
    dy[1]=v
    return dy

t0=0
tf=20 #초
y0=np.array([v0,x0])
h=0.01 #초
t,y=eulerm(f,y0,t0,tf,h)

plt.plot(t,y[:,1],c='k',label='displacement [m]')
plt.plot(t,y[:,0],c='k',ls='--',label='velocity [m/s]')
plt.grid()
plt.title('Eulerm to solve the 2nd order diff eqs')
plt.xlabel('time[s]')
plt.ylabel('displacement & velocity')
plt.legend()
plt.show()


###전산물리학 1020=============================================================
##저항을 고려한 포물체 운동 시뮬레이션-------------------------------------------

import numpy as np
import matplotlib.pyplot as plt
from Euler_m_function import eulerm

g=9.801 #m/s^2
m=50/1000 #kg
cd=4.3e-4 #kg/m

def f(t,yy):
    vx=yy[2]
    vy=yy[3]
    dy=np.zeros(4)
    dy[0]=vx
    dy[1]=vy
    dy[2]=-cd*vx*np.sqrt(vx**2+vy**2)/2/m
    dy[3]=-g-cd*vy*np.sqrt(vx**2+vy**2)/2/m
    return dy

t0=0
tf=2.7 #sec
v0=67 #m/s
theta=9*np.pi/180 #radian
y0=10
yy0=np.array([0,y0,v0*np.cos(theta),v0*np.sin(theta)])
h=0.01
t,y=eulerm(f,yy0,t0,tf,h)
xp=y[:,0]

yp=np.tan(theta)*xp-g/2/v0**2/np.cos(theta)**2*xp**2+y0
plt.plot(y[:,0],y[:,1],c='k',label='drag')
plt.plot(xp,yp,c='k',ls='--',label='no drag')
plt.grid()
plt.title('2D trajectory')
plt.xlabel('range - m')
plt.ylabel('elevation - m')
plt.legend()
plt.show()


#로트카-볼테라 방정식------------------------------------------------
import numpy as np
import matplotlib.pyplot as plt

a=3
b=2
c=1
d=2

def lveq(t,y):
    dydt0=a*y[0]-b*y[0]*y[1]
    dydt1=-c*y[1]+d*y[0]*y[1]
    return np.array([dydt0,dydt1])

def RK4(f,h,t0,tmax,y0):
    n=int((tmax-t0)/h)
    t=t0
    y=y0
    m=len(y0)
    tsol=np.zeros(n+1)
    ysol=np.zeros([n+1,m])
    tsol[0]=t
    ysol[0,:]=y
    for i in range(n):
        k1=f(t,y)
        k2=f(t+0.5*h, y+0.5*h*k1)
        k3=f(t+0.5*h, y+0.5*h*k2)
        k4=f(t+h, y+h*k3)
        y=y+h*(k1+2*k2+ 2*k3 + k4)/6
        t=t+h
        tsol[i+1]=t
        ysol[i+1,:]=y
    return tsol,ysol

h=0.01
t0, tmax=0,20
y0=np.array([1.9,1.7])
t,y = RK4(lveq, h, t0, tmax, y0)
plt.plot(t,y[:,0],label=r'$x$'' (prey)')
plt.plot(t,y[:,1],label=r'$y$'' (predator)')
plt.xlabel(r'$t$')
plt.ylabel(r'$x,y$'' (population)')
plt.legend()
plt.title("Lotka-Volterra Equation")
plt.show()
