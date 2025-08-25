from tkinter import *
from tkinter import ttk
from PIL import Image, ImageTk
import os
from time import strftime
from datetime import datetime
import tkinter
from student import Student
from train import Train
from face_recognition import Face_Recognition
from attendance import Attendance


class Face_Recognition_System:
    def __init__(self, root):
        self.root = root
        self.root.geometry("1530x790+0+0")
        self.root.title("Face Recognition System")

    # image 1
        img = Image.open(r"D:\Face-reconition\img\OIP3.jpg")
        img = img.resize((425, 200), Image.LANCZOS) 
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=425, height=200)

    # image 2
        img1 = Image.open(r"D:\Face-reconition\img\OIP.jpg")
        img1 = img1.resize((425, 200), Image.LANCZOS) 
        self.photoimg1 = ImageTk.PhotoImage(img1)

        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=425, y=0, width=425, height=200)

    # image 3
        img2 = Image.open(r"D:\Face-reconition\img\OIP2.jpg")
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

    # time
        def time():
            string = strftime('%H:%M:%S %p')
            lbl.config(text=string)
            lbl.after(1000,time)
        lbl=Label(title_lbl,font=('times new roman',14,'bold'),background='white',foreground='blue',bg='red')
        lbl.place(x=0,y=220,width=110,height=50)
        time()

    # student button
        img4 = Image.open(r"D:\Face-reconition\img\student.jpg")
        img4 = img4.resize((220, 250), Image.LANCZOS) 
        self.photoimg4 = ImageTk.PhotoImage(img4)

        b1=Button(image=self.photoimg4, cursor="hand2", command=self.student_details)
        b1.place(x=100,y=300, width=220,height=250)

        b1_1 = Button(text="Student Details", cursor="hand2", command=self.student_details, font=("times new roman", 15, "bold"), bg="#00BBC9", fg="white")
        b1_1.place(x=100, y=520, width=220, height=40)

    # Detect face button
        img5 = Image.open(r"D:\Face-reconition\img\detect-face.jpg")
        img5 = img5.resize((220, 250), Image.LANCZOS) 
        self.photoimg5 = ImageTk.PhotoImage(img5)

        b1=Button(image=self.photoimg5,cursor="hand2",command=self.face_data)
        b1.place(x=400,y=300, width=220,height=250)

        b1_1=Button(text="Detect Face",cursor="hand2",command=self.face_data,font=("times new roman",15,"bold"),bg="#00BBC9",fg="white")
        b1_1.place(x=400,y=520, width=220,height=40)

    # Attendance student face button
        img6 = Image.open(r"D:\Face-reconition\img\attendance.jpg")
        img6 = img6.resize((220, 250), Image.LANCZOS) 
        self.photoimg6 = ImageTk.PhotoImage(img6)

        b1=Button(image=self.photoimg6,cursor="hand2",command=self.attendance_data)
        b1.place(x=700,y=300, width=220,height=250)

        b1_1=Button(text="Attendance Student",cursor="hand2",command=self.attendance_data,font=("times new roman",15,"bold"),bg="#00BBC9",fg="white")
        b1_1.place(x=700,y=520, width=220,height=40)

    # Train data button
        img7 = Image.open(r"D:\Face-reconition\img\train-data.jpg")
        img7 = img7.resize((220, 250), Image.LANCZOS) 
        self.photoimg7 = ImageTk.PhotoImage(img7)

        b1=Button(image=self.photoimg7,cursor="hand2",command=self.train_data)
        b1.place(x=1000,y=300, width=220,height=250)

        b1_1=Button(text="Train data",cursor="hand2",command=self.train_data,font=("times new roman",15,"bold"),bg="#00BBC9",fg="white")
        b1_1.place(x=1000,y=520, width=220,height=40)

    # Exit button
        img8 = Image.open(r"D:\Face-reconition\img\bg-img.jpg")
        img8 = img8.resize((70, 40), Image.LANCZOS) 
        self.photoimg8 = ImageTk.PhotoImage(img8)

        b1=Button(image=self.photoimg8,cursor="hand2")
        b1.place(x=1150,y=620, width=70,height=40)

        b1_1=Button(text="Exit",command=self.Exit,cursor="hand2",font=("times new roman",15,"bold"),bg="red",fg="white")
        b1_1.place(x=1150,y=620, width=70,height=40)



    def open_img(self):
        os.startfile("dataset")

    def Exit(self):
        self.Exit=tkinter.messagebox.askyesno("Face recognition","Are you sure exit ?",parent=self.root)
        if self.Exit>0:
            self.root.destroy()
        else:
            return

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
    root = Tk()
    obj = Face_Recognition_System(root)
    root.mainloop()
