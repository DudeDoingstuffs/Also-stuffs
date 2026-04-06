# __Password Gen 1__
from tkinter import *
from random import randint,choice
import string
# -- INITIALIZING--
root = Tk()
password_min_length= 3
root.title("Password generator")
root.minsize (480,480)
root.geometry("720x480")
root.columnconfigure(2, weight=1) 
root.rowconfigure(0, weight=1)   
root.rowconfigure(5, weight=1)    
Title = Label(root,text="Please generate a random password :",fg='#545E8A' ,font=("City center",40))
Title.grid(row=0,column=2)
subTitle = Label(root,text="random password :",fg= '#545E8A',font=("City center",40))
subTitle.grid(row=2,column=2)
frame = Frame(root,bg= 'blue',relief=GROOVE,)
frame.grid(row=3,column=2)
#__FUNCTION__
def open_settings():
    global password_min_length
    setting_windows = Toplevel(root)
    password_min_length_bar = Scale(setting_windows,from_=3,to=6,orient=HORIZONTAL,length=123)
    password_min_length_bar.grid(row=6,column=2)
    password_min_length = password_min_length_bar.get()






def generate_password():
    global password_min_length


    password_max = 7
    my_chars = string.ascii_letters + string.digits + string.punctuation 
    password = "".join(choice(my_chars) for x in range(randint(password_min_length,password_max)))
    password_entry.delete(0,END)
    password_entry.insert(0,password)
     
def reset_password():
    password_entry.delete(0,END)
    password_entry.insert(0,"...")





menu_bar = Menu(root)
file_menu = Menu(menu_bar, tearoff=0) 
# tearoff=0 stops the menu from being "detached" into a separate window.
file_menu.add_command(label="New", command=generate_password)
file_menu.add_command(label="Reset", command=reset_password)
file_menu.add_separator() # Adds a nice line
file_menu.add_command(label="Exit", command=root.quit)
file_menu.add_command(label="Min password lenght:",command=open_settings)
menu_bar.add_cascade(label="File", menu=file_menu)
root.config(menu=menu_bar)

generate_password_button = Button(root,text="Generate",fg = '#545E8A',font=("City center", 40),command=generate_password)
password_entry = Entry(frame,font="Arial",fg='#545E8A',width=30,justify=CENTER)
password_entry.grid(row=0,column=0)
generate_password_button.grid(row=4,column=2,)
reset_password_button = Button(root,text= "reset password",fg='#545E8A',font=("City center", 40),command=reset_password)
reset_password_button.grid(row=5,column=2)

root.mainloop()