from tkinter import *
import qrcode
from tkinter import messagebox
from tkinter import filedialog
import re

# -----------------------------------------------------------------------------------------------------

QR = Tk()

QR.title("QR-Code Application")

QR.geometry('470x500+450+100')
# QR.geometry('470x500')

QR.resizable(False, False)
photo = PhotoImage(file='QRlogo.png')
l_image = Label(QR, image=photo , bg="lightblue")  
l_image.place(x=34, y=10, width=400, height=150)
QR.config(bg="lightblue")  
# QR.config(bg="#ADD8E6")  
# QR.config(bg="blue")  
# QR.config(bg="green")  

# ----------------------------------------------------------------------------------------------------

t1 = Label(QR, text="Name :", font=('Tajawal', 14))
t1.place(x=10, y=230)

E1 = Entry(QR, font=('Tajawal', 14))
E1.place(x=160, y=230)

# -------------------------------------------------------

t2 = Label(QR, text="Department :", font=('Tajawal', 14))
t2.place(x=10, y=270)

E2 = Entry(QR, font=('Tajawal', 14))
E2.place(x=160, y=270)

# -------------------------------------------------------

t3 = Label(QR, text="Level :", font=('Tajawal', 14))
t3.place(x=10, y=310)

E3 = Entry(QR, font=('Tajawal', 14))
E3.place(x=160, y=310)

# -------------------------------------------------------

t4 = Label(QR, text="ID :", font=('Tajawal', 14))
t4.place(x=10, y=350)

E4 = Entry(QR, font=('Tajawal', 14))
E4.place(x=160, y=350)
E4.bind('<FocusOut>', lambda e: validate_id_input())

# -------------------------------------------------------

t5 = Label(QR, text="Save file name :", font=('Tajawal', 14))
t5.place(x=10, y=390)

E_save = Entry(QR, font=('Tajawal', 16), width=15)
E_save.place(x=160, y=390)

# ------------------------------------------------------

path = Label(QR, text='Path :', font=('Tajawal', 14))
path.place(x=10, y=430)

E_save_wa = Entry(QR, font=('Tajawal', 14), width=15)
E_save_wa.place(x=160, y=430)


# -----------------------------------------------------(5)----------------------------------------------------
# Validation function to check if the input is a valid number
def validate_id_input():
    id_input = E4.get()
    if not id_input.isdigit():
        messagebox.showerror('Error', 'ID must be a number.')
        E4.delete(0, END)

# -------------------------------------------------------------------------------------------------------------

# Function to check if the name contains special characters
def has_special_characters(input_string):
    return bool(re.search(f'[^a-zA-Z0-9\s]', input_string))

# ------------------------------------------------------(6)---------------------------------------------------

def save_qr_code():
    namefile = E_save.get()
    nm = E1.get()
    de = E2.get()
    le = E3.get()
    id_input = E4.get()

    if not nm:
        messagebox.showerror('Error', 'Please fill the name.')
    
    elif has_special_characters(nm):
        messagebox.showerror('Error', 'Name contains special characters.')
        E1.delete(0, END)
    
    elif not de:
        messagebox.showerror('Error', 'Please fill the Department.')
    
    elif not le:
        messagebox.showerror('Error', 'Please fill the level.')
    
    elif not id_input or not id_input.isdigit():
        messagebox.showerror('Error', 'Please fill a valid ID.')
    
    elif not namefile:
        messagebox.showerror('Error', 'Please fill the file name.')
    
    else:
        info = qrcode.make(nm + " - " + de + " - " + le + " - " + id_input)
        info.save(namefile + '.png')
        messagebox.showinfo('Save', 'Save [' + namefile + ']')

# ---------------------------------------------------(7)------------------------------------------------------

def browse_folder():
    folder_selected = filedialog.askdirectory()
    if folder_selected:
        E_save_wa.delete(0, END)
        E_save_wa.insert(0, folder_selected + '/' + E_save.get())


# ----------------------------------------------------(8)-----------------------------------------------------

B_save = Button(QR, text="Save ✅", fg='white', bg='red', font=('Tajawal', 11), command=save_qr_code)
B_save.place(x=360, y=388)

B_path = Button(QR,text="Select Path", fg='white', bg='blue', font=('Tajawal', 11), command=browse_folder)
B_path.place(x=360, y=425)


QR.mainloop()


# # Keep the tkinter main loop running

# while True :
#     try :
#         QR.update()
#     except TclError :
#         break
