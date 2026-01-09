import tkinter as tk
from Calculating_baug import * 


def get_carat():
    
    length_value = float(length.get())
    breath_value = float(breath.get())

    carat_value = finding_carat(length_value, breath_value)
    Carat.config(text=f"Carat: {carat_value}")


window = tk.Tk()
window.title('Baugette_Size_Carat')
window.configure(bg="white")
# window.geometry("300x300")
window.minsize(300,300)
window.maxsize(300,300)

label_1 = tk.Label(window,text="Baugette Size Carats",font=('Courier New', 15,'bold'),bg="white",fg="Black")
label_1.pack()

length_label = tk.Label(window,text="Length",font=('Courier New', 15,'bold'),bg="white",fg="Black")
length_label.place(x=55, y=60)

length = tk.Entry(window,width=10,relief=tk.GROOVE,bg="#d2dae2",font=('Courier New',10,'bold'))
length.place(x=50,y=100)

x = tk.Label(window,text="X",font=('Courier New', 15,'bold'),bg="white",fg="Black")
x.place(x=155,y=100)


Width_label = tk.Label(window,text="Width",font=('Courier New', 15,'bold'),bg="white",fg="Black")
Width_label.place(x=205, y=60)

breath = tk.Entry(window,width=10,relief=tk.GROOVE,bg="#d2dae2",font=('Courier New',10,'bold'))
breath.place(x=200,y=100)

    
Carat = tk.Label(window,text="Carat:",font=('Courier New', 13,'bold'),relief=tk.FLAT,bg='black',fg="white")
Carat.place(x=100,y=200)

def clear_all():
    length.delete(0,tk.END)
    breath.delete(0,tk.END)
    Carat.config(text="Carat:")

button = tk.Button(window,text="Get Carat",font=('Courier New', 12,'bold'),relief=tk.RAISED,fg="black",borderwidth=5,command=get_carat,cursor='hand2')

clear_button = tk.Button(window,text="Clear",font=('Courier New', 12,'bold'),relief=tk.RAISED,fg="black",borderwidth=5,command=clear_all,cursor='hand2')

button.place(x=50,y=250)
clear_button.place(x=200,y=250)

tk.mainloop()

