from tkinter import *
from PIL import Image, ImageTk
from tkinter import messagebox
import random
import json




letters = list("abcdefghijklmnopqrstuvwxyz")
numbers = list("0123456789")
symbols = ["!", "@", "#", "$", "%", "^", "&", "*", "~"]



def generate_password():
    password_input_text.delete(0, END)
    password_list = (
        [random.choice(letters) for _ in range(4)]
        + [random.choice(numbers) for _ in range(2)]
        + [random.choice(symbols) for _ in range(2)]
    )

    random.shuffle(password_list)

    password = "".join(password_list)

    password_input_text.insert(0, password)


    

def save_password():
    website_name = website_name_input_text.get()
    email = email_input_text.get()
    password = password_input_text.get()

    new_data = {
        website_name : {
            "email":  email,
            "password": password
        }
    }

    if len(website_name) == 0 or len(email) == 0 or len(password) == 0:
        messagebox.showerror(title="Ops!!!!",message="You do not save, if empty field!!!")

    else:
        is_okay = messagebox.askokcancel(title="Check Info", message=f"Before Save Please Check All The Info: \n Platform Name: {website_name} \n Email: {email} \n Password: {password}")

        if is_okay :

            try:
                with open("data.json", "r") as data_file:
                    data = json.load(data_file)
                    
                    
            except FileNotFoundError:
                with open("data.json", "w") as data_file:
                    json.dump(new_data, data_file, indent=4)
            else:

                data.update(new_data)
                with open("data.json", "w") as data_file:
                    json.dump(data, data_file, indent=4)

            finally:
                website_name_input_text.delete(0, END)
                password_input_text.delete(0,END)
                

               
       
    

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(window, height=200, width=200)
logo = Image.open("password-manager.png")
logo = logo.resize((200, 200))
logoPath = ImageTk.PhotoImage(logo)
canvas.create_image(100, 100, image=logoPath)
canvas.grid(column=1,row=0)


website_name_text = Label(text="Website Name: ")
website_name_text.config(pady=5)
website_name_text.grid(column=0, row=1)

email_text = Label(text="Email: ")
email_text.config(pady=5)
email_text.grid(column=0, row=2)


password_text = Label(text="Password: ")
# password_text.config(pady=5)
password_text.grid(column=0, row=3)




website_name_input_text = Entry(width=35)
website_name_input_text.grid(column=1, row=1, columnspan=2)



email_input_text = Entry(width=35)
email_input_text.grid(column=1, row=2, columnspan=2)
email_input_text.insert(0,"test@gmail.com")



password_input_text = Entry(width=17)
password_input_text.grid(column=1, row=3)


generate_password_button = Button(text="Generate Password", width=17 , command=generate_password)
# generate_password_button.config(pady=5)
generate_password_button.grid(column=2, row=3)




add_button = Button(text="Add", width=35 , command=save_password)
# add_button.config(pady=5)
add_button.grid(row=4, column=1, columnspan=2)












window.mainloop()