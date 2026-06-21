from tkinter import * 
from tkinter import messagebox
from PIL import Image, ImageTk 

root = Tk()
root.title('Denomination Counter')
root.configure(bg='light blue')
root.geometry('650x400')

# Load and resize image
upload = Image.open("app_img.jpg")
upload = upload.resize((300, 300))
image = ImageTk.PhotoImage(upload)
label_img = Label(root, image=image, bg='light blue')
label_img.place(x=180, y=20)

labell = Label(root,text="Hey User Welcome to denomination Counter Application.", bg='light blue')
labell.place(relx=0.5, y=340, anchor=CENTER)

def msg():
    # Use askquestion to get a yes/no response 
    MsgBox = messagebox.askquestion("Alert", "Do you want to calculate the denomation count?")
    if MsgBox == 'yes':
        topwin()

button1 = Button(root, text="Let's get started!", command=msg, bg='brown', fg='white')
button1.place(x=260, y=360)

def topwin():
    top = Toplevel(root)
    top.title("Currency Deomation Counter")
    top.configure(bg='grey')
    top.geometry('600x400')

    # Defining the missing widgets 
    label = Label(top, text="Enter Amount:", bg='grey', fg='white')
    entry = Entry(top)
    lbl = Label(top, text="Denomation:", bg='grey', fg='white')
    l1, l2, l3 = Label(top, text="2000"), Label(top, text="500"), Label(top, text="100")

    t1, t2, t3 = Entry(top), Entry(top), Entry(top)

    def calculate():

        amount = int(entry.get())

        # Math logic

        note2000 = amount // 2000

        amount %= 2000

        note500 = amount // 500

        amount %= 500

        note100 = amount // 100

        # Display results

        t1.delete(0, END); t1.insert(0, note2000)

        t2.delete(0, END); t2.insert(0, note500)

        t3.delete(0, END); t3.insert(0, note100)

    btn = Button(top, text="Calculate", command=calculate)

    # Placing widgets (coordinates based on your original request)

    label.place(x=230, y=50)

    entry.place(x=200, y=80)

    btn.place(x=240, y=120)

    lbl.place(x=140, y=170)

    l1.place(x=180, y=200); t1.place(x=270, y=200)

    l2.place(x=180, y=230); t2.place(x=270, y=230)

    l3.place(x=180, y=260); t3.place(x=270, y=260)

root.mainloop()
    