from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
from traceback import print_tb

import pyperclip
import json
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u',
               'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P',
               'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

    password_letter = [choice(letters) for _ in range(randint(8, 10))]
    password_symbols = [choice(symbols) for _ in range(randint(2, 4))]
    password_numbers = [choice(numbers) for _ in range(randint(2, 4))]

    password_list = password_letter + password_symbols + password_numbers
    shuffle(password_list)

    password = "".join(password_list)

    pass_input.insert(0, password)
    pyperclip.copy(password)



# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():

    website = web_input.get()
    email = info_input.get()
    password = pass_input.get()
    new_data ={
        website:{
            "email" : email,
            "password" : password,

        }
    }

    if len(website) == 0 or len(password) ==0:
        messagebox.showinfo(title="Oops", message="Please make sure you haven't left any fields empty.")
    else:
        try:
            with open("data.json", "r") as data_file:
                #reading old data
                data = json.load(data_file)
        except FileNotFoundError:
            with open("data.json", "w") as data_file:
                json.dump(new_data, data_file, indent=4)
        else:
            #updateing old data with new data
            data.update(new_data)

            with open("data.json", "w")as data_file:
                #saving updated data
                json.dump(data, data_file, indent=4)

        finally:



                web_input.delete(0, END)
                pass_input.delete(0, END)
                info_input.delete(0, END)


#----------------find_password---------------#
def find_password():
    website = web_input.get()
    try:
        with open("data.json")as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showinfo(title="Error" , message="No Data File Found.")
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(title=website, message=f"Email: {email}\nPassword: {password}")
        else:
            messagebox.showinfo(title="Error", message=f"No detail {website} exists")


# ---------------------------- UI SETUP ------------------------------- #


window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(width=200, height=200)
lock_img = PhotoImage(file="logo.png")
canvas.create_image(100, 100, image=lock_img)
canvas.grid(row=0, column=1)

#label
web_label = Label(text="Website:")
web_label.grid(row=1, column=0)
info_label = Label(text="Email/Username:")
info_label.grid(row=2, column=0)
pass_label = Label(text="Password:")
pass_label.grid(row=3, column=0)

#Entry
web_input =Entry(width=21)
web_input.grid(row=1, column=1)
web_input.focus()
info_input = Entry(width=35)
info_input.grid(row=2, column=1, columnspan=2)
info_input.insert(0, "xyz@gmail.com")
pass_input = Entry(width=21)
pass_input.grid(row=3, column=1)

#Botton
search_btn = Button(text="Search",width=13, command=find_password)
search_btn.grid(row=1, column=2)

pass_btn = Button(text="Generate Password", command=generate_password)
pass_btn.grid(row=3, column=2)

add_btn = Button(text="Add", width=30, command=save)
add_btn.grid(row=4, column=1, columnspan=2)


















window.mainloop()