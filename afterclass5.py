from tkinter import *
window= Tk()
window.title("Password strength checker")
window.geometry("400x400")

frame = Frame(master = window, bg= "light blue", height= 200, width= 360)

lbl1= Label(text="Name", bg= "#3895D3", fg= "white", width= 12)
lbl2= Label(text="Email Address", bg= "#3895D3", fg= "white", width= 12)
lbl3= Label(text="Password", bg= "#3895D3", fg= "white", width= 12)

name_entry = Entry(frame)
email_entry = Entry(frame)
password_entry = Entry(frame, show="*")

def display():
    name= name_entry.get()
    password = password_entry.get()
    if len(password)<=5:
        message2= "\nweak password"
    elif len(password)>=6 and len(password)<8:
        message2= "\nMedium Password"
    elif len(password)>=8:
        message2= "\nVery Strong password"
    greet= "Hey "+ name
    message = "\nCongratulations for your new account"
    textbox.insert(END, greet)
    textbox.insert(END, message)
    textbox.insert(END, message2)

textbox= Text(bg= "white", fg="black")

btn= Button(text= "Create account", command=display, bg="light green")

frame.place(x=20, y=0)
lbl1.place(x=20, y=20)
name_entry.place(x=150, y=20)
lbl2.place(x=20, y=80)
email_entry.place(x=150, y=80)
lbl3.place(x=20, y=140)
password_entry.place(x=150, y=140)
btn.place(x=130, y=210)
textbox.place( y=250)

window.mainloop()
