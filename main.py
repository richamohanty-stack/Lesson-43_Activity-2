from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title("Denomination Counter")
root.configure(bg="#a0e4fb")
root.geometry("700x550")

# ---------------- IMAGE ----------------
upload = Image.open("app_img.png")
upload = upload.resize((250, 250))
image = ImageTk.PhotoImage(upload)

img_label = Label(root, image=image, bg="#a0e4fb")
img_label.pack(pady=20)

# ---------------- WELCOME TEXT ----------------
label1 = Label(
    root,
    text="Hey User! Welcome to the Denomination Counter App.",
    bg="#a0e4fb",
    font=("Arial", 14, "bold")
)
label1.pack(pady=10)

# ---------------- FUNCTION ----------------
def msg():
    MsgBox = messagebox.showinfo(
        "Alert",
        "Do you want to calculate the denomination count?"
    )

    if MsgBox == "ok":
        topwin()

# ---------------- BUTTON ----------------
button1 = Button(
    root,
    text="Let's get started!",
    command=msg,
    bg="brown",
    fg="white",
    font=("Arial", 12, "bold"),
    padx=15,
    pady=8
)
button1.pack(pady=20)

# ---------------- TOP WINDOW ----------------
def topwin():

    top = Toplevel()
    top.title("Denomination Calculator")
    top.configure(bg="lightgrey")
    top.geometry("600x500")

    # ---------- Heading ----------
    heading = Label(
        top,
        text="Denomination Calculator",
        bg="lightgrey",
        font=("Arial", 18, "bold")
    )
    heading.pack(pady=20)

    # ---------- Amount Frame ----------
    amount_frame = Frame(top, bg="lightgrey")
    amount_frame.pack(pady=15)

    label = Label(
        amount_frame,
        text="Enter Total Amount :",
        bg="lightgrey",
        font=("Arial", 12)
    )
    label.pack(side=LEFT, padx=10)

    entry = Entry(amount_frame, font=("Arial", 12), width=20)
    entry.pack(side=LEFT, padx=10)

    # ---------- Result Heading ----------
    lbl = Label(
        top,
        text="Number of Notes for Each Denomination",
        bg="#dba1ff",
        font=("Arial", 12, "bold"),
        padx=20,
        pady=10
    )
    lbl.pack(pady=20)

    # ---------- Notes Frame ----------
    notes_frame = Frame(top, bg="lightgrey")
    notes_frame.pack(pady=10)

    denominations = [500, 200, 100, 50, 20, 10]
    entries = []

    for i, note in enumerate(denominations):

        note_label = Label(
            notes_frame,
            text=f"{note}",
            bg="lightgrey",
            font=("Arial", 12),
            width=8,
            anchor="w"
        )
        note_label.grid(row=i, column=0, pady=10, padx=20)

        note_entry = Entry(
            notes_frame,
            width=25,
            font=("Arial", 12)
        )
        note_entry.grid(row=i, column=1, pady=10, padx=20)

        entries.append(note_entry)

    # ---------- CALCULATE FUNCTION ----------
    def calculate():

        try:
            amount = int(entry.get())

            notes = []

            for note in denominations:
                count = amount // note
                amount %= note
                notes.append(count)

            # Clear old values
            for box in entries:
                box.delete(0, END)

            # Insert values
            for i in range(len(notes)):
                entries[i].insert(0, str(notes[i]))

        except ValueError:
            messagebox.showerror(
                "Invalid Input",
                "Please enter a valid number."
            )

    # ---------- BUTTON ----------
    button = Button(
        top,
        text="Calculate",
        command=calculate,
        bg="brown",
        fg="white",
        font=("Arial", 12, "bold"),
        padx=15,
        pady=8
    )
    button.pack(pady=25)

root.mainloop()