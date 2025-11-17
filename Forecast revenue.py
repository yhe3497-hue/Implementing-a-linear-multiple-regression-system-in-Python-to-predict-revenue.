#數據分析
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import tkinter as tk
import seaborn as sns
import pandas as pd
from IPython.display import display #讓表格變較有quality
from tkinter import messagebox as msgbox
from tkinter import ttk
import sqlite3 as s
import csv
from sklearn.linear_model import LinearRegression
from sklearn.feature_selection import f_regression
from sklearn import metrics
def retri():
    global tree
    w_1=tk.Toplevel()
    w_1.title('擷取資料')
    w_1.geometry('400x400')
    b1=tk.Label(w_1, text='擷取資料',font='14').place(x=50,y=10)  
    tk.Button(w_1,text ='確定',width='20', command=re).place(x=150,y=10)
    tk.Label(w_1, text='建立複迴歸模型',font='14').place(x=50,y=50)
    tk.Button(w_1,text ='確定',width='20', command=re1).place(x=200,y=50)
    tree = ttk.Treeview(w_1, show='headings', columns=('廣告費', '產品價格', '銷售量'))
    tree.column('廣告費', anchor='center', width=80)
    tree.column('產品價格', anchor='center', width=80)
    tree.column('銷售量', anchor='center', width=80)
    tree.heading('廣告費', text='廣告費')
    tree.heading('產品價格', text='產品價格')
    tree.heading('銷售量', text='銷售量')
    tree.place(x=60,y=100)    
    w_1.mainloop()    
        
def re():
    global tree,x,y,x1,y1,z1
    with open('C:\\dddd.csv','r',encoding='utf-8') as rf:
        df=list(csv.reader(rf))
        print(df)
        x=[]
        y=[]
        for i in df:   
            x.append([float(i[0]),float(i[1])])   
            y.append(float(i[2]))

        x1=[]
        y1=[]
        z1=[]
        for p in df:
            x1.append(float(p[0]))   
            y1.append(float(p[1]))
            z1.append(float(p[2]))        
        tree.tag_configure('t1', background = 'yellow')
        tree.tag_configure('t2', background = 'lightgreen')
        k=0        
        for j in df:
            if k%2==0:
                tree.insert(parent='', index=k, iid=k, text='', values=(float(j[0]),float(j[1]),float(j[2])),tags = ['t1'])
            else:
                tree.insert(parent='', index=k, iid=k, text='', values=(float(j[0]),float(j[1]),float(j[2])),tags = ['t2'])
            k=k+1
            
def re1():
    global x,y,lm
    lm = LinearRegression()#建立一個複迴歸物件
    lm.fit(x, y)#擬合
    msgbox.showwarning("訊息", '複迴歸模型建立成功')


def pre_income():
    global y1,y2
    w_2=tk.Toplevel()
    w_2.title('預測銷售量資料')
    w_2.geometry('400x300')
    y1=tk.DoubleVar() 
    y2=tk.DoubleVar() 
    tk.Label(w_2, text='廣告費',font='14').place(x=10,y=10)  
    tk.Entry(w_2, width=10, textvariable=y1).place(x=90,y=12)
    tk.Label(w_2, text='產品價格',font='14').place(x=150,y=10)  
    tk.Entry(w_2, width=10, textvariable=y2).place(x=250,y=12)    
    tk.Button(w_2,text ='確定',width='30', command=set_r).place(x=20,y=50)
    w_2.mainloop()
def set_r():
    global y1,y2,lm
    yy1=y1.get()
    yy2=y2.get()
    a=lm.predict([[yy1,yy2]])    
    #b=round(a,2)
    print(a)
    print(type(a))
    b=round(a[0],2)
    #msgbox.showwarning("預測", '預測銷售量為'+str(a[0].round(2)))
    msgbox.showwarning("預測", '預測銷售量為'+str(b))

def vis():
    global x1,y1,z1
    w_3=tk.Toplevel()
    w_3.title('3D視覺化')
    w_3.geometry('600x600')
    fig = Figure(figsize=(8, 7), dpi=100)#dpi解析度
    ax = fig.add_subplot(111,projection='3d')
    plt.rcParams['font.family']='Microsoft JhengHei'#顯示中文
    plt.rcParams['axes.unicode_minus']=False#避免負數出現亂碼
    value = np.random.uniform(0, 12, 7)
    # 製作 color map
    color_map = plt.cm.get_cmap()

    # 設定ax為散佈圖，製作color bar
    map=ax.scatter(x1, y1, z1, c=value, cmap=color_map) #'Set1'
    fig.colorbar(map, ax = ax)    
    canvas = FigureCanvasTkAgg(fig, master=w_3)#提供了在tkinter嵌入Matplotlib圖形的方法
    canvas.draw()
    canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=1)#我不會，照抄
    w_3.mainloop()
def diff():
    global lm,x,y,pre_v
    pre_v=lm.predict(x)
    print(pre_v)
    w_4=tk.Toplevel()
    w_4.title('預測與實際視覺化')
    w_4.geometry('500x500')
    fig = Figure(figsize=(8, 7), dpi=100)#dpi解析度
    ax = fig.add_subplot(111)
    plt.rcParams['font.family']='Microsoft JhengHei'#顯示中文
    plt.rcParams['axes.unicode_minus']=False#避免負數出現亂碼
    xt=[i for i in range(1,len(pre_v)+1)]
    ax.plot(xt,pre_v,'r--x',label='預測值')
    ax.plot(xt,y,'b-o',label='實際值')
    ax.legend()
    canvas = FigureCanvasTkAgg(fig, master=w_4)#提供了在tkinter嵌入Matplotlib圖形的方法
    canvas.draw()
    canvas.get_tk_widget().pack(side=tk.TOP, fill=tk.BOTH, expand=1)#我不會，照抄
    w_4.mainloop()
  
def pre_val():
    global x,y,pre_v    
    print(y)
    print(pre_v)
    w_5=tk.Toplevel()
    w_5.title('評估呈現')
    w_5.geometry('500x400')
    MAE=metrics.mean_absolute_error(y, pre_v)#ndarray型態
    print(MAE)
    print(type(MAE))
    MAE=MAE.round(2)
    #a=(MAE[0])
    #print(a)
    #print(type(a))
    #MAE=round(MAE[0],2)
    MSE=metrics.mean_squared_error(y,pre_v)
    MSE=MSE.round(2)
    MRSE=metrics.mean_squared_error(y, pre_v)**0.5
    MRSE=MRSE.round(2)
    score=lm.score(x, y)#score是float型態
    score=round(score,2)
    tk.Label(w_5, text='平均絕對誤差:',font='14').place(x=10,y=10)  
    tk.Label(w_5, text=str(MAE),font='14').place(x=150,y=10)
    tk.Label(w_5, text='均方誤差',font='14').place(x=220,y=10)  
    tk.Label(w_5, text=str(MSE),font='14').place(x=320,y=10)
    #b2.place(x=320,y=10)
    tk.Label(w_5, text='均方根誤差',font='14').place(x=10,y=50)  
    tk.Label(w_5, text=str(MRSE),font='14').place(x=130,y=50)
    tk.Label(w_5, text='模型精準度',font='14').place(x=220,y=50)
    tk.Label(w_5, text=str(score),font='14').place(x=340,y=50)
    w_5.mainloop()




win = tk.Tk()
win.title('用線性複迴歸預測營收值')#要改
win.geometry('600x600')
win.config(bg='#CCFF99')#可以換顏色
menu1 = tk.Menu(win)#產生功能表    
win.config(menu=menu1)#綁定功能表
per_menu = tk.Menu(menu1,tearoff = False)  # 建立子選單，tearoff = False不要有虛線
menu1.add_cascade(label="資料處理",menu=per_menu)#設定子選單的名稱
per_menu.add_command(label="擷取資料與建立模型",command=retri)#增加子功能
pre_menu = tk.Menu(menu1,tearoff = False)  # 建立子選單
menu1.add_cascade(label="預測",menu=pre_menu) # 建立子選單
pre_menu.add_command(label="3D視覺化",command=vis) 
pre_menu.add_command(label="營收預測",command=pre_income)
pre_test = tk.Menu(menu1,tearoff = False)  # 建立子選單
menu1.add_cascade(label="評估",menu=pre_test) # 建立子選單
pre_test.add_command(label="預測與實際視覺化",command=diff) 
pre_test.add_command(label="評估呈現",command=pre_val)
win.mainloop()
win.mainloop()
