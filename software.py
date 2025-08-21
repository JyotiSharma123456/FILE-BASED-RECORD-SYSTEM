from tkinter import *
from tkinter import ttk, messagebox
import os


class File_App:
    def __init__(self,root):
        self.root=root
        self.root.title("File based Record System")
        self.root.geometry("1350x700+0+0")

        # ==== Variables ====
        self.s_id=StringVar()
        self.name=StringVar()
        self.course=StringVar()
        self.address=StringVar()
        self.city=StringVar()
        self.contact=StringVar()
        self.date=StringVar()
        self.degree=StringVar()
        self.proof=StringVar()
        self.payment=StringVar()

        # ==== Title ====
        title=Label(self.root,text="File based Record System", bd=10,relief=GROOVE, pady=10,
                    font=("times new roman",35,"bold")).pack(fill=X)

        # ==== Student Frame ====
        Student_Frame=Frame(self.root,bd=10,relief=GROOVE)
        Student_Frame.place(x=20,y=100,height=480)

        Label(Student_Frame,text="Student details",font=("times new roman",20,"bold")).grid(row=0,column=0,pady=20,sticky="w")

        # ID
        Label(Student_Frame,text="Student ID",font=("times new roman",20,"bold")).grid(row=1,column=0,pady=20,padx=20,sticky="w")
        Entry(Student_Frame,bd=7,textvariable=self.s_id,relief=GROOVE,width=22,font="arial 15 bold").grid(row=1,column=1,padx=20,pady=10)

        # Contact
        
        Label(Student_Frame,text="Student CONTACT",font=("times new roman",20,"bold")).grid(row=1,column=2,pady=20,padx=20)
        Entry(Student_Frame,bd=7,textvariable=self.contact,relief=GROOVE,width=22,font="arial 15 bold").grid(row=1,column=3,padx=20,pady=10)

        # Name
        Label(Student_Frame,text="Student Name",font=("times new roman",20,"bold")).grid(row=2,column=0,pady=20)
        Entry(Student_Frame,bd=7,textvariable=self.name,relief=GROOVE,width=22,font="arial 15 bold").grid(row=2,column=1,padx=20,pady=10)

        # Date
        Label(Student_Frame,text="DATE(dd/mm/yyyy)",font=("times new roman",20,"bold")).grid(row=2,column=2,pady=20)
        Entry(Student_Frame,bd=7,textvariable=self.date,relief=GROOVE,width=22,font="arial 15 bold").grid(row=2,column=3,padx=20,pady=10)

        # Course
        Label(Student_Frame,text="COURSE",font=("times new roman",20,"bold")).grid(row=3,column=0,pady=20)
        Entry(Student_Frame,bd=7,textvariable=self.course,relief=GROOVE,width=22,font="arial 15 bold").grid(row=3,column=1,padx=20,pady=10)

        # Address
        Label(Student_Frame,text="ADDRESS",font=("times new roman",20,"bold")).grid(row=4,column=0,pady=20)
        Entry(Student_Frame,bd=7,textvariable=self.address,relief=GROOVE,width=22,font="arial 15 bold").grid(row=4,column=1,padx=20,pady=10)

        # City
        Label(Student_Frame,text="CITY",font=("times new roman",20,"bold")).grid(row=5,column=0,pady=20,padx=20)
        Entry(Student_Frame,bd=7,textvariable=self.city,relief=GROOVE,width=22,font="arial 15 bold").grid(row=5,column=1,padx=20,pady=10)

        # Degree Combo
        Label(Student_Frame,text="SELECT DEGREE",font=("times new roman",20,"bold")).grid(row=3,column=2,pady=20)
        degreecombo=ttk.Combobox(Student_Frame,textvariable=self.degree,width=20,state="readonly",font="arial 15 bold")
        degreecombo['values']=("BSC","BCA","MTECH","BA","BTECH","BCOM")
        degreecombo.grid(row=3,column=3,padx=10,pady=20)

        # Proof Combo
        Label(Student_Frame,text="ID proof",font=("times new roman",20,"bold")).grid(row=4,column=2,pady=20)
        idcombo=ttk.Combobox(Student_Frame,textvariable=self.proof,width=20,state="readonly",font="arial 15 bold")
        idcombo['values']=("PAN card","ADHAR card","PRC","UNIQUE ID")
        idcombo.grid(row=4,column=3,padx=10,pady=20)

        # Payment Combo
        Label(Student_Frame,text="PAYMENT MODE",font=("times new roman",20,"bold")).grid(row=5,column=2,pady=20)
        paymentmodecombo=ttk.Combobox(Student_Frame,textvariable=self.payment,width=20,state="readonly",font="arial 15 bold")
        paymentmodecombo['values']=("gpay","phonepay","paytm","credit card","cash")
        paymentmodecombo.grid(row=5,column=3,padx=10,pady=20)

        # ==== Button Frame ====
        btnFrame=Frame(self.root,bd=10,relief=GROOVE)
        btnFrame.place(x=10,y=590)

        Button(btnFrame,text="Save",command=self.save_data,font="arial 15 bold",bd=7,width=15).grid(row=0,column=0,padx=10,pady=10)
        Button(btnFrame,text="Clear",command=self.clear_data,font="arial 15 bold",bd=7,width=15).grid(row=0,column=1,padx=10,pady=10)
        Button(btnFrame,text="Delete",command=self.delete_data,font="arial 15 bold",bd=7,width=15).grid(row=0,column=2,padx=10,pady=10)
        Button(btnFrame,text="Logout",command=self.logout,font="arial 15 bold",bd=7,width=15).grid(row=0,column=3,padx=10,pady=10)
        Button(btnFrame,text="Exit",command=self.root.quit,font="arial 15 bold",bd=7,width=15).grid(row=0,column=4,padx=10,pady=10)

        # ==== File Frame (List of saved records) ====
        File_Frame=Frame(self.root,bd=10,relief=GROOVE)
        File_Frame.place(x=1100,y=100,width=200,height=450)

        Label(File_Frame,text="ALL files",font="arial 20 bold",bd=5,relief=GROOVE).pack(side=TOP,fill=X)
        scroll_y=Scrollbar(File_Frame,orient=VERTICAL)
        self.file_list=Listbox(File_Frame,yscrollcommand=scroll_y.set)
        scroll_y.pack(side=RIGHT,fill=Y)
        scroll_y.config(command=self.file_list.yview)
        self.file_list.pack(fill=BOTH,expand=1)

        # Bind double click event to load data
        self.file_list.bind("<Double-1>", self.load_data)

        self.show_files()

    # ==== Save Data ====
    def save_data(self):
        if self.s_id.get()=="":
            messagebox.showerror("Error","Student ID is required!")
        else:
            if not os.path.exists("files"):
                os.makedirs("files")

            with open("files/"+str(self.s_id.get())+".txt","w") as f:
                f.write(
                    f"{self.s_id.get()},{self.name.get()},{self.course.get()},{self.address.get()},"
                    f"{self.city.get()},{self.contact.get()},{self.date.get()},{self.degree.get()},"
                    f"{self.proof.get()},{self.payment.get()}"
                )

            messagebox.showinfo("Success","Record has been saved!")
            self.show_files()

    # ==== Clear Data ====
    def clear_data(self):
        self.s_id.set("")
        self.name.set("")
        self.course.set("")
        self.address.set("")
        self.city.set("")
        self.contact.set("")
        self.date.set("")
        self.degree.set("")
        self.proof.set("")
        self.payment.set("")

    # ==== Delete Data ====
    def delete_data(self):
        if self.s_id.get()=="":
            messagebox.showerror("Error","Please enter Student ID to delete!")
        else:
            file_path="files/"+str(self.s_id.get())+".txt"
            if os.path.exists(file_path):
                os.remove(file_path)
                messagebox.showinfo("Deleted","Record has been deleted!")
                self.show_files()
                self.clear_data()
            else:
                messagebox.showerror("Error","Record not found!")
    def logfun(self):
        if self.user.get() == "jyoti" and self.password.get() == "123456":
            messagebox.showinfo("Success", f"Welcome {self.user.get()}!")

            # ---- Destroy login & open main app ----
            self.root.destroy()
            
            import software
            software.File_App()
    # ==== Show All Files ====
    def show_files(self):
        self.file_list.delete(0,END)
        if os.path.exists("files"):
            for file in os.listdir("files"):
                if file.endswith(".txt"):
                    self.file_list.insert(END,file)

    # ==== Load Data on Double Click ====
    def load_data(self,event):
        selected=self.file_list.get(ACTIVE)
        file_path="files/"+selected
        if os.path.exists(file_path):
            with open(file_path,"r") as f:
                data=f.read().split(",")
                if len(data)==10:
                    self.s_id.set(data[0])
                    self.name.set(data[1])
                    self.course.set(data[2])
                    self.address.set(data[3])
                    self.city.set(data[4])
                    self.contact.set(data[5])
                    self.date.set(data[6])
                    self.degree.set(data[7])
                    self.proof.set(data[8])
                    self.payment.set(data[9])

    # ==== Logout ====
    def logout(self):
        ans=messagebox.askyesno("Logout","Do you want to logout?")
        if ans:
            self.clear_data()
            import login
            
            

# ==== Main ====
root=Tk()
ob=File_App(root)
root.mainloop()
