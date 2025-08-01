# from tkinter import *
# from PIL import Image,ImageTk
#
# window=Tk()
#
# window.geometry("1280x700+0+0")
#
# window.resizable(False,False)
#
# original_image=Image.open("bg.jpg")
# resized_image=original_image.resize((1280,700),Image.Resampling.LANCZOS)
# backgroundImage=ImageTk.PhotoImage(file="bg.jpg")
#
# bgLabel=Label(window,image=backgroundImage)
# bgLabel.place(x=0,y=0)
#
# window.mainloop()





from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

def login():
    if usernameEntry.get()=='' or passwordEntry.get()=='':
        messagebox.showerror('Error','Fields cannot be empty')
    elif usernameEntry.get()=='Utkarsha' and passwordEntry.get()=='1234':
        messagebox.showinfo('Success','Welcome')
        window.destroy()
        import sms

    else:
        messagebox.showerror('Error',"Please enter correct credential")

def resize_background(event):
    # Resize the image to match the new window size
    new_width = event.width
    new_height = event.height
    resized = original_image.resize((new_width, new_height), Image.Resampling.LANCZOS)
    new_bg = ImageTk.PhotoImage(resized)

    # Update the label image
    bgLabel.config(image=new_bg)
    bgLabel.image = new_bg  # Prevent garbage collection

# Create window
window = Tk()
window.geometry("1280x700")
window.title("Login System of Student Management System")
window.minsize(800, 500)  # Optional: Minimum size limit
window.resizable(False,False)

# Load the original image
original_image = Image.open("bg.jpg")

# Create initial background
bgImage = ImageTk.PhotoImage(original_image.resize((1280, 700), Image.Resampling.LANCZOS))
bgLabel = Label(window, image=bgImage)
bgLabel.place(x=0, y=0, relwidth=1, relheight=1)

# Bind the resize event
window.bind("<Configure>", resize_background)

loginFrame=Frame(window)
loginFrame.place(x=400,y=150)

logoImage=PhotoImage(file='logo.png')

logoLabel=Label(loginFrame,image=logoImage,bg="white")
logoLabel.grid(row=0,column=0,columnspan=2,pady=10)
usernameImage=PhotoImage(file="user.png")
usernamelabel=Label(loginFrame,image=usernameImage,text="Username",compound=LEFT
                    ,font=("times new roman",16,"bold"),bg="white")

usernamelabel.grid(row=1,column=0,pady=10,padx=20)

usernameEntry=Entry(loginFrame,font=("times new roman",16),bd=3)
usernameEntry.grid(row=1,column=1,pady=10,padx=20)

passwordImage=PhotoImage(file="password.png")
passwordlabel=Label(loginFrame,image=passwordImage,text="Password",compound=LEFT
                    ,font=("times new roman",16,"bold"),bg="white")

passwordlabel.grid(row=2,column=0,pady=10,padx=20)

passwordEntry=Entry(loginFrame,font=("times new roman",16),bd=3)
passwordEntry.grid(row=2,column=1,pady=10,padx=20)

loginButton=Button(loginFrame,text="Login",font=("times new roman",14),width=15
                   ,fg='white',bg='cornflowerblue',activebackground='cornflowerblue',
                   activeforeground="white",cursor="hand2",command=login)
loginButton.grid(row=3,column=1,pady=10)



window.mainloop()
