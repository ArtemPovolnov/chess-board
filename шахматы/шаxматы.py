import tkinter as tk
freeunitb=[]
unitfield = tk.Tk()
unitfield.title('шахматы')
t=str(8*44+200)+'x'+str(8*43)
unitfield.geometry(t)
ubutton_frame = tk.Frame(unitfield)
ubutton_frame.pack()
ubuttons = []
step=0
sh_w = tk.PhotoImage(file='pawn_w.png')
sh_b = tk.PhotoImage(file='pawn_b.png')
k_w = tk.PhotoImage(file='king_w.png')
k_b = tk.PhotoImage(file='king_b.png')
q_w = tk.PhotoImage(file='quin_w.png')
q_b = tk.PhotoImage(file='quin_b.png')
b_w = tk.PhotoImage(file='bishop_w.png')
b_b = tk.PhotoImage(file='bishop_b.png')
h_w = tk.PhotoImage(file='horse_w.png')
h_b = tk.PhotoImage(file='horse_b.png')
r_w = tk.PhotoImage(file='rook_w.png')
r_b = tk.PhotoImage(file='rook_b.png')
empty=tk.PhotoImage(file='empty.png')
pieces=[sh_w,k_w,q_w,b_w,h_w,r_w,sh_b,k_b,q_b,b_b,h_b,r_b]
def no():
    None
def move_inf_installer(t):
    return lambda: move_inf(t)
def move_installer(t,x,y):
    return lambda: move(t,x,y)
def move_option_installer(t,x,y,X,Y):
    return lambda: move_option(t,x,y,X,Y)
def res():
    for i in range(8):
        for j in range(8):
            ubuttons[i][j].config(image=textf[i][j],command=move_installer(textf[i][j],i,j),bg='#dddddd')
            if (i+j)%2==1:
                ubuttons[i][j].config(bg='#777777')

def move(t,x,y):
    ubuttons[x][y].config(bg='yellow')
    for i in range(8):
        for j in range(8):
            ubuttons[i][j].config(command=move_option_installer(t,i,j,x,y))
def move_inf(t):
    for i in range(9):
        for j in range(9):
            ubuttons[i][j].config(command=move_option_installer(t,i,j,8,8))
def move_option(t,x,y,X,Y):
    textf[X][Y]=empty
    textf[x][y]=t
    res()
textf=[]
for i in range(9):
    row = []
    trow=[]
    for j in range(9):
        ubutton = tk.Button(unitfield, width=36, height=36)
        freeunitb.append(ubutton)
        if j<8 and i<8:
            ubutton.place(x=j*42+90, y=i*42)
            if i==6:
                ubutton.config(image=sh_w, command=move_installer(sh_w,i,j),fg='white',text=t)
                freeunitb.remove(ubutton)
                trow.append(sh_w)
            elif i==7 and j==4:
                ubutton.config(image=k_w,command=move_installer(k_w,i,j),fg='black',text=t)
                freeunitb.remove(ubutton)
                trow.append(k_w)
            elif i==7 and j==3:
                ubutton.config(image=q_w,command=move_installer(q_w,i,j),fg='black',text=t)
                freeunitb.remove(ubutton)
                trow.append(q_w)
            elif i==7 and (j==2 or j==5):
                ubutton.config(image=b_w,command=move_installer(b_w,i,j),fg='black',text=t)
                freeunitb.remove(ubutton)
                trow.append(b_w)
            elif i==7 and (j==1 or j==6):
                ubutton.config(image=h_w,command=move_installer(h_w,i,j),fg='black',text=t)
                freeunitb.remove(ubutton)
                trow.append(h_w)
            elif i==7 and (j==7 or j==0):
                ubutton.config(image=r_w,command=move_installer(r_w,i,j),fg='black',text=t)
                freeunitb.remove(ubutton)
                trow.append(r_w)
                
            elif i==1:
                ubutton.config(image=sh_b,command=move_installer(sh_b,i,j),fg='black',text=t)
                freeunitb.remove(ubutton)
                trow.append(sh_b)
            elif i==0 and j==4:
                ubutton.config(image=k_b,command=move_installer(k_b,i,j),fg='black',text=t)
                freeunitb.remove(ubutton)
                trow.append(k_b)
            elif i==0 and j==3:
                ubutton.config(image=q_b,command=move_installer(q_b,i,j),fg='black',text=t)
                freeunitb.remove(ubutton)
                trow.append(q_b)
            elif i==0 and (j==2 or j==5):
                ubutton.config(image=b_b,command=move_installer(b_b,i,j),fg='black',text=t)
                freeunitb.remove(ubutton)
                trow.append(b_b)
            elif i==0 and (j==1 or j==6):
                ubutton.config(image=h_b,command=move_installer(h_b,i,j),fg='black',text=t)
                freeunitb.remove(ubutton)
                trow.append(h_b)
            elif i==0 and (j==0 or j==7):
                ubutton.config(image=r_b,command=move_installer(r_b,i,j),fg='black',text=t)
                freeunitb.remove(ubutton)
                trow.append(r_b)
            else:
                ubutton.config(image=empty)
                trow.append(empty)
        else: trow.append(empty)
        row.append(ubutton)
    for i in range(len(pieces)):
        button = tk.Button(unitfield, width=36, height=36,image=pieces[i],command=move_inf_installer(pieces[i]))
        button.place(x=10+(42*8+120)*(i//6), y=10+46*i-(46*6)*(i//6))
    ubuttons.append(row)
    textf.append(trow)
res()
unitfield.mainloop()
