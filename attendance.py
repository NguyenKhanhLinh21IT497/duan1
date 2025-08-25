from tkinter import *
from tkinter import ttk  # Thêm import này
from tkinter import messagebox
from PIL import Image, ImageTk
from time import strftime
from datetime import datetime
import cv2
import mysql.connector
import os
import numpy as np 
import csv
from tkinter import filedialog

mydata=[]
class Attendance:
    def __init__(self, root):
        self.root = root
        self.root.geometry("930x790+0+0")
        self.root.title("Face Recognition System")

        #=============Varaibles====
        self.var_atten_id=StringVar()
        self.var_atten_roll=StringVar()
        self.var_atten_name=StringVar()
        self.var_atten_dep=StringVar()
        self.var_atten_time=StringVar()
        self.var_atten_date=StringVar()
        self.var_atten_attendance=StringVar()

        # image 1
        img = Image.open(r"D:\Face-reconition\img\OIP2.jpg")
        img = img.resize((765, 300), Image.LANCZOS) 
        self.photoimg = ImageTk.PhotoImage(img)

        f_lbl = Label(self.root, image=self.photoimg)
        f_lbl.place(x=0, y=0, width=600, height=90)

        # image 2
        img1 = Image.open(r"D:\Face-reconition\img\bg.png")
        img1 = img1.resize((765, 300), Image.LANCZOS) 
        self.photoimg1 = ImageTk.PhotoImage(img1)
        
        f_lbl = Label(self.root, image=self.photoimg1)
        f_lbl.place(x=600, y=0, width=700, height=90)

        # title
        title_lbl = Label(text="ATTENDANCE MANAGEMENT SYSTEM", font=("times new roman",20,"bold"),bg="white",fg="black")
        title_lbl.place(x=0,y=90,width=1350,height=50)

        main_frame = Frame(bd=2, bg="white")
        main_frame.place(x=30,y=150,width=1220, height=500)

        # left label frame
        left_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Student Attendance details", font=("times new roman",11,"bold"),fg='#027373')
        left_frame.place(x=30,y=8,width=560, height=450)

        current_course_frame=Frame(left_frame,bd=2,relief=RIDGE, bg="white")
        current_course_frame.place(x=10,y=30,width=540,height=350)
 
        #Student id
        studentId_label = Label(current_course_frame,text="Std-ID:",font=("times new roman",11,"bold"),bg="white")
        studentId_label.grid(row=0,column=0,padx=5,pady=5,sticky=W)

        studentId_entry = ttk.Entry(current_course_frame,textvariable=self.var_atten_id,width=18,font=("times new roman",11,"bold"))
        studentId_entry.grid(row=0,column=1,padx=5,pady=5,sticky=W)

        #Student Roll
        student_roll_label = Label(current_course_frame,text="Roll.No:",font=("times new roman",11,"bold"),bg="white")
        student_roll_label.grid(row=0,column=2,padx=5,pady=5,sticky=W)

        student_roll_entry = ttk.Entry(current_course_frame,textvariable=self.var_atten_roll,width=19,font=("times new roman",11,"bold"))
        student_roll_entry.grid(row=0,column=3,padx=5,pady=5,sticky=W)

        #Studnet Name
        student_name_label = Label(current_course_frame,text="Std-Name:",font=("times new roman",11,"bold"),bg="white")
        student_name_label.grid(row=1,column=0,padx=5,pady=5,sticky=W)

        student_name_entry = ttk.Entry(current_course_frame,textvariable=self.var_atten_name,width=19,font=("times new roman",11,"bold"))
        student_name_entry.grid(row=1,column=1,padx=5,pady=5,sticky=W)

        #time
        time_label = Label(current_course_frame,text="Time:",font=("times new roman",11,"bold"),bg="white")
        time_label.grid(row=1,column=2,padx=5,pady=5,sticky=W)

        time_entry = ttk.Entry(current_course_frame,textvariable=self.var_atten_time,width=19,font=("times new roman",11,"bold"))
        time_entry.grid(row=1,column=3,padx=5,pady=5,sticky=W)

        #Date 
        date_label = Label(current_course_frame,text="Date:",font=("times new roman",11,"bold"),bg="white")
        date_label.grid(row=2,column=0,padx=5,pady=5,sticky=W)

        date_entry = ttk.Entry(current_course_frame,textvariable=self.var_atten_date,width=19,font=("times new roman",11,"bold"))
        date_entry.grid(row=2,column=1,padx=5,pady=5,sticky=W)

        #Attendance
        student_attend_label = Label(current_course_frame,text="Attend-status:",font=("times new roman",11,"bold"),bg="white")
        student_attend_label.grid(row=2,column=2,padx=5,pady=5,sticky=W)

        attend_combo=ttk.Combobox(current_course_frame,textvariable=self.var_atten_attendance,width=17,font=("times new roman",11,"bold"),state="readonly")
        attend_combo["values"]=("Status","Present","Absent")
        attend_combo.current(0)
        attend_combo.grid(row=2,column=3,padx=5,pady=5,sticky=W)

        # button frame
        btn_frame=Frame(current_course_frame,bd=2,relief=RIDGE,bg="white")
        btn_frame.place(x=65,y=200,width=404,height=34)

        save_btn=Button(btn_frame,text="Import csv",command=self.importCsv,width=10,font=("times new roman",11,"bold"),bg="#00BBC9",fg="white")
        save_btn.grid(row=0,column=0)

        update_btn=Button(btn_frame,text="Export csv",command=self.exportCsv,width=10,font=("times new roman",11,"bold"),bg="#00BBC9",fg="white")
        update_btn.grid(row=0,column=1)

        delete_btn=Button(btn_frame,text="Update",width=10,font=("times new roman",11,"bold"),bg="#00BBC9",fg="white")
        delete_btn.grid(row=0,column=2)

        reset_btn=Button(btn_frame,text="Reset",command=self.reset_data,width=10,font=("times new roman",11,"bold"),bg="#00BBC9",fg="white")
        reset_btn.grid(row=0,column=3)

        # right label frame
        right_frame = LabelFrame(main_frame, bd=2, bg="white", relief=RIDGE, text="Attendance details", font=("times new roman",11,"bold"),fg="#027373")
        right_frame.place(x=600, y=8, width=585, height=450)
                            
        table_frame = Frame(right_frame,bd=2,bg="white",relief=RIDGE)
        table_frame.place(x=5,y=5,width=570,height=400)

        #===================scroll bar table====================
        scroll_x=ttk.Scrollbar(table_frame,orient=HORIZONTAL)  # Sửa thành ttk.Scrollbar
        scroll_y=ttk.Scrollbar(table_frame,orient=VERTICAL)  # Sửa thành ttk.Scrollbar

        self.AttendanceReportTable=ttk.Treeview(table_frame,column=("id","roll","name","department","time","date","attendance"),xscrollcommand=scroll_x.set,yscrollcommand=scroll_y.set)  # Sửa tên biến và lệnh command

        scroll_x.pack(side=BOTTOM,fill=X)
        scroll_y.pack(side=RIGHT,fill=Y)

        scroll_x.config(command=self.AttendanceReportTable.xview)
        scroll_y.config(command=self.AttendanceReportTable.yview)

        self.AttendanceReportTable.heading("id",text="Attendance ID")  # Sửa lệnh heading
        self.AttendanceReportTable.heading("roll",text="Roll")  # Sửa lệnh heading
        self.AttendanceReportTable.heading("name",text="Name")  # Sửa lệnh heading
        self.AttendanceReportTable.heading("department",text="Department")  # Sửa lệnh heading
        self.AttendanceReportTable.heading("time",text="Time")  # Sửa lệnh heading
        self.AttendanceReportTable.heading("date",text="Date")  # Sửa lệnh heading
        self.AttendanceReportTable.heading("attendance",text="Attendance")  # Sửa lệnh heading

        self.AttendanceReportTable["show"]="headings"  # Sửa lệnh
        self.AttendanceReportTable.column("id",width=100)  # Sửa lệnh column
        self.AttendanceReportTable.column("roll",width=50)  # Sửa lệnh column
        self.AttendanceReportTable.column("name",width=100)  # Sửa lệnh column
        self.AttendanceReportTable.column("department",width=100)  # Sửa lệnh column
        self.AttendanceReportTable.column("time",width=80)  # Sửa lệnh column
        self.AttendanceReportTable.column("date",width=80)  # Sửa lệnh column
        self.AttendanceReportTable.column("attendance",width=80)  # Sửa lệnh column

        self.AttendanceReportTable.pack(fill=BOTH,expand=1)

        self.AttendanceReportTable.bind("<ButtonRelease>",self.get_cursor)


#============fetch data===========
    def fetchData(self, rows):
        self.AttendanceReportTable.delete(*self.AttendanceReportTable.get_children())
        for i in rows:
            self.AttendanceReportTable.insert("",END,values=i)


#============import csv===========
    def importCsv(self):
        global mydata
        mydata.clear()
        fln=filedialog.askopenfilename(initialdir=os.getcwd(),title="Open csv",filetypes=(("csv File","*.csv"),("All file","*.*")),parent=self.root)
        with open(fln) as myfile:
            csvread=csv.reader(myfile,delimiter=",")
            for i in csvread:
                mydata.append(i)
            self.fetchData(mydata)

# ==============export csv===========
    def exportCsv(self):
        try:
            if len(mydata)<1:
                messagebox.showerror("No Data","No Data found to export",parent=self.root)
                return False
            fln=filedialog.asksaveasfilename(initialdir=os.getcwd(),title="Open csv",filetypes=(("csv File","*.csv"),("All File","*.*")),parent=self.root)
            with open(fln,mode="w",newline="") as myfile:
                exp_write=csv.writer(myfile,delimiter=",")
                for i in mydata:
                    exp_write.writerow(i)
                messagebox.showinfo("Data Export","Your Data exported to "+os.path.basename(fln)+" successfully")
        except Exception as es:
            messagebox.showerror("Error",f"Due to :{str(es)}",parent=self.root)

    def get_cursor(self, event=""):
        cursor_row = self.AttendanceReportTable.focus()
        if cursor_row:
            content = self.AttendanceReportTable.item(cursor_row)
            rows = content['values']
            self.var_atten_id.set(rows[0])
            self.var_atten_roll.set(rows[1])
            self.var_atten_name.set(rows[2])
            self.var_atten_dep.set(rows[3])
            self.var_atten_time.set(rows[4])
            self.var_atten_date.set(rows[5])
            self.var_atten_attendance.set(rows[6])


    def reset_data(self):
        self.var_atten_id.set("")
        self.var_atten_roll.set("")
        self.var_atten_name.set("")
        self.var_atten_dep.set("")
        self.var_atten_time.set("")
        self.var_atten_date.set("")
        self.var_atten_attendance.set("")



if __name__ == "__main__":
    root = Tk()
    obj = Attendance(root)
    root.mainloop()
