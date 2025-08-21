from tkinter import *
from tkinter import messagebox

class Login:
    def __init__(self):
        self.root = Tk()
        self.root.title("File Based Record System")
        self.root.geometry("1350x700+0+0")

        self.user = StringVar()
        self.password = StringVar()

        # Frame for Login
        F1 = Frame(self.root, bd=10, relief=GROOVE)
        F1.place(x=500, y=150, width=500, height=350)

        title = Label(F1, text="Login System", font=("times new roman", 25, "bold"))
        title.grid(row=0, column=0, columnspan=2, pady=20)

        username = Label(F1, text="Username", font=("times new roman", 18, "bold"))
        username.grid(row=1, column=0, pady=10, padx=20, sticky="w")

        self.txtuser = Entry(F1, bd=7, relief=GROOVE, textvariable=self.user, width=20, font="arial 15 bold")
        self.txtuser.grid(row=1, column=1, padx=10)

        lblpass = Label(F1, text="Password", font=("times new roman", 18, "bold"))
        lblpass.grid(row=2, column=0, pady=10, padx=20, sticky="w")

        self.txtpass = Entry(F1, bd=7, relief=GROOVE, textvariable=self.password, width=20, font="arial 15 bold", show="*")
        self.txtpass.grid(row=2, column=1, padx=10)

        # Buttons neatly aligned
        btnlog = Button(F1, text="Login", font="arial 15 bold", bd=5, width=8, command=self.logfun)
        btnlog.grid(row=3, column=0, pady=20, padx=10)

        btnreset = Button(F1, text="Reset", font="arial 15 bold", bd=5, width=8, command=self.reset)
        btnreset.grid(row=3, column=1, pady=20, padx=10, sticky="w")

        btnexit = Button(F1, text="Exit", font="arial 15 bold", bd=5, width=8, command=self.exit_fun)
        btnexit.grid(row=3, column=1, pady=20, padx=10, sticky="e")

        self.root.mainloop()   # ✅ put mainloop at the very end

    def logfun(self):
        if self.user.get() == "jyoti" and self.password.get() == "123456":
            messagebox.showinfo("Info", f"Welcome {self.user.get()}! Login Successful ✅")
            self.root.destroy()   # close login window
            import software
            software.File_App(Tk())  # ✅ open software window (passing Tk root)
        else:
            messagebox.showerror("Error", "Invalid Username or Password ❌")

    def reset(self):
        self.user.set("")
        self.password.set("")

    def exit_fun(self):
        option = messagebox.askyesno("Exit", "Do you really want to exit?")
        if option:
            self.root.destroy()
            import login


# Run the Login window
if __name__ == "__main__":
    Login()
