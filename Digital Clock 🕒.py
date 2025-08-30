
from tkinter import Label, Tk  
import time  

app = Tk()  
app.title("🕒 Digital Clock")  
app.geometry("800x500")  
app.resizable(False, False)  
app.configure(bg="white")  

clock_label = Label(app, bg="white", fg="blue", font=("Helvetica", 40), relief='flat')  
clock_label.place(x=300, y=200)

def update_time():
    current_time = time.strftime("%H:%M:%S")
    clock_label.config(text=current_time)
    clock_label.after(1000, update_time)

update_time()  
app.mainloop()
