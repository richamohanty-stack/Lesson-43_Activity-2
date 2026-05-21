from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk 




root = Tk()
root.title("Denomination Counter")
root.configure(bg="#a0e4fb")
root.geometry("650x300")




upload = Image.open("app_img.png")
upload = upload.resize(300, 300)
image = ImageTk.PhotoImage(upload)

label= Label(root, image=image, bg="#a0e4fb")
label.place(x=180, y=20)

label1 = Label(
    root,
    text="Hey User! Welcome to the Denomination Counter App.",
    bg="#a0e4fb"
)
label1.place(relx=0.5, y=340, anchor=CENTER)




def msg():
    MsgBox = messagebox.showinfo(
        "Alert",        
        "Do you want to calculate the denomination count?"
)
    if MsgBox == "ok":
        topwin()




button1 = Button(
    root,
    text="Let's get started!",
    command=msg,
    bg="brown",
    fg="white"
)
button1.place(x=260, y=360)




def topwin() :
    top = Toplevel()
    top.title("Denominations Calculator")
    top.configure(bg="light grey")
    top.geometry("600x350+50+50")

    label = Label(top, text="Enter total amount", bg="light grey")
    entry = Entry(top)

    lbl = Label(
    top,
    text="Here are number of notes for each denomination",
    bg="#dba1ff"
    )

    l1 = Label(top, text="500", bg="#dba1ff")
    l2 = Label(top, text="200", bg="#dba1ff")
    l3 = Label(top, text="100", bg="#dba1ff")
    l4 = Label(top, text="50", bg="#dba1ff")
    l5 = Label(top, text="20", bg="#dba1ff")
    l6 = Label(top, text="10", bg="#dba1ff")

    t1 = Entry(top)
    t2 = Entry(top)
    t3 = Entry(top)
    t4 = Entry(top)
    t5 = Entry(top)
    t6 = Entry(top)



    def calculate():
        try:
            amount = int(entry.get())

            note500 = amount // 500
            amount %= 500

            note200 = amount // 200
            amount %= 200

            note100 = amount // 100
            amount %= 100

            note50 = amount // 50
            amount %= 50

            note20 = amount // 20
            amount %= 20

            note10 = amount // 10
            amount %= 10


            t1.delete(0, END)
            t2.delete(0, END)
            t3.delete(0, END)
            t4.delete(0, END)
            t5.delete(0, END)
            t6.delete(0, END)
            
            t1.insert(0, str(note500))
            t2.insert(0, str(note200))
            t3.insert(0, str(note100))
            t4.insert(0, str(note50))
            t5.insert(0, str(note20))
            t6.insert(0, str(note10))

        except ValueError:
            messagebox.showerror("Invalid input", "Please enter a valid integer amount.")

    button = Button(top, text="Calculate", command=calculate, bg="brown", fg="white")


    label.place(x=20, y=20)
    entry.place(x=150, y=20)
    lbl.place(x=20, y=60)
    l1.place(x=20, y=100)
    l2.place(x=120, y=100)
    l3.place(x=220, y=100)
    l4.place(x=320, y=100)
    l5.place(x=420, y=100)
    l6.place(x=520, y=100)

    button.place(x=250, y=140)
    t1.place(x=20, y=180)
    t2.place(x=120, y=180)
    t3.place(x=220, y=180)
    t4.place(x=320, y=180)
    t5.place(x=420, y=180)
    t6.place(x=520, y=180)

    top.mainloop()
root.mainloop()