import os
from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
from tkinter import messagebox
import random
import mysql.connector
from attendance import Attendance
from face_recognition import Face_Recognition
from main import Face_Recognition_System
from time import strftime
from datetime import datetime

from student import Student
from train import Train

def main():
    win=Tk()
    app=Login_Window(win)
    win.mainloop()

class Login_Window:
    def __init__(self, root):
        self.root = root
        self.root.title("Login")
        self.root.geometry("1530x790+0+0")

        self.bg = ImageTk.PhotoImage(file=r"D:\Face-reconition\img\loginBg1.jpg")
        lbl_bg = Label(self.root, image=self.bg)
        lbl_bg.place(x=0, y=0, relwidth=1, relheight=1)

        frame = Frame(self.root, bg="white")
        frame.place(x=480, y=60, width=400, height=500)

        img1 = Image.open(r"D:\Face-reconition\img\log1.png")
        img1 = img1.resize((100, 100), Image.LANCZOS)
        self.photoimage1 = ImageTk.PhotoImage(img1)
        lblimg1 = Label(image=self.photoimage1, bg="white", borderwidth=0)
        lblimg1.place(x=640, y=70, width=90, height=100)

        get_str = Label(frame, text="Get Started", font=("times new roman", 20, "bold"), fg="black", bg="white")
        get_str.place(x=125, y=110)

        # Label
        username = Label(frame, text="Username", font=("times new roman", 15, "bold"), fg="black", bg="white")
        username.place(x=90, y=175)

        self.txtuser = ttk.Entry(frame, font=("times new roman", 15, "bold"))
        self.txtuser.place(x=50, y=210, width=300)

        password = Label(frame, text="Password", font=("times new roman", 15, "bold"), fg="black", bg="white")
        password.place(x=100, y=250)

        self.txtpass = ttk.Entry(frame, font=("times new roman", 15, "bold"), show="*")
        self.txtpass.place(x=50, y=288, width=300)

        # ====icon images====
        img2 = Image.open(r"D:\Face-reconition\img\user.png")
        img2 = img2.resize((25, 25), Image.LANCZOS)
        self.photoimage2 = ImageTk.PhotoImage(img2)
        lblimg2 = Label(image=self.photoimage2, bg="white", borderwidth=0)
        lblimg2.place(x=535, y=235, width=28, height=28)

        img3 = Image.open(r"D:\Face-reconition\img\pass.png")
        img3 = img3.resize((25, 25), Image.LANCZOS)
        self.photoimage3 = ImageTk.PhotoImage(img3)
        lblimg3 = Label(image=self.photoimage3, bg="white", borderwidth=0)
        lblimg3.place(x=535, y=310, width=28, height=28)

        # ===========login button=============
        loginbtn = Button(frame, command=self.login, text="Login", font=("times new roman", 15, "bold"), bd=3, relief=RIDGE, fg="white", bg="blue", activeforeground="white", activebackground="red")
        loginbtn.place(x=120, y=340, width=150, height=35)

        # ======forgetpass button
        forgetbtn = Button(frame, text="Forget Password", command=self.forgot_password_window, font=("times new roman", 15, "bold"), bd=3, relief=RIDGE, fg="white", bg="red", activeforeground="white", activebackground="black")
        forgetbtn.place(x=120, y=380, width=150, height=35)

        # ==========register button============
        registerbtn = Button(frame, text="Register", command=self.register_window, font=("times new roman", 15, "bold"), borderwidth=0, fg="white", bg="green", activeforeground="white", activebackground="black")
        registerbtn.place(x=120, y=420, width=150,height=35)

    def register_window(self):
        self.new_window=Toplevel(self.root)
        self.app=Register(self.new_window) 
    # def login_window(self):
    #     self.new_window=Toplevel(self.root)
    #     self.app=Face_Recognition_System(self.new_window) 

    def login(self):
        if self.txtuser.get() == "" or self.txtpass.get() == "":
            messagebox.showerror("Error", "All fields are required")
        elif self.txtuser.get() == "admin" and self.txtpass.get() == "admin":
            messagebox.showinfo("Success", "Welcome ")
        else:
            conn=mysql.connector.connect(host="localhost",user="root",password="",database="face_recognition")
            my_cursor=conn.cursor()
            my_cursor.execute("select * from register where email=%s and password=%s",(
                                                                                    self.txtuser.get(),
                                                                                    self.txtpass.get()
                                                                                     ))
            row=my_cursor.fetchone()
            if row==None:
                messagebox.showerror("Error","Invaild username & password")
            else:
                self.new_window=Toplevel(self.root)
                self.app=Face_Recognition_System(self.new_window)
                
            conn.commit()
            self.clear()
            conn.close()
            
        

    def clear(self):
        self.txtuser.set("")
        self.txtpass.set("")

    def register(self):
        messagebox.showinfo("Register", "Register window is under construction")

    def forgot_password_window(self):
        messagebox.showinfo("Forgot Password", "Forgot password window is under construction")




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

        login = Button(frame,command=self.return_login, text="Login now", font=("times new roman", 15, "bold"), borderwidth=0, fg="white", bg="red", activeforeground="white", activebackground="black")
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
    def return_login(self):
        self.root.destroy()

class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

    # image 1
        img = Image.open(r"img\OIP3.jpg")
        img = img.resize((425, 200), Image.LANCZOS) 
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=425, height=200)

    # image 2
        img1 = Image.open(r"img\OIP.jpg")
        img1 = img1.resize((425, 200), Image.LANCZOS) 
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=425, y=0, width=425, height=200)

    # image 3
        img2 = Image.open(r"img\OIP2.jpg")
        img2 = img2.resize((425, 200), Image.LANCZOS) 
        self.photoimg2 = ImageTk.PhotoImage(img2)

        f_lbl = Label(self.root, image=self.photoimg2)
        f_lbl.place(x=850, y=0, width=425, height=200)

        # # image bg
        # img3 = Image.open(r"img\bg-img.jpg")
        # img3 = img3.resize((1300,450), Image.LANCZOS) 
        # self.photoimg3 = ImageTk.PhotoImage(img3)
        # self.bg_img = Label(self.root, image=self.photoimg3)
        # self.bg_img.place(x=0, y=130, width=1300, height=450)

    # title
        title_lbl = Label(text="FACE RECOGNITION ATTENDANCE SYSTEM", font=("times new roman",35,"bold"),bg="white",fg='black')
        title_lbl.place(x=0,y=200,width=1300,height=50)

    # student button
        img4 = Image.open(r"img\student.jpg")
        img4 = img4.resize((220, 250), Image.LANCZOS) 
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b1=Button(image=self.photoimg4, cursor="hand2", command=self.student_details)
        b1.place(x=100,y=300, width=220,height=250)

        b1_1 = Button(text="Student Details", cursor="hand2", command=self.student_details, font=("times new roman", 15, "bold"), bg="#00BBC9", fg="white")
        b1_1.place(x=100, y=520, width=220, height=40)


    # Detect face button
        img5 = Image.open(r"img\detect-face.jpg")
        img5 = img5.resize((220, 250), Image.LANCZOS) 
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b1=Button(image=self.photoimg5,cursor="hand2",command=self.face_data)
        b1.place(x=400,y=300, width=220,height=250)

        b1_1=Button(text="Detect Face",cursor="hand2",command=self.face_data,font=("times new roman",15,"bold"),bg="#00BBC9",fg="white")
        b1_1.place(x=400,y=520, width=220,height=40)

    # Attendance student face button
        img6 = Image.open(r"img\attendance.jpg")
        img6 = img6.resize((220, 250), Image.LANCZOS) 
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b1=Button(image=self.photoimg6,cursor="hand2",command=self.attendance_data)
        b1.place(x=700,y=300, width=220,height=250)

        b1_1=Button(text="Attendance Student",cursor="hand2",command=self.attendance_data,font=("times new roman",15,"bold"),bg="#00BBC9",fg="white")
        b1_1.place(x=700,y=520, width=220,height=40)

    # Train data button
        img7 = Image.open(r"img\train-data.jpg")
        img7 = img7.resize((220, 250), Image.LANCZOS) 
        self.photoimg7 = ImageTk.PhotoImage(img7)

        b1=Button(image=self.photoimg7,cursor="hand2",command=self.train_data)
        b1.place(x=1000,y=300, width=220,height=250)

        b1_1=Button(text="Train data",cursor="hand2",command=self.train_data,font=("times new roman",15,"bold"),bg="#00BBC9",fg="white")
        b1_1.place(x=1000,y=520, width=220,height=40)

    # Exit button
        img8 = Image.open(r"img\bg-img.jpg")
        img8 = img8.resize((70, 40), Image.LANCZOS) 
        self.photoimg8 = ImageTk.PhotoImage(img8)

        b1=Button(image=self.photoimg8,cursor="hand2")
        b1.place(x=1150,y=620, width=70,height=40)

        b1_1=Button(text="Exit",cursor="hand2",font=("times new roman",15,"bold"),bg="red",fg="white")
        b1_1.place(x=1150,y=620, width=70,height=40)



    def open_img(self):
        os.startfile("dataset")

    #============== FUNCTIONS BUTTONS================
    def student_details(self):
        self.new_window = Toplevel(self.root)
        self.app = Student(self.new_window)

    def train_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Train(self.new_window)

    def face_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Face_Recognition(self.new_window)

    def attendance_data(self):
        self.new_window = Toplevel(self.root)
        self.app = Attendance(self.new_window)




if __name__ == "__main__":
    main()