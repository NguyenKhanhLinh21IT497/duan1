from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import random
import time
import datetime
import mysql.connector

class Register:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("1530x790+0+0")

        #===========biến================
        self.var_fname = StringVar()
        self.var_lname = StringVar()
        self.var_contact = StringVar()
        self.var_email = StringVar()
        self.var_pass = StringVar()
        self.var_comfpass = StringVar()
        self.var_check = StringVar()

        #==============hình nền=========
        self.bg = ImageTk.PhotoImage(file=r"D:\Face-reconition\img\bg3.jpg")
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

        #============khung chính===========
        frame = Frame(self.root, bg="white")
        frame.place(x=290, y=70, width=700, height=500)

        img1 = Image.open(r"D:\Face-reconition\img\register.png")
        img1 = img1.resize((100, 100), Image.LANCZOS)
        self.photoimage1 = ImageTk.PhotoImage(img1)
        lblimg1 = Label(image=self.photoimage1, bg="white", borderwidth=0)
        lblimg1.place(x=400, y=80, width=100, height=100)

        get_str = Label(frame, text="REGISTER HERE", font=("times new roman", 20, "bold"), fg="black", bg="white")
        get_str.place(x=270, y=45)

        #======nhãn và ô nhập========
        #======dòng 1
        fname = Label(frame, text="First name: ", font=("times new roman", 15, "bold"), bg="white")
        fname.place(x=65, y=140)

        self.fname_entry = ttk.Entry(frame, textvariable=self.var_fname, font=("times new roman", 15))
        self.fname_entry.place(x=70, y=170, width=250, height=30)

        l_name = Label(frame, text="Last name: ", font=("times new roman", 15, "bold"), bg="white", fg="black")
        l_name.place(x=370, y=140)

        self.txt_lname = ttk.Entry(frame, textvariable=self.var_lname, font=("times new roman", 15))
        self.txt_lname.place(x=370, y=170, width=250, height=30)

        #======dòng 2
        contact = Label(frame, text="Phone number: ", font=("times new roman", 15, "bold"), bg="white")
        contact.place(x=65, y=210)

        self.txt_contact = ttk.Entry(frame, textvariable=self.var_contact, font=("times new roman", 15))
        self.txt_contact.place(x=70, y=240, width=250, height=30)

        email = Label(frame, text="Email address: ", font=("times new roman", 15, "bold"), bg="white", fg="black")
        email.place(x=370, y=210)

        self.txt_email = ttk.Entry(frame, textvariable=self.var_email, font=("times new roman", 15))
        self.txt_email.place(x=370, y=240, width=250, height=30)

        #======dòng 3
        pswd = Label(frame, text="Password: ", font=("times new roman", 15, "bold"), bg="white")
        pswd.place(x=65, y=280)

        self.txt_pswd = ttk.Entry(frame, textvariable=self.var_pass, font=("times new roman", 15))
        self.txt_pswd.place(x=70, y=310, width=250, height=30)

        comfirm_pswd = Label(frame, text="Confirm Password: ", font=("times new roman", 15, "bold"), bg="white", fg="black")
        comfirm_pswd.place(x=370, y=280)

        self.txt_comfirm_pswd = ttk.Entry(frame, textvariable=self.var_comfpass, font=("times new roman", 15))
        self.txt_comfirm_pswd.place(x=370, y=310, width=250, height=30)

        #======nút kiểm tra====
        self.var_check = IntVar()
        checkbtn = Checkbutton(frame, variable=self.var_check, text="I agree to the terms & conditions", font=("times new roman", 15, "bold"), onvalue=1, offvalue=0, bg="white")
        checkbtn.place(x=65, y=350)

        #=====Nút đăng ký======
        register = Button(frame, command=self.register_data, text="Register", font=("times new roman", 15, "bold"), borderwidth=0, fg="white", bg="blue", activeforeground="white", activebackground="black")
        register.place(x=270, y=400, width=150, height=35)

        login = Button(frame, text="Login now", font=("times new roman", 15, "bold"), borderwidth=0, fg="white", bg="red", activeforeground="white", activebackground="black")
        login.place(x=270, y=440, width=150, height=35)

    #======== phương thức đăng ký ===========
    def register_data(self):
        if self.var_fname.get() == "" or self.var_email.get() == "":
                messagebox.showerror("Error", "All fields are required")
        elif self.var_pass.get() != self.var_comfpass.get():
                messagebox.showerror("Error", "Password & Confirm Password must be the same")
        elif self.var_check.get() == 0:
                messagebox.showerror("Error", "Please agree to our terms and conditions")
        else:
                conn=mysql.connector.connect(host="localhost",user="root",password="",database="face_recognition")
                my_cursor=conn.cursor()
                query=("select * from register where email=%s")
                value=(self.var_email.get(),)
                my_cursor.execute(query,value)
                row=my_cursor.fetchone()
                if row!=None:
                    messagebox.showerror("error","user already exist,please try another email")
                else:
                    my_cursor.execute("insert into register values(%s,%s,%s,%s,%s)",(
                                                                                            self.var_fname.get(),
                                                                                            self.var_lname.get(),
                                                                                            self.var_contact.get(), 
                                                                                            self.var_email.get(),
                                                                                            self.var_pass.get() 
                                                                                        ))
                conn.commit()
                conn.close()
                messagebox.showinfo("Success", "Registered successfully")    

if __name__ == "__main__":
    root = Tk()
    obj = Register(root)
    root.mainloop()
