from tkinter import *
import pymysql
import pymysql.cursors
from tkinter import messagebox
from datetime import datetime

def admin_main_page_window(result):
    win = Toplevel()
    win.title("Welcome to the Admin Main Page")
    win.geometry("560x390")
    win.resizable(False,False)
    win.config(bg = "#F5F7FA")

    def get_conn():
        return pymysql.connect(
        host = 'localhost',
        user = 'root',
        password = '',
        db = 'deepika3'
        )

    def authenticate(cursor, cardno):
        cursor.execute("SELECT balance FROM customers WHERE card_no = %s",(cardno,))
        row = cursor.fetchone()
        if not row:
            return None, "Card Number does not exist."

        return row[0], None

    def view_cust():
        win = Toplevel()
        win.title("Welcome to the View Customers Page")
        win.geometry("1050x250")
        win.resizable(False,False)
        win.config(bg = "#F5F7FA")

        #Create canvas and scrollbar
        canvas = Canvas(win, width = 1030, height = 200, bg = "#F5F7FA")
        canvas.pack(side = LEFT, fill = BOTH, expand = 1)

        scrollbar = Scrollbar(win, orient = VERTICAL, command=canvas.yview)
        scrollbar.pack(side = RIGHT, fill = Y)

        canvas.configure(yscrollcommand = scrollbar.set)
        canvas.bind('<Configure>', lambda e: canvas.configure(scrollregion = canvas.bbox('all')))

        #Frame inside canvas
        table_frame = Frame(canvas, bg = "#F5F7FA")
        canvas.create_window((0, 0), window = table_frame, anchor = "nw")

        #Heading Row
        headers = ["Card  No.", "Name", "Address", "Contact", "DOB", "Balance"]
        for col, head in enumerate(headers):
            lb1 = Label(table_frame, text = head, font = ("Bell MT", 12 ,"bold"), borderwidth = 1, relief = "solid", width = 17, bg = "#F5F7FA")
            lb1.grid(row = 0, column = col, sticky = "nsew")

        try:
            conn = pymysql.connect(host = 'localhost', user = 'root', password = '',db = 'deepika3')
            a = conn.cursor()
        
            a.execute("SELECT card_no, name, address, contact, dob, balance FROM customers")
            results = a.fetchall()

            if not results:
                lb2 = Label(table_frame, text = "No Customers Found!", font = ("Bell MT", 12), fg = "red")
                lb2.grid(row = 1, column = 0, columnspan = 6)
            else:
                for r, row in enumerate(results, start = 1):
                    for c, value in enumerate(row):
                        lb1 = Label(table_frame, text = value, font = ("Bell MT", 12), borderwidth = 1, relief = "solid", width = 17)
                        lb1.grid(row = r, column = c, sticky = "nsew")
        except Exception as e:
            messagebox.showerror("Error", f"Database error: {e}")
        finally:
            if 'conn' in locals():
                conn.close()


    def add_rem_cust():
        win = Toplevel()
        win.title("Welcome to the Add / Remove Customer Page")
        win.geometry("450x330")
        win.resizable(False,False)
        win.config(bg = "#F5F7FA")

        def create():
            create_win = Toplevel()
            create_win.title("Account Creation of Customer")
            create_win.geometry("450x300")
            create_win.resizable(False,False)
            create_win.config(bg = "#F5F7FA")

            def create_new():
                cdno = gen_unq_cno()
                nm = name.get()
                add = address.get()
                cont = contact.get()
                pin = pinno.get()
                bal = balance.get()
                dob_val = dob.get()
    
                if not cdno or not nm or not add or not cont or not pin or not bal or not dob_val:
                    messagebox.showerror("Error", "All fields are required!")
                    return
    
                if not pin.isdigit() or len(pin) < 4:
                    messagebox.showerror("Error", "PIN must be at least 4 digits numeric!")
                    return

                if not cont.isdigit() or len(cont) != 10:
                    messagebox.showerror("Error", "Contact must be 10 digits numeric!")
                    return

                try:
                    bal = float(bal)
                    if bal <= 0:
                        raise ValueError
                except ValueError:
                    messagebox.showerror("Error", "Enter a valid amount greater than 0!")
                    return

                try:
                    datetime.strptime(dob_val, "%Y-%m-%d")
                except ValueError:
                    messagebox.showerror("Error", "DOB must be in YYYY-MM-DD format!")
                    return
    
                try:
                    conn = pymysql.connect(host = 'localhost', user = 'root', password = '',db = 'deepika3')
                    a = conn.cursor()
                
                    a.execute("insert into customers(card_no, name, address, contact, pin, balance, dob) values(%s, %s, %s, %s, %s, %s, %s)",(cdno, nm, add, cont, pin, bal, dob_val))
                    conn.commit()
                
                    customer_id = a.lastrowid
                    
                    cdno = str(4000000000000000 + customer_id)

                    a.execute("update customers SET card_no = %s WHERE id = %s", (cdno, customer_id))
                    conn.commit()
                    messagebox.showinfo("Account Created", f"Account created!\nYour card number : {cdno}")

                    # Clear input fields
                    name.set("")
                    address.set("")
                    contact.set("")
                    pinno.set("")
                    balance.set("")
                    dob.set("")
        
                except Exception as e:
                    conn.rollback()
                    messagebox.showerror("Error", f"Failed to created account: {e}")
                finally:
                    conn.close()
        
            #Heading
            create_frame = Frame(create_win, height = 50, bg = "#1E3A8A", bd = 8, relief = RIDGE)
            create_frame.pack(side = "top",fill = X)
            create_label = Label(create_win, text = "Enter the Following Customer Details below", font = ("Bell MT", 14, "bold"), bg = "#1E3A8A", fg = 'white').place(x = 40,y = 10)

            #Name
            name_label = Label(create_win, text = "Name : " ,font = ("Bell MT", 10), bg = "#F5F7FA").place(x = 110, y = 65)

            name = StringVar()
            name_txt = Entry(create_win, textvariable = name)
            name_txt.place(x = 210, y = 65)

            #Address
            address_label = Label(create_win, text = "Address : ",font = ("Bell MT", 10), bg = "#F5F7FA").place(x = 110, y = 95)

            address = StringVar()
            address_txt = Entry(create_win, textvariable = address)
            address_txt.place(x = 210, y = 95)

            #Contact No.
            cont_label = Label(create_win, text = "Contact No : ",font = ("Bell MT", 10), bg = "#F5F7FA").place(x = 110, y = 125)

            contact = StringVar()
            cont_txt = Entry(create_win, textvariable = contact)
            cont_txt.place(x = 210, y = 125)

            #Pin No.
            pin_label = Label(create_win, text = "Pin No. : ",font = ("Bell MT", 10), bg = "#F5F7FA").place(x = 110, y = 155)

            pinno = StringVar()
            pin_txt = Entry(create_win, textvariable = pinno, show = "*")
            pin_txt.place(x = 210, y = 155)

            #Balance
            bal_label = Label(create_win, text = "Balance : ",font = ("Bell MT", 10), bg = "#F5F7FA").place(x = 110, y = 185)

            balance = StringVar()
            bal_txt = Entry(create_win, textvariable = balance)
            bal_txt.place(x = 210, y = 185)

            #dob
            dob_label = Label(create_win, text = "Date-Of-Birth\n(YYYY-MM-DD) : ",font = ("Bell MT", 10), bg = "#F5F7FA").place(x = 90, y = 215)

            dob = StringVar()
            dob_txt = Entry(create_win, textvariable = dob)
            dob_txt.place(x = 210, y = 220)

            #Submit
            sub_btn = Button(create_win, text = "Submit", command = create_new ,font = ("Bell MT", 10), bg = "#2563EB", fg = "#FFFFFF").place(x = 200, y = 255)

        def remove():
            remove_win = Toplevel()
            remove_win.title("Remove Customer")
            remove_win.geometry("450x230")
            remove_win.resizable(False,False)
            remove_win.config(bg = "#F5F7FA")

            def remove_cust():
                cdno = cardno.get().strip()
                pin = pinno.get().strip()

                if not cdno or not pin:
                    messagebox.showerror("Error", "Please enter both Card Number and Pin")
                    return

                try:
                    conn = pymysql.connect(host = 'localhost', user = 'root', password = '',db = 'deepika3')
                    a = conn.cursor()

                    #Check if card exists
                    a.execute("SELECT pin FROM customers WHERE card_no = %s", (cdno,))
                    row = a.fetchone()

                    if not row:
                        messagebox.showinfo("Info", "Card Number does not exist.")
                    elif row[0] != pin:
                        messagebox.showerror("Error", "Incorrect PIN.")
                        return
                    a.execute("DELETE FROM customers WHERE card_no = %s AND pin = %s",(cdno, pin))
                    conn.commit()
                    if a.rowcount > 0:
                        messagebox.showinfo("Success", "Customer removed successfully!")
                    else:
                        messagebox.showerror("Error", "No matching customer found")
                    cardno_txt.delete(0, END)
                    pin_txt.delete(0, END)
                except Exception as e:
                    messagebox.showerror("Error", f"Failed to remove customer: {e}")
                finally:
                    if 'conn' in locals():
                        conn.close()
        
            #Heading
            remove_frame = Frame(remove_win, height = 80, bg = "#1E3A8A", bd = 8, relief = RIDGE)
            remove_frame.pack(side = "top",fill = X)
            remove_label = Label(remove_win, text = "Remove Customer", font = ("Bell MT", 22, "bold"), bg = '#1E3A8A', fg = '#FFFFFF')
            remove_label.place(x = 120,y = 20)

            #Card No.
            cardno_label = Label(remove_win, text = "Enter Card Number : ",font = ("Bell MT", 14), bg = "#F5F7FA")
            cardno_label.place(x = 60, y = 100)

            cardno = StringVar()
            cardno_txt = Entry(remove_win, textvariable = cardno)
            cardno_txt.place(x = 280, y =105)

            #Pin 
            pin_label = Label(remove_win, text = "Enter Pin : " ,font = ("Bell MT", 14), bg = "#F5F7FA")
            pin_label.place(x = 60, y = 130)

            pinno = StringVar()
            pin_txt = Entry(remove_win, textvariable = pinno, show = "*")
            pin_txt.place(x = 280, y =135)

            #Submit
            sub_btn = Button(remove_win, text = "remove", command = remove_cust ,font = ("Bell MT", 12, "bold"), bg = "#2563EB", fg = "#FFFFFF")
            sub_btn.place(x = 200, y = 170)
        
        #Heading
        frame = Frame(win, height = 80, bg = "#1E3A8A", bd = 8, relief = RIDGE)
        frame.pack(side = "top",fill = X)
        lb = Label(win, text = "Add / Remove Customer", font = ("Bell MT", 22, "bold"), bg = '#1E3A8A', fg = '#FFFFFF')
        lb.place(x = 75,y = 20)

        #Customer Login
        frame1 = Frame(win, height = 150, width = 150, bd = 3, bg = "#FFFFFF", relief = RIDGE)
        frame1.pack(side = LEFT,padx = 45)
        frame1.pack_propagate(False)

        lb1 = Label(win, text = "Customer",font = ("Bell MT", 20), bg = "#FFFFFF", fg = "#1F2937")

        lb1.place(x = 65, y = 150)

        btn1 = Button(win, text = "Add", command = create ,font = ("Bell MT", 14), bg = "#2563EB", fg = "#FFFFFF")
        btn1.place(x = 95, y = 200)

        #Create New Account
        frame2 = Frame(win, height = 150, width = 150, bd = 3, bg = "#FFFFFF", relief = RIDGE)
        frame2.pack(side = LEFT,padx = 20)
        frame2.pack_propagate(False)

        lb2 = Label(win, text = "Customer", font = ("Bell MT", 20), bg = '#FFFFFF', fg = "#1F2937")
        lb2.place(x =280, y = 150)

        btn2 = Button(win, text = "Remove", command = remove ,font = ("Bell MT", 14), bg = "#2563EB", fg = "#FFFFFF")
        btn2.place(x = 295, y = 200)

    
    def upd_cust():
        win = Toplevel()
        win.title("Welcome to the Update Customer Info Page")
        win.geometry("500x330")
        win.resizable(False,False)
        win.config(bg = "#F5F7FA")

        def fetch():
            cdno = cardno.get().strip()
            if not cdno:
                messagebox.showerror("Error", "Enter Card Number to Fetch customer info")
                return
            try:
                conn = pymysql.connect(host = 'localhost', user = 'root', password = '',db = 'deepika3')
                a = conn.cursor()

                #Check if customer exists
                a.execute("SELECT name, address, contact, dob, balance FROM customers WHERE card_no = %s", (cdno,))
                row = a.fetchone()

                if not row:
                    messagebox.showinfo("Info", "Customer not found.")
                    return
                
                name.set(row[0])
                address.set(row[1])
                contact.set(row[2])
                dob.set(row[3])
                balance.set(row[4])

            except Exception as e:
                messagebox.showerror("Error", f"Failed to remove customer: {e}")
            finally:
                if 'conn' in locals():
                    conn.close()

        def upd():
            cdno = cardno.get().strip()
            nm = name.get().strip()
            add = address.get()
            cont = contact.get().strip()
            bal = balance.get().strip()
            dob_val = dob.get().strip()

            if not cdno:
                messagebox.showerror("Error", f"Card Number required to update.")
                return

            if not cont.isdigit() or len(cont) != 10:
                messagebox.showerror("Error", f"Contact must be a 10-digit number.")
                return

            try:
                bal_float = float(bal)
            except:
                messagebox.showerror("Error", f"Balance must be a number.")
                return
            try:
                conn = pymysql.connect(host = 'localhost', user = 'root', password = '',db = 'deepika3')
                a = conn.cursor()

                #Check if card exists
                if messagebox.askyesno("Confirm", f"Are you sure you want to update this customer info?"):
                    try:
                        datetime.strptime(dob_val, "%Y-%m-%d")
                    except ValueError:
                        messagebox.showerror("Error", "DOB must be in YYYY-MM-DD format!")
                        return
                    a.execute("UPDATE customers SET name = %s, address = %s, contact = %s, balance= %s, dob = %s WHERE card_no = %s", (nm, add, cont, bal_float, dob_val, cdno))
                    conn.commit()
                    result = a.rowcount

                    if result == 0:
                        messagebox.showinfo("Info", "No Customer found to update.")
                    else:
                        messagebox.showinfo("Success", "Customer info updated successfully!")

            except Exception as e:
                messagebox.showerror("Error", f"Failed to update customer: {e}")
            finally:
                if 'conn' in locals():
                    conn.close()
        
        #Heading
        frame = Frame(win, height = 70, bg = "#1E3A8A", bd = 8, relief = RIDGE)
        frame.pack(side = "top",fill = X)
        lb = Label(win, text = "Update Customer Info", font = ("Bell MT", 28, "bold"), bg = '#1E3A8A', fg = '#FFFFFF')
        lb.place(x = 70,y = 10)

        #Card Number
        lb1 = Label(win, text = "Card Number : " ,font = ("Bell MT", 12), bg = "#F5F7FA")
        lb1.place(x = 110, y = 80)

        cardno = StringVar()
        txt1 = Entry(win, textvariable = cardno)
        txt1.place(x = 230, y = 85)

        #Fetch
        fetch_btn = Button(win, text = "fetch", command = fetch ,font = ("Bell MT", 8, "bold"), bg = "#2563EB", fg = "#FFFFFF")
        fetch_btn.place(x = 370, y = 80)

    
        #Name
        lb2 = Label(win, text = "Name : ",font = ("Bell MT", 12), bg = "#F5F7FA")
        lb2.place(x = 110, y = 115)

        name = StringVar()
        txt2 = Entry(win, textvariable = name)
        txt2.place(x = 230, y = 115)

        #Address
        lb3 = Label(win, text = "Address : ",font = ("Bell MT", 12), bg = "#F5F7FA")
        lb3.place(x = 110, y = 145)

        address = StringVar()
        txt3 = Entry(win, textvariable = address)
        txt3.place(x = 230, y = 145)

        #Contact No.
        lb4 = Label(win, text = "Contact No. : ",font = ("Bell MT", 12), bg = "#F5F7FA")
        lb4.place(x = 110, y = 175)

        contact= StringVar()
        txt4 = Entry(win, textvariable = contact)
        txt4.place(x = 230, y = 175)

        #Balance
        lb5 = Label(win, text = "Balance : ",font = ("Bell MT", 12), bg = "#F5F7FA")
        lb5.place(x = 110, y = 205)

        balance = StringVar()
        txt5 = Entry(win, textvariable = balance)
        txt5.place(x = 230, y = 205)

        #dob
        lb6 = Label(win, text = "Date-Of-Birth\n(YYYY-MM-DD) : ",font = ("Bell MT", 12), bg = "#F5F7FA")
        lb6.place(x = 90, y = 235)

        dob = StringVar()
        txt6 = Entry(win, textvariable = dob)
        txt6.place(x = 230, y = 240)

        #Update
        upd_btn = Button(win, text = "Update", command = upd ,font = ("Bell MT", 10, "bold"), bg = "#2563EB", fg = "#FFFFFF")
        upd_btn.place(x = 260, y = 280)

    def deposit():
        dep_win = Toplevel()
        dep_win.title("Welcome to the Deposit Cash Page")
        dep_win.geometry("460x180")
        dep_win.resizable(False,False)
        dep_win.config(bg = "#F5F7FA")

        def dep():
            cdno = cardno.get().strip()
            amt = amount.get().strip()
        
            if not cdno or not amt:
                messagebox.showerror("Error", "All fields are required!")
                return

            if len(cdno) != 16:
                messagebox.showerror("Error", "Card number must be 16 digits!")
                return
        
            try:
                amt = float(amt)
                if amt <= 0 :
                    messagebox.showerror("Error", "Enter a valid amount greater than 0!")
                    return
            except ValueError:
                messagebox.showerror("Error", "Enter a valid numeric amount!")
                return
        
            try:
                conn = get_conn()
                a = conn.cursor()
            
                # Authenticate user
                row, error = authenticate(a, cdno)
                if error:
                    messagebox.showerror("Error", error)
                    return
            
                current_balance = row
                new_balance = current_balance + amt

                #update balance
                a.execute("UPDATE customers SET balance = %s WHERE card_no = %s", (new_balance,cdno))

                #insert into transactions
                a.execute("INSERT INTO transactions (card_no, type, amount, date) VALUES(%s, %s, %s, NOW())", (cdno, 'deposit', amt))

                conn.commit()
                messagebox.showinfo("Success", f"₹{amt} deposited successfully!\nNew Balance: ₹{new_balance}")
                cardno.set("")
                amount.set("")
            
            except Exception as e:
                conn.rollback()
                messagebox.showerror("Error", f"Transaction failed: {e}")
            finally:
                    conn.close()

        #Heading
        frame = Frame(dep_win, height = 60, bg = "#1E3A8A", bd = 8, relief = RIDGE).pack(side = "top",fill = X)
        lb = Label(dep_win, text = "Deposit Cash",font = ("Bell MT", 24, "bold"), bg = '#1E3A8A', fg = '#FFFFFF').place(x = 140,y = 8)

        #Card No.
        card_label = Label(dep_win, text = "Enter Card Number : ",font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 70)
        cardno = StringVar()
        card_txt = Entry(dep_win, textvariable = cardno)
        card_txt.place(x = 250, y =75)

        #Amount
        amt_label = Label(dep_win, text = "Enter Amount : ",font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 100)
        amount = StringVar()
        amt_txt = Entry(dep_win, textvariable = amount)
        amt_txt.place(x = 250, y =105)
    
        #Submit
        sub_btn = Button(dep_win, text = "Deposit", command = dep ,font = ("Bell MT", 10), bg = "#2563EB", fg = "#FFFFFF").place(x = 285, y = 135)


    def ministate():
        mini_win = Toplevel()
        mini_win.title("Welcome to the Mini Statement Page")
        mini_win.geometry("460x150")
        mini_win.resizable(False,False)
        mini_win.config(bg = "#F5F7FA")

        def mini():
            cdno = cardno.get().strip()
            
            if not cdno:
                messagebox.showerror("Error", "All fields are required!")
                return

            if len(cdno) != 16:
                messagebox.showerror("Error", "Card number must be 16 digits!")
                return

            try:
                conn = get_conn()
                a = conn.cursor()
            
                # Authenticate user
                row, error = authenticate(a, cdno)
                if error:
                    messagebox.showerror("Error", error)
                    return
            
                else:
                    #fetch last 5 transactions
                    a.execute("SELECT type, amount, date FROM transactions WHERE card_no = %s ORDER BY date DESC LIMIT 5", (cdno,))
                    data = a.fetchall()

                    #new window to show statement
                    stmt_win = Toplevel()
                    stmt_win.title("Mini Statement")
                    stmt_win.geometry("450x300")
                    stmt_win.resizable(False,False)
                    stmt_win.config(bg = "#F5F7FA")

                    #Heading
                    stmt_frame = Frame(stmt_win, height = 60, bg = "#1E3A8A", bd = 8, relief = RIDGE).pack(side = "top",fill = X)
                    lb = Label(stmt_win, text = "Mini Statement",font = ("Bell MT", 20, "bold"), bg = '#1E3A8A', fg = '#FFFFFF').place(x = 150,y = 10)

                    #table headings
                    lb1 = Label(stmt_win, text = "Type",font = ("Bell MT", 12, "bold"), width = 16, bg = '#1E3A8A', fg = '#FFFFFF').place(x = 0,y = 60)

                    lb2 = Label(stmt_win, text = "Amount",font = ("Bell MT", 12, "bold"), width = 16, bg = '#1E3A8A', fg = '#FFFFFF').place(x = 130,y = 60)

                    lb3 = Label(stmt_win, text = "Date",font = ("Bell MT", 12, "bold"), width = 19, bg = '#1E3A8A', fg = '#FFFFFF').place(x = 260,y = 60)

                    y = 90

                    for row in data:
                        Label(stmt_win, text = row[0],font = ("Bell MT", 11), width = 17).place(x = 0, y = y)
                        Label(stmt_win, text = row[1],font = ("Bell MT", 11), width = 17).place(x = 130, y = y)
                        Label(stmt_win, text = row[2],font = ("Bell MT", 11), width = 21).place(x = 260, y = y)
                        y += 30
                    if not data:
                        Label(stmt_win, text = "No Transactions Found",font = ("Bell MT", 14, "bold"), width = 20, bg = "red", fg = '#FFFFFF').place(x = 120, y = 150)

                    # Clear input fields
                    cardno.set("")
                
            except Exception as e:
                messagebox.showerror("Error", f"Could not fetch mini statement: {e}")
            finally:
                conn.close()
                
        #Heading
        frame = Frame(mini_win, height = 60, bg = "#1E3A8A", bd = 8, relief = RIDGE).pack(side = "top",fill = X)
        lb = Label(mini_win, text = "Mini Statement",font = ("Bell MT", 24, "bold"), bg = '#1E3A8A', fg = '#FFFFFF').place(x = 130,y = 8)

        #Card No.
        card_label = Label(mini_win, text = "Enter Card Number : ",font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 70)
        cardno = StringVar()
        card_txt = Entry(mini_win, textvariable = cardno)
        card_txt.place(x = 250, y =75)

        #Submit
        sub_btn = Button(mini_win, text = "Show", command = mini ,font = ("Bell MT", 10), bg = "#2563EB", fg = "#FFFFFF").place(x = 200, y = 105)

    def withdraw():
        wid_win = Toplevel()
        wid_win.title("Welcome to the Withdraw Cash Page")
        wid_win.geometry("460x180")
        wid_win.resizable(False,False)
        wid_win.config(bg = "#F5F7FA")

        def wid():
            cdno = cardno.get().strip()
            amt = amount.get().strip()
        
            if not cdno or not amt:
                messagebox.showerror("Error", "All fields are required!")
                return

            if len(cdno) != 16:
                messagebox.showerror("Error", "Card number must be 16 digits!")
                return

            try:
                amt = float(amt)
                if amt <= 0 :
                    messagebox.showerror("Error", "Enter a valid amount greater than 0!")
                    return
            except ValueError:
                messagebox.showerror("Error", "Enter a valid numeric amount!")
                return
    
            try:
                conn = get_conn()
                a = conn.cursor()
            
                # Authenticate user
                row, error = authenticate(a, cdno)
                if error:
                    messagebox.showerror("Error", error)
                    return
            
                current_balance = row
                if amt > current_balance:
                    messagebox.showerror("Error", f"Insufficient balance!\n Current Balance: ₹{current_balance}")
                    return

                # Deduct amount
                new_balance = current_balance - amt
                a.execute("UPDATE customers SET balance = %s WHERE card_no = %s", (new_balance,cdno))

                # Record transaction
                a.execute("INSERT INTO transactions (card_no, type, amount, date) VALUES(%s, %s, %s, NOW())", (cdno, 'withdrawn', amt))

                conn.commit()
                messagebox.showinfo("Success", f"₹{amt} withdrawn successfully!\nNew Balance: ₹{new_balance}")

                # Clear input fields                    
                cardno.set("")
                amount.set("")
            
            except Exception as e:
                conn.rollback()
                messagebox.showerror("Error", f"Transaction failed: {e}")
            finally:
                conn.close()
        #Heading
        frame = Frame(wid_win, height = 60, bg = "#1E3A8A", bd = 8, relief = RIDGE).pack(side = "top",fill = X)
        lb = Label(wid_win, text = "Withdraw Cash",font = ("Bell MT", 24, "bold"), bg = '#1E3A8A', fg = '#FFFFFF').place(x = 130,y = 8)

        #Card No.
        card_label = Label(wid_win, text = "Enter Card Number : ",font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 70)
        cardno = StringVar()
        card_txt = Entry(wid_win, textvariable = cardno)
        card_txt.place(x = 250, y =75)

        #Amount
        amt_label = Label(wid_win, text = "Enter Amount : ",font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 100)
        amount = StringVar()
        amt_txt = Entry(wid_win, textvariable = amount)
        amt_txt.place(x = 250, y =105)
    
        #Submit
        sub_btn = Button(wid_win, text = "Withdraw", command = wid ,font = ("Bell MT", 10), bg = "#2563EB", fg = "#FFFFFF").place(x = 280, y = 135)

    def fastcash():
        fcash_win = Toplevel()
        fcash_win.title("Welcome to the Fast Cash Page")
        fcash_win.geometry("460x155")
        fcash_win.resizable(False,False)
        fcash_win.config(bg = "#F5F7FA")

        def fcash(amt):
            cdno = cardno.get().strip()

            if not cdno:
                messagebox.showerror("Error", "All fields are required!")
                return

            if len(cdno) != 16:
                messagebox.showerror("Error", "Card number must be 16 digits!")
                return

            try:
                amt = float(amt)
                if amt <= 0 :
                    messagebox.showerror("Error", "Enter a valid amount greater than 0!")
                    return
            except ValueError:
                messagebox.showerror("Error", "Enter a valid numeric amount!")
                return

            try:
                conn = get_conn()
                a = conn.cursor()
            
                # Authenticate user
                row, error = authenticate(a, cdno)
                if error:
                    messagebox.showerror("Error", error)
                    return

                current_balance = row
                
                if amt > current_balance:
                    messagebox.showerror("Error", f"Insufficient balance!\n Current Balance: ₹{current_balance}")
                    return
                    
                new_balance = current_balance - amt
                
                #update balance
                a.execute("UPDATE customers SET balance = %s WHERE card_no = %s", (new_balance,cdno))

                #insert into transactions              
                a.execute("INSERT INTO transactions (card_no, type, amount, date) VALUES(%s, %s, %s, NOW())", (cdno, 'withdrawn', amt))

                conn.commit()
                messagebox.showinfo("Success", f"₹{amt} withdrawn successfully!\nNew Balance: ₹{new_balance}")
                cardno.set("")
            
            except Exception as e:
                conn.rollback()
                messagebox.showerror("Error", f"Transaction failed: {e}")
            finally:
                conn.close()

        #Heading
        frame = Frame(fcash_win, height = 60, bg = "#1E3A8A", bd = 8, relief = RIDGE).pack(side = "top",fill = X)
        lb = Label(fcash_win, text = "Fast Cash",font = ("Bell MT", 24, "bold"), bg = '#1E3A8A', fg = '#FFFFFF').place(x = 170,y = 8)

        #Card No.
        card_label = Label(fcash_win, text = "Enter Card Number : ",font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 70)
        cardno = StringVar()
        card_txt = Entry(fcash_win, textvariable = cardno)
        card_txt.place(x = 250, y =75)
    
        #₹500
        btn1 = Button(fcash_win, text = "₹500", width = 5, command = lambda: fcash(500) ,font = ("Bell MT", 12)).place(x = 70, y = 105)

        #₹1,000
        btn2 = Button(fcash_win, text = "₹1,000", width = 5, command = lambda: fcash(1000) ,font = ("Bell MT", 12)).place(x = 150, y = 105)

        #₹2,000
        btn3 = Button(fcash_win, text = "₹2,000", width = 5, command = lambda: fcash(2000) ,font = ("Bell MT", 12)).place(x = 230, y = 105)

        #₹5,000
        btn4 = Button(fcash_win, text = "₹5,000", width = 5, command = lambda: fcash(5000) ,font = ("Bell MT", 12)).place(x = 310, y = 105)

    def balenq():
        bal_win = Toplevel()
        bal_win.title("Welcome to the Balance Enquiry Page")
        bal_win.geometry("460x150")
        bal_win.resizable(False,False)
        bal_win.config(bg = "#F5F7FA")

        def bal():
            cdno = cardno.get().strip()
        
            if not cdno:
                messagebox.showerror("Error", "All fields are required!")
                return
        
            if len(cdno) != 16:
                messagebox.showerror("Error", "Card number must be 16 digits!")
                return
    
            try:
                conn = get_conn()
                a = conn.cursor()
            
                # Authenticate user
                balance, error = authenticate(a, cdno)
                if error:
                    messagebox.showerror("Error", error)
                    return

                messagebox.showinfo("Balance", f"Current Balance: ₹{balance}")
                cardno.set("")
        
            except Exception as e:
                messagebox.showerror("Error", f"Could not fetch balance: {e}")
            finally:
                if 'conn' in locals():
                    conn.close()


        #Heading
        frame = Frame(bal_win, height = 60, bg = "#1E3A8A", bd = 8, relief = RIDGE).pack(side = "top",fill = X)
        lb = Label(bal_win, text = "Balance Enquiry",font = ("Bell MT", 24, "bold"), bg = '#1E3A8A', fg = '#FFFFFF').place(x = 130,y = 8)

        #Card No.
        card_label = Label(bal_win, text = "Enter Card Number : ",font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 70)
        cardno = StringVar()
        card_txt = Entry(bal_win, textvariable = cardno)
        card_txt.place(x = 250, y =75)
    
        #Submit
        sub_btn = Button(bal_win, text = "Balance", command = bal ,font = ("Bell MT", 10), bg = "#2563EB", fg = "#FFFFFF").place(x = 200, y = 105)

    def changepin():
        cpin_win = Toplevel()
        cpin_win.title("Welcome to the Change Pin Page")
        cpin_win.geometry("460x250")
        cpin_win.resizable(False,False)
        cpin_win.config(bg = "#F5F7FA")

        def cpin():
            cdno = cardno.get().strip()
            oldpin = oldpinno.get().strip()
            newpin = newpinno.get().strip()
            renewpin = renewpinno.get().strip()
        
            if not cdno or not oldpin or not newpin or not renewpin:
                messagebox.showerror("Error", "All fields are required!")
                return

            if len(cdno) != 16:
                messagebox.showerror("Error", "Card number must be 16 digits!")
                return
        
            if not oldpin.isdigit() or len(oldpin) < 4:
                messagebox.showerror("Error", "PIN must be at least 4 digits numeric!")
                return

            try:
                conn = get_conn()
                a = conn.cursor()
            
                # Authenticate user
                a.execute("SELECT * FROM customers WHERE card_no = %s", (cdno,))
                row = a.fetchone()

                if not row:
                    messagebox.showerror("Error", "Card not found")
                    return

                # Check new pin logic
                if newpin != renewpin:
                    messagebox.showerror("Error", "New PIN does not match!")
                    return

                if len(newpin) < 4 :
                    messagebox.showerror("Error", "New PIN must be at least 4 characters!")
                    return


                if newpin == oldpin:
                    messagebox.showerror("Error", "New PIN cannot be same as old PIN!")
                    return
        
                #update pin
                a.execute("UPDATE customers SET pin = %s WHERE card_no = %s", (newpin,cdno))
                conn.commit()
                
                messagebox.showinfo("Success", f"PIN changed successfully!")

                cardno.set("")
                oldpinno.set("")
                newpinno.set("")
                renewpinno.set("")
                
            except Exception as e:
                if 'conn' in locals():
                    conn.rollback()
                messagebox.showerror("Error", f"Failed: {e}")
            finally:
                if 'conn' in locals():
                    conn.close()

        #Heading
        frame = Frame(cpin_win, height = 60, bg = "#1E3A8A", bd = 8, relief = RIDGE).pack(side = "top",fill = X)
        lb = Label(cpin_win, text = "Change Pin",font = ("Bell MT", 24, "bold"), bg = '#1E3A8A', fg = '#FFFFFF').place(x = 150,y = 8)

        #Card No.
        card_label = Label(cpin_win, text = "Enter Card Number : ",font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 70)
        cardno = StringVar()
        card_txt = Entry(cpin_win, textvariable = cardno)
        card_txt.place(x = 250, y =75)

        #Old Pin 
        old_pin_label = Label(cpin_win, text = "Enter Old Pin : " ,font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 100)
        oldpinno = StringVar()
        old_pin_txt = Entry(cpin_win, textvariable = oldpinno, show = "*")
        old_pin_txt.place(x = 250, y =105)

        #New Pin 
        new_pin_label = Label(cpin_win, text = "Enter New Pin : " ,font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 130)
        newpinno = StringVar()
        new_pin_txt = Entry(cpin_win, textvariable = newpinno, show = "*")
        new_pin_txt.place(x = 250, y =135)

        #Re-Enter New Pin 
        renew_pin_label = Label(cpin_win, text = "Re-Enter New Pin : " ,font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 160)
        renewpinno = StringVar()
        renew_pin_txt = Entry(cpin_win, textvariable = renewpinno, show = "*")
        renew_pin_txt.place(x = 250, y =165)
    
        #Submit
        sub_btn = Button(cpin_win, text = "Change", command = cpin ,font = ("Bell MT", 10), bg = "#2563EB", fg = "#FFFFFF").place(x = 200, y = 200)


    def transferfund():
        op_win = Toplevel()
        op_win.title("Welcome to the Transfer Cash Page")
        op_win.geometry("460x210")
        op_win.resizable(False,False)
        op_win.config(bg = "#F5F7FA")

        selected_bank = StringVar()
        
        def op(bank_name):
            selected_bank.set(bank_name)
            bank = selected_bank.get()
            tran_win = Toplevel()
            tran_win.title("Welcome to the Transfer Cash Page")
            tran_win.geometry("460x210")
            tran_win.resizable(False,False)
            tran_win.config(bg = "#F5F7FA")
        
            def tran():
                scdno = scardno.get().strip()
                amt = amount.get().strip()
                rcdno = rcardno.get().strip()

                if not scdno or not amt or not rcdno:
                    messagebox.showerror("Error", "All fields are required!")
                    return
                if len(scdno) != 16 or len(rcdno) != 16:
                    messagebox.showerror("Error", "Card number must be 16 digits!")
                    return

                try:
                    amt = float(amt)
                    if amt <= 0 :
                        messagebox.showerror("Error", "Enter a valid amount greater than 0!")
                        return
                except ValueError:
                    messagebox.showerror("Error", "Enter a valid numeric amount!")
                    return

                if scdno == rcdno:
                    messagebox.showerror("Error", "Sender and Receiver cannot be the same card!")
                    return

                try:
                    conn = get_conn()
                    a = conn.cursor()

                    #Verify Sender
                    a.execute("SELECT balance FROM customers WHERE card_no = %s", (scdno,))
                    sender = a.fetchone()

                    if not sender:
                        messagebox.showinfo("Info", "Sender Card not found!.")
                        return
                
                    if sender[0] < amt:
                        messagebox.showerror("Error", f"Insufficient balance! Current balance: ₹{sender[0]}.")
                        return

                    #Verify Receiver
                    a.execute("SELECT balance FROM customers WHERE card_no = %s", (rcdno,))
                    receiver = a.fetchone()

                    if not receiver:
                        messagebox.showinfo("Info", "Receiver Card not found!.")
                        return

                    # Deduct from sender
                    new_sender_balance = sender[0] - amt
                    a.execute("UPDATE customers SET balance = %s WHERE card_no = %s", (new_sender_balance, scdno))

                    # Add to receiver
                    new_receiver_balance = receiver[0] + amt
                    a.execute("UPDATE customers SET balance = %s WHERE card_no = %s", (new_receiver_balance, rcdno))

                    # Record transaction
                    a.execute("INSERT INTO transactions (card_no, type, amount, date, receiver_card_no, selected_bank) VALUES(%s, %s, %s, NOW(), %s, %s)", (scdno, 'transfer sent', amt, rcdno, bank))
                    a.execute("INSERT INTO transactions (card_no, type, amount, date,receiver_card_no, selected_bank) VALUES(%s, %s, %s, NOW(), %s, %s)", (rcdno, 'transfer received', amt, scdno, bank))
                    conn.commit()
                    messagebox.showinfo("Success", f"₹{amt} transferred successfully!")

                    # Clear fields
                    scardno.set("")
                    amount.set("")
                    rcardno.set("")
                
                except Exception as e:
                    if 'conn' in locals():
                        conn.rollback()
                    messagebox.showerror("Error", f"Transaction Failed: {e}")
                finally:
                    if 'conn' in locals():
                        conn.close()
                

            #Heading
            frame = Frame(tran_win, height = 60, bg = "#1E3A8A", bd = 8, relief = RIDGE).pack(side = "top",fill = X)
            lb = Label(tran_win, text = f"Transfer Cash via {selected_bank.get()}",font = ("Bell MT", 24, "bold"), bg = '#1E3A8A', fg = '#FFFFFF').place(x = 60,y = 8)

            #Sender Card No.
            sender_card_label = Label(tran_win, text = "Enter Sender Card Number : ",font = ("Bell MT", 12), bg = "#F5F7FA").place(x = 60, y = 70)
            scardno = StringVar()
            sender_card_txt = Entry(tran_win, textvariable = scardno)
            sender_card_txt.place(x = 270, y =75)

            #Amount
            amt_label = Label(tran_win, text = "Enter Amount : ",font = ("Bell MT", 12), bg = "#F5F7FA").place(x = 60, y = 100)
            amount = StringVar()
            amt_txt = Entry(tran_win, textvariable = amount)
            amt_txt.place(x = 270, y =105)

            #Receiver Card No.
            receiver_card_label = Label(tran_win, text = "Enter Receiver Card Number. : ",font = ("Bell MT", 12), bg = "#F5F7FA").place(x = 60, y = 130)
            rcardno = StringVar()
            receiver_card_txt = Entry(tran_win, textvariable = rcardno)
            receiver_card_txt.place(x = 270, y = 135)
    
            #Submit
            sub_btn = Button(tran_win, text = "Transfer", command = tran,font = ("Bell MT", 10), bg = "#2563EB", fg = "#FFFFFF").place(x = 300, y = 165)

        #Heading
        frame = Frame(op_win, height = 60, bg = "#1E3A8A", bd = 8, relief = RIDGE).pack(side = "top",fill = X)
        lb = Label(op_win, text = "Select the Bank", font = ("Bell MT", 24, "bold"), bg = '#1E3A8A', fg = '#FFFFFF').place(x = 110,y = 8)

        #BANK TYPE
        bank_btn1 = Button(op_win, text = "HDFC", width=15, font = ("Bell MT", 14), command = lambda: op("HDFC"), bg = "#2563EB", fg = "#FFFFFF").place(x = 30, y = 80)

        bank_btn2 = Button(op_win, text = "STATE", width=15, font = ("Bell MT", 14), command = lambda: op("STATE"), bg = "#2563EB", fg = "#FFFFFF").place(x = 240, y = 80)

        bank_btn3 = Button(op_win, text = "PNB", width=15, font = ("Bell MT", 14), command = lambda: op("PNB"), bg = "#2563EB", fg = "#FFFFFF").place(x = 30, y = 140)

        bank_btn4 = Button(op_win, text = "ICICI", width=15, font = ("Bell MT", 14), command = lambda: op("ICICI"), bg = "#2563EB", fg = "#FFFFFF").place(x = 240, y = 140)

    #Heading
    frame = Frame(win, height = 70, bg = "#1E3A8A", bd = 8, relief = RIDGE)
    frame.pack(side = "top",fill = X)
    lb = Label(win, text = "Admin Main Menu", font = ("Bell MT", 28, "bold"), bg = '#1E3A8A', fg = '#FFFFFF')
    lb.place(x = 140,y = 10)

    #Options
    deposit_btn = Button(win, text = "Deposit Cash", width=19, font = ("Bell MT", 16), command = deposit, bg = "#FFFFFF").place(x = 30, y = 85)

    ministate_btn = Button(win, text = "Mini Statement", width=19, font = ("Bell MT", 16), command = ministate, bg = "#FFFFFF").place(x = 290, y = 85)

    withdraw_btn = Button(win, text = "Withdraw Cash", width=19, font = ("Bell MT", 16), command = withdraw, bg = "#FFFFFF").place(x = 30, y = 145)

    fastcash_btn = Button(win, text = "Fast Cash", width=19, font = ("Bell MT", 16), command = fastcash, bg = "#FFFFFF").place(x = 290, y = 145)

    balenq_btn = Button(win, text = "Balance Enquiry", width=19, font = ("Bell MT", 16), command = balenq, bg = "#FFFFFF").place(x = 30, y = 205)

    changepin_btn = Button(win, text = "Change Pin", width=19, font = ("Bell MT", 16), command = changepin, bg = "#FFFFFF").place(x = 290, y = 205)

    transferfund_btn = Button(win, text = "Transfer Fund", width=19, font = ("Bell MT", 16), command = transferfund, bg = "#FFFFFF").place(x = 30, y = 265)

    updcust_btn = Button(win, text = "Update Customer Info", width=19, font = ("Bell MT", 16), command = upd_cust, bg = "#FFFFFF").place(x = 290, y = 265)

    view_cust_btn = Button(win, text = "View Customers", width=19, font = ("Bell MT", 16), command = view_cust, bg = "#FFFFFF").place(x = 30, y = 325)

    add_rem_btn = Button(win, text = "Add/Remove Customer", width=19, font = ("Bell MT", 16), command = add_rem_cust, bg = "#FFFFFF").place(x = 290, y = 325)

    
    '''
    btn1 = Button(win, text = "Customer Menu", width=15, height = 2, font = ("Bell MT", 16), command = customer_menu, bg = "#FFFFFF")
    btn1.place(x = 35, y = 85)

    btn2 = Button(win, text = "View Customers", width=15, height = 2, font = ("Bell MT", 16), command = view_cust, bg = "#FFFFFF")
    btn2.place(x = 295, y = 85)

    btn3 = Button(win, text = "Add/Remove Customer", width=15, height = 2, font = ("Bell MT", 16), command = add_rem_cust, bg = "#FFFFFF")
    btn3.place(x = 35, y = 165)

    btn4 = Button(win, text = "Update Customer Info", width=15, height = 2, font = ("Bell MT", 16), command = upd_cust, bg = "#FFFFFF")
    btn4.place(x = 295, y = 165)

    btn5 = Button(win, text = "Generate Reports", width=15, height = 2, font = ("Bell MT", 16), command = gen_repo, bg = "#FFFFFF")
    btn5.place(x = 35, y = 245)

    btn6 = Button(win, text = "Search/Lookup", width=15, height = 2, font = ("Bell MT", 16), command = search, bg = "#FFFFFF")
    btn6.place(x = 295, y = 245)
    '''

