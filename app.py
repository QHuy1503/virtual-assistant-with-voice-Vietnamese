from tkinter import *

# wrapper
window = Tk()
window.title("Virtual Assistant UI")
window.geometry("450x600+400+30")
window.resizable(False, False)
# floralwhite
window.configure(bg="#FCF6F6") 

# header - title
title_header = Label(window, text="Virtual Assistant", bg="#89AAE5", width=450, font=("Verdana", 15), fg="#FCF6F6")
title_header.pack(ipadx=10, ipady=10)


window.mainloop()