from tkinter import *
import pymysql
import pymysql.cursors
from tkinter import messagebox
from datetime import datetime

win = Tk()
win.title("Login Page")
win.geometry("450x330")
win.resizable(False,False)
win.config(bg = "#F5F7FA")

# Function to open Customer Login
def customer():
    cust_win = Toplevel()
    cust_win.title("Customer Login")
    cust_win.geometry("450x230")
    cust_win.resizable(False,False)
    cust_win.config(bg = "#F5F7FA")

    # Customer Menu Page
    def customer_menu():
        cdno = cardno.get().strip()
        pin = pinno.get().strip()

        if not cdno or not pin:
            messagebox.showerror("Error", "Please enter both Card Number and PIN")
            return
        if not cdno.isdigit() or len(cdno) != 16:
            messagebox.showerror("Error", "Card number must be 16 digits numeric!")
            return
        
        if not pin.isdigit() or len(pin) < 4:
            messagebox.showerror("Error", "PIN must be at least 4 digits numeric!")
            return

        try:
            conn = pymysql.connect(host = 'localhost', user = 'root', password = '', db = 'deepika3')
            a = conn.cursor()
            a.execute("SELECT * FROM customers where card_no = %s AND pin = %s", (cdno, pin))
            result = a.fetchone()
            
            if result:
                messagebox.showinfo("Success", f"Welcome {result[2]}!")
                cust_win.destroy()
                try:
                    import customer_main_page
                    customer_main_page.customer_main_page_window(result)
                except Exception as e:
                    messagebox.showerror("Error", f"Cannot open Customer Page: {e}")
            else:
                messagebox.showerror("Error", f"Invalid Card Number or PIN")
        except Exception as e:
            messagebox.showerror("Error", f"Database error: {e}")
        finally:
                conn.close()
        
    #Heading
    wel_cust_frame = Frame(cust_win, height = 80, bg = "#1E3A8A", bd = 8, relief = RIDGE)
    wel_cust_frame.pack(side = "top",fill = X)
    wel_cust_label = Label(cust_win, text = "Welcome Customer", font = ("Bell MT", 22, "bold"), bg = '#1E3A8A', fg = '#FFFFFF')
    wel_cust_label.place(x = 105,y = 20)

    #Card No.
    cardno_label = Label(cust_win, text = "Enter Card Number : ",font = ("Bell MT", 14), bg = "#F5F7FA")
    cardno_label.place(x = 60, y = 100)

    cardno = StringVar()
    cardno_txt = Entry(cust_win, textvariable = cardno)
    cardno_txt.place(x = 280, y =105)

    #Pin 
    pin_label = Label(cust_win, text = "Enter Pin : " ,font = ("Bell MT", 14), bg = "#F5F7FA")
    pin_label.place(x = 60, y = 130)

    pinno = StringVar()
    pin_txt = Entry(cust_win, textvariable = pinno, show = "*")
    pin_txt.place(x = 280, y =135)

    #Submit
    sub_btn = Button(cust_win, text = "Submit", command = customer_menu ,font = ("Bell MT", 12), bg = "#2563EB", fg = "#FFFFFF")
    sub_btn.place(x = 200, y = 170)

# Function to open Admin Login
def admin():
    admin_win = Toplevel()
    admin_win.title("Admin Login")
    admin_win.geometry("450x230")
    admin_win.resizable(False,False)
    admin_win.config(bg = "#F5F7FA")

    def admin_menu():
        usrnm = username.get().strip()
        password = pwd.get().strip()
        if not usrnm or not password:
            messagebox.showerror("Error", "Please enter both Username and Password")
            return
        
        if len(usrnm) < 3:
            messagebox.showerror("Error", "Username too short")
            return

        if len(password) < 4:
            messagebox.showerror("Error", "Password too short")
            return

        try:
            conn = pymysql.connect(host = 'localhost', user = 'root', password = '', db = 'deepika3')
            a = conn.cursor()
            a.execute("SELECT password FROM admin where username = %s", (usrnm,))
            result = a.fetchone()        

            if not result:
                messagebox.showinfo("Info", "Username does not exist.")
            elif result[0] != password:
                messagebox.showerror("Error", "Incorrect Password.")
            else:
                messagebox.showinfo("Success", f"Welcome Admin!")
                admin_win.destroy()
                try:
                    import admin_main_page
                    admin_main_page.admin_main_page_window(result)
                except Exception as e:
                    messagebox.showerror("Error", f"Cannot open Admin Page: {e}")
        except Exception as e:
            messagebox.showerror("Error", f"Database error: {e}")
        finally:
                conn.close()
        
    #Heading
    admin_login_frame = Frame(admin_win, height = 80, bg = "#1E3A8A", bd = 8, relief = RIDGE)
    admin_login_frame.pack(side = "top",fill = X)
    admin_login_lb = Label(admin_win, text = "Welcome Admin", font = ("Bell MT", 22, "bold"), bg = '#1E3A8A', fg = '#FFFFFF')
    admin_login_lb.place(x = 130,y = 20)

    #Username
    username_label = Label(admin_win, text = "Enter Username : ",font = ("Bell MT", 14), bg = "#F5F7FA")
    username_label.place(x = 60, y = 100)

    username = StringVar()
    username_txt = Entry(admin_win, textvariable = username)
    username_txt.place(x = 280, y =105)

    #Password
    pin_label = Label(admin_win, text = "Enter Password : " ,font = ("Bell MT", 14), bg = "#F5F7FA")
    pin_label.place(x = 60, y = 130)

    pwd = StringVar()
    pin_txt= Entry(admin_win, textvariable = pwd, show = "*")
    pin_txt.place(x = 280, y =135)

    #Submit
    sub_btn = Button(admin_win, text = "Submit", command = admin_menu ,font = ("Bell MT", 12), bg = "#2563EB", fg = "#FFFFFF")
    sub_btn.place(x = 200, y = 170)
        
        
#Welcome to ATM System-Heading
frame = Frame(win, height = 80, bg = "#1E3A8A", bd = 8, relief = RIDGE)
frame.pack(side = "top",fill = X)
lb = Label(win, text = "Welcome to ATM System", font = ("Bell MT", 22, "bold"), bg = '#1E3A8A', fg = '#FFFFFF').place(x = 60,y = 20)

#Customer Login
customer_login_frame = Frame(win, height = 150, width = 150, bd = 3, bg = "#FFFFFF", relief = RIDGE)
customer_login_frame.pack(side = LEFT,padx = 45)
customer_login_frame.pack_propagate(False)

customer_login_label = Label(win, text = "Customer",font = ("Bell MT", 20), bg = "#FFFFFF", fg = "#1F2937").place(x = 65, y = 150)

customer_login_button = Button(win, text = "Login", command = customer ,font = ("Bell MT", 15), bg = "#2563EB", fg = "#FFFFFF").place(x = 85, y = 200)


#Admin Login
admin_login_frame = Frame(win, height = 150, width = 150, bd = 3, bg = "#FFFFFF", relief = RIDGE)
admin_login_frame.pack(side = LEFT,padx = 20)
admin_login_frame.pack_propagate(False)

admin_login_label = Label(win, text = "Admin" ,font = ("Bell MT", 20), bg = '#FFFFFF', fg = "#1F2937").place(x = 295, y = 150)

admin_login_button= Button(win, text = "Login", command = admin ,font = ("Bell MT", 15), bg = "#2563EB", fg = "#FFFFFF").place(x = 300, y = 200)

win.mainloop()
