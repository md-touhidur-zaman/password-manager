from tkinter import *
from PIL import Image, ImageTk

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)

canvas = Canvas(window, height=200, width=200)
logo = Image.open("password-manager.png")
logo = logo.resize((200, 200))
logoPath = ImageTk.PhotoImage(logo)
canvas.create_image(100, 100, image=logoPath)
canvas.grid(column=1,row=0)


website_name_text = Label(text="Name: ")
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



password_input_text = Entry(width=17)
password_input_text.grid(column=1, row=3)


generate_password_button = Button(text="Generate Password", width=17)
# generate_password_button.config(pady=5)
generate_password_button.grid(column=2, row=3)




add_button = Button(text="Add", width=35)
# add_button.config(pady=5)
add_button.grid(row=4, column=1, columnspan=2)












window.mainloop()