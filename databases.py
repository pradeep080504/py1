import tkinter as tk
from tkinter import messagebox
from LOP import insert_data

root = tk.Tk()            #daclaring the from
a=tk.StringVar()           # text box
b=tk.StringVar()
c=tk.IntVar()

def on_submit():
    if a.get()=="" or b.get()=="" or c.get()=="":
        messagebox.showerror("enter","place enter all the fleds.")
    else:
        insert_data(a.get(),b.get(),c.get())
        messagebox.showinfo("success","from submitted successfully")
        print(a.get())
        print(b.get())
        print(c.get())
def on_reset():
    a.set("")
    b.set("")
    c.set("")
root.geometry("500x400")  #slize of the from(h,w) 
root.title("Employe registration from")   #titla of the frome
registre_labell=tk.Label(root,text="register here!!1",height=3,width=40,bg="black",fg="red",font=("times new roman",15))
registre_labell.place(x=8,y=30)         #used for giving place
registre_label2=tk.Label(root,text="First Name:",height=2,width=25,bg="green",fg="red",font=("bold",10))
registre_label2.place(x=8,y=110)
registre_label3=tk.Label(root,text="Last Name:",height=2,width=25,bg="green",fg="red",font=("bold",10))
registre_label3.place(x=8,y=150)
registre_label4=tk.Label(root,text="age:",height=2,width=25,bg="green",fg="red",font=("bold",10))
registre_label4.place(x=8,y=190)
# using this for button 
go_button1=tk.Button(root,text="Sumbit",command=on_submit,height=2,width=15,bg="blue",fg="white",font=("bold",10))
go_button1.place(x=8,y=240)
go_button2=tk.Button(root,text="Reset",height=2,command=on_reset,width=15,bg="blue",fg="white",font=("bold",10))
go_button2.place(x=190,y=240)

# text single line entry-multi-line(do not use hight artribute while using line)
text_a=tk.Entry(root,textvar=a,width=20,font=("bold",15))
text_a.place(x=230,y=110)
text_b=tk.Entry(root,textvar=b,width=20,font=("bold",15))
text_b.place(x=230,y=150)
text_c=tk.Entry(root,textvar=c,width=20,font=("bold",15))
text_c.place(x=230,y=200)

root.mainloop()

