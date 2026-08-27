from tkinter import *

window = Tk()

window.geometry("900x650")
window.title("SpinBox")
window.config(background="lightblue")

def spinbox_value():
    color = spinbox1.get()
    print(color)
def spinbox2_value():
    number = spinbox2.get()
    print(number)

spinbox1 = Spinbox(window,values=("red","blue","green","purple","orange"),command=spinbox_value)
spinbox1.place(x=100,y=100)

spinbox2 = Spinbox(window,from_= 1,to=10,increment=1,command=spinbox2_value)
spinbox2.place(x=300,y=100)





window.mainloop()