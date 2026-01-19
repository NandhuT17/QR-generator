from tkinter import *
import tkinter as tk
import segno

window = tk.Tk()
window.title(string="QR Code Generator")
window.geometry("200x100")


def create():
    URL = url_input.get()
    FILENAME = filename_input.get()
    qr = segno.make_qr(URL)
    qr.save(
        f"{FILENAME}.png",
        scale = 10
    )

url_label = tk.Label(window,text="URL: ")
filename_label = tk.Label(window,text="File name: ")
url_input = tk.Entry()
filename_input = tk.Entry()


#Grid
url_label.grid(row=0,column=0)
filename_label.grid(row=1,column=0)
url_input.grid(row=0,column=1)
filename_input.grid(row=1,column=1)

create_button = tk.Button(window,text="Create",command=create)
create_button.grid(row=2,column=1,columnspan=1)




window.mainloop()