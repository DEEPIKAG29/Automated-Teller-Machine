from tkinter import *
import pymysql
import pymysql.cursors
from tkinter import messagebox

def customer_main_page_window(result):
    win = Toplevel()
    win.title("Welcome to the Customer Main Page")
    win.geometry("460x330")
    win.resizable(False,False)
    win.config(bg = "#F5F7FA")

    cardno = result[1]

    def get_conn():
        return pymysql.connect(
        host = 'localhost',
        user = 'root',
        password = '',
        db = 'deepika3'
        )

    def authenticate(cursor, cardno, pinno):
        cursor.execute("SELECT pin, balance FROM customers WHERE card_no = %s",(cardno,))
        row = cursor.fetchone()

        if not row:
            return None, "Card Number does not exist."

        if row[0] != pinno:
            return None, "Incorrect PIN."
    
        return row, None

    def deposit():
        dep_win = Toplevel()
        dep_win.title("Welcome to the Deposit Cash Page")
        dep_win.geometry("460x235")
        dep_win.resizable(False,False)
        dep_win.config(bg = "#F5F7FA")

        def dep():
            cdno = cardno.get().strip()
            pin = pinno.get().strip()
            amt = amount.get().strip()
        
            if not cdno or not pin or not amt:
                messagebox.showerror("Error", "All fields are required!")
                return

            if len(cdno) != 16:
                messagebox.showerror("Error", "Card number must be 16 digits!")
                return
        
            if not pin.isdigit() or len(pin) < 4:
                messagebox.showerror("Error", "PIN must be at least 4 digits numeric!")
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
                row, error = authenticate(a, cdno, pin)
                if error:
                    messagebox.showerror("Error", error)
                    return
            
                current_balance = row[1]
                new_balance = current_balance + amt

                #update balance
                a.execute("UPDATE customers SET balance = %s WHERE card_no = %s", (new_balance,cdno))

                #insert into transactions
                a.execute("INSERT INTO transactions (card_no, type, amount, date) VALUES(%s, %s, %s, NOW())", (cdno, 'deposit', amt))

                conn.commit()
                messagebox.showinfo("Success", f"₹{amt} deposited successfully!\nNew Balance: ₹{new_balance}")
                cardno.set("")
                pinno.set("")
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
        cardno = StringVar(value=result[1])
        card_txt = Entry(dep_win, textvariable = cardno)
        card_txt.place(x = 250, y =75)

        #Pin 
        pin_label = Label(dep_win, text = "Enter Pin : " ,font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 100)
        pinno = StringVar()
        pin_txt = Entry(dep_win, textvariable = pinno, show = "*")
        pin_txt.place(x = 250, y =105)

        #Amount
        amt_label = Label(dep_win, text = "Enter Amount : ",font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 130)
        amount = StringVar()
        amt_txt = Entry(dep_win, textvariable = amount)
        amt_txt.place(x = 250, y = 135)
    
        #Submit
        sub_btn = Button(dep_win, text = "Deposit", command = dep ,font = ("Bell MT", 10), bg = "#2563EB", fg = "#FFFFFF").place(x = 200, y = 175)


    def ministate():
        mini_win = Toplevel()
        mini_win.title("Welcome to the Mini Statement Page")
        mini_win.geometry("460x200")
        mini_win.resizable(False,False)
        mini_win.config(bg = "#F5F7FA")

        def mini():
            cdno = cardno.get().strip()
            pin = pinno.get().strip()
        
            if not cdno or not pin :
                messagebox.showerror("Error", "All fields are required!")
                return

            if len(cdno) != 16:
                messagebox.showerror("Error", "Card number must be 16 digits!")
                return
        
            if not pin.isdigit() or len(pin) < 4:
                messagebox.showerror("Error", "PIN must be at least 4 digits numeric!")
                return

            try:
                conn = get_conn()
                a = conn.cursor()
            
                # Authenticate user
                row, error = authenticate(a, cdno, pin)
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
                    pinno.set("")
                
            except Exception as e:
                conn.rollback()
                messagebox.showerror("Error", f"Could not fetch mini statement: {e}")
            finally:
                conn.close()
                
        #Heading
        frame = Frame(mini_win, height = 60, bg = "#1E3A8A", bd = 8, relief = RIDGE).pack(side = "top",fill = X)
        lb = Label(mini_win, text = "Mini Statement",font = ("Bell MT", 24, "bold"), bg = '#1E3A8A', fg = '#FFFFFF').place(x = 130,y = 8)

        #Card No.
        card_label = Label(mini_win, text = "Enter Card Number : ",font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 70)
        cardno = StringVar(value=result[1])
        card_txt = Entry(mini_win, textvariable = cardno)
        card_txt.place(x = 250, y =75)

        #Pin 
        pin_label = Label(mini_win, text = "Enter Pin : " ,font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 100)
        pinno = StringVar()
        pin_txt = Entry(mini_win, textvariable = pinno, show = "*")
        pin_txt.place(x = 250, y =105)
    
        #Submit
        sub_btn = Button(mini_win, text = "Show", command = mini ,font = ("Bell MT", 10), bg = "#2563EB", fg = "#FFFFFF").place(x = 200, y = 140)

    def withdraw():
        wid_win = Toplevel()
        wid_win.title("Welcome to the Withdraw Cash Page")
        wid_win.geometry("460x235")
        wid_win.resizable(False,False)
        wid_win.config(bg = "#F5F7FA")

        def wid():
            cdno = cardno.get().strip()
            pin = pinno.get().strip()
            amt = amount.get().strip()
        
            if not cdno or not pin or not amt:
                messagebox.showerror("Error", "All fields are required!")
                return

            if len(cdno) != 16:
                messagebox.showerror("Error", "Card number must be 16 digits!")
                return
        
            if not pin.isdigit() or len(pin) < 4:
                messagebox.showerror("Error", "PIN must be at least 4 digits numeric!")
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
                row, error = authenticate(a, cdno, pin)
                if error:
                    messagebox.showerror("Error", error)
                    return
            
                current_balance = row[1]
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
                pinno.set("")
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
        cardno = StringVar(value=result[1])
        card_txt = Entry(wid_win, textvariable = cardno)
        card_txt.place(x = 250, y =75)

        #Pin 
        pin_label = Label(wid_win, text = "Enter Pin : " ,font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 100)
        pinno = StringVar()
        pin_txt = Entry(wid_win, textvariable = pinno, show = "*")
        pin_txt.place(x = 250, y =105)

        #Amount
        amt_label = Label(wid_win, text = "Enter Amount : ",font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 130)
        amount = StringVar()
        amt_txt = Entry(wid_win, textvariable = amount)
        amt_txt.place(x = 250, y = 135)
    
        #Submit
        sub_btn = Button(wid_win, text = "Withdraw", command = wid ,font = ("Bell MT", 10), bg = "#2563EB", fg = "#FFFFFF").place(x = 200, y = 175)

    def fastcash():
        fcash_win = Toplevel()
        fcash_win.title("Welcome to the Fast Cash Page")
        fcash_win.geometry("460x235")
        fcash_win.resizable(False,False)
        fcash_win.config(bg = "#F5F7FA")

        def fcash(amt):
            cdno = cardno.get().strip()
            pin = pinno.get().strip()

            if not cdno or not pin:
                messagebox.showerror("Error", "All fields are required!")
                return

            if len(cdno) != 16:
                messagebox.showerror("Error", "Card number must be 16 digits!")
                return
        
            if not pin.isdigit() or len(pin) < 4:
                messagebox.showerror("Error", "PIN must be at least 4 digits numeric!")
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
                row, error = authenticate(a, cdno, pin)
                if error:
                    messagebox.showerror("Error", error)
                    return

                current_balance = row[1]
                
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
                pinno.set("")
            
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
        cardno = StringVar(value=result[1])
        card_txt = Entry(fcash_win, textvariable = cardno)
        card_txt.place(x = 250, y =75)

        #Pin 
        pin_label = Label(fcash_win, text = "Enter Pin : " ,font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 100)
        pinno = StringVar()
        pin_txt = Entry(fcash_win, textvariable = pinno, show = "*")
        pin_txt.place(x = 250, y =105)

    
        #₹500
        btn1 = Button(fcash_win, text = "₹500", width = 5, command = lambda: fcash(500) ,font = ("Bell MT", 12)).place(x = 70, y = 140)

        #₹1,000
        btn2 = Button(fcash_win, text = "₹1,000", width = 5, command = lambda: fcash(1000) ,font = ("Bell MT", 12)).place(x = 150, y = 140)

        #₹2,000
        btn3 = Button(fcash_win, text = "₹2,000", width = 5, command = lambda: fcash(2000) ,font = ("Bell MT", 12)).place(x = 230, y = 140)

        #₹5,000
        btn4 = Button(fcash_win, text = "₹5,000", width = 5, command = lambda: fcash(5000) ,font = ("Bell MT", 12)).place(x = 310, y = 140)

    def balenq():
        bal_win = Toplevel()
        bal_win.title("Welcome to the Balance Enquiry Page")
        bal_win.geometry("460x205")
        bal_win.resizable(False,False)
        bal_win.config(bg = "#F5F7FA")

        def bal():
            cdno = cardno.get().strip()
            pin = pinno.get().strip()
        
            if not cdno or not pin:
                messagebox.showerror("Error", "All fields are required!")
                return
        
            if len(cdno) != 16:
                messagebox.showerror("Error", "Card number must be 16 digits!")
                return
        
            if not pin.isdigit() or len(pin) < 4:
                messagebox.showerror("Error", "PIN must be at least 4 digits numeric!")
                return
    
            try:
                conn = get_conn()
                a = conn.cursor()
            
                # Authenticate user
                row, error = authenticate(a, cdno, pin)
                if error:
                    messagebox.showerror("Error", error)
                    return
            
                messagebox.showinfo("Balance", f"Current Balance: ₹{row[1]}")
                cardno.set("")
                pinno.set("")
        
            except Exception as e:
                if 'conn' in locals():
                    conn.rollback()
                messagebox.showerror("Error", f"Could not fetch balance: {e}")
            finally:
                if 'conn' in locals():
                    conn.close()


        #Heading
        frame = Frame(bal_win, height = 60, bg = "#1E3A8A", bd = 8, relief = RIDGE).pack(side = "top",fill = X)
        lb = Label(bal_win, text = "Balance Enquiry",font = ("Bell MT", 24, "bold"), bg = '#1E3A8A', fg = '#FFFFFF').place(x = 130,y = 8)

        #Card No.
        card_label = Label(bal_win, text = "Enter Card Number : ",font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 70)
        cardno = StringVar(value=result[1])
        card_txt = Entry(bal_win, textvariable = cardno)
        card_txt.place(x = 250, y =75)

        #Pin 
        pin_label = Label(bal_win, text = "Enter Pin : " ,font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 100)
        pinno = StringVar()
        pin_txt = Entry(bal_win, textvariable = pinno, show = "*")
        pin_txt.place(x = 250, y =105)
    
        #Submit
        sub_btn = Button(bal_win, text = "Balance", command = bal ,font = ("Bell MT", 10), bg = "#2563EB", fg = "#FFFFFF").place(x = 200, y = 145)

    def changepin():
        cpin_win = Toplevel()
        cpin_win.title("Welcome to the Change Pin Page")
        cpin_win.geometry("460x260")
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
                row, error = authenticate(a, cdno, oldpin)
                if error:
                    messagebox.showerror("Error", error)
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
        cardno = StringVar(value=result[1])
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
        op_win.geometry("460x220")
        op_win.resizable(False,False)
        op_win.config(bg = "#F5F7FA")

        selected_bank = StringVar()
        
        def op(bank_name):
            selected_bank.set(bank_name)
            bank = selected_bank.get()
            tran_win = Toplevel()
            tran_win.title("Welcome to the Transfer Cash Page")
            tran_win.geometry("460x300")
            tran_win.resizable(False,False)
            tran_win.config(bg = "#F5F7FA")
        
            def tran():
                scdno = scardno.get().strip()
                pin = pinno.get().strip()
                amt = amount.get().strip()
                rcdno = rcardno.get().strip()

                if not scdno or not pin or not amt or not rcdno:
                    messagebox.showerror("Error", "All fields are required!")
                    return
                if len(scdno) != 16 or len(rcdno) != 16:
                    messagebox.showerror("Error", "Card number must be 16 digits!")
                    return
        
                if not pin.isdigit() or len(pin) < 4:
                    messagebox.showerror("Error", "PIN must be at least 4 digits numeric!")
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
                    a.execute("SELECT balance, pin FROM customers WHERE card_no = %s", (scdno,))
                    sender = a.fetchone()

                    if not sender:
                        messagebox.showinfo("Info", "Sender Card not found!.")
                        return
                
                    if sender[1] != pin:
                        messagebox.showerror("Error", "Incorrect PIN.")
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
                    pinno.set("")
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
            scardno = StringVar(value=result[1])
            sender_card_txt = Entry(tran_win, textvariable = scardno)
            sender_card_txt.place(x = 270, y =75)

            #Pin 
            pin_label = Label(tran_win, text = "Enter Pin : " ,font = ("Bell MT", 12), bg = "#F5F7FA").place(x = 60, y = 100)
            pinno = StringVar()
            pin_txt = Entry(tran_win, textvariable = pinno, show = "*")
            pin_txt.place(x = 270, y =105)

            #Amount
            amt_label = Label(tran_win, text = "Enter Amount : ",font = ("Bell MT", 12), bg = "#F5F7FA").place(x = 60, y = 130)
            amount = StringVar()
            amt_txt = Entry(tran_win, textvariable = amount)
            amt_txt.place(x = 270, y = 135)

            #Receiver Card No.
            receiver_card_label = Label(tran_win, text = "Enter Receiver Card Number. : ",font = ("Bell MT", 12), bg = "#F5F7FA").place(x = 60, y = 160)
            rcardno = StringVar()
            receiver_card_txt = Entry(tran_win, textvariable = rcardno)
            receiver_card_txt.place(x = 270, y = 165)
    
            #Submit
            sub_btn = Button(tran_win, text = "Transfer", command = tran,font = ("Bell MT", 10), bg = "#2563EB", fg = "#FFFFFF").place(x = 200, y = 195)

        #Heading
        frame = Frame(op_win, height = 60, bg = "#1E3A8A", bd = 8, relief = RIDGE).pack(side = "top",fill = X)
        lb = Label(op_win, text = "Select the Bank", font = ("Bell MT", 24, "bold"), bg = '#1E3A8A', fg = '#FFFFFF').place(x = 110,y = 8)

        #BANK TYPE
        bank_btn1 = Button(op_win, text = "HDFC", width=15, font = ("Bell MT", 14), command = lambda: op("HDFC"), bg = "#2563EB", fg = "#FFFFFF").place(x = 30, y = 80)

        bank_btn2 = Button(op_win, text = "STATE", width=15, font = ("Bell MT", 14), command = lambda: op("STATE"), bg = "#2563EB", fg = "#FFFFFF").place(x = 240, y = 80)

        bank_btn3 = Button(op_win, text = "PNB", width=15, font = ("Bell MT", 14), command = lambda: op("PNB"), bg = "#2563EB", fg = "#FFFFFF").place(x = 30, y = 140)

        bank_btn4 = Button(op_win, text = "ICICI", width=15, font = ("Bell MT", 14), command = lambda: op("ICICI"), bg = "#2563EB", fg = "#FFFFFF").place(x = 240, y = 140)



    def updcont():
        upd_win = Toplevel()
        upd_win.title("Welcome to the Update Contact Page")
        upd_win.geometry("460x280")
        upd_win.resizable(False,False)
        upd_win.config(bg = "#F5F7FA")

        def upd():
            cdno = cardno.get().strip()
            pin = pinno.get().strip()
            oldcont = oldcontact.get().strip()
            newcont = newcontact.get().strip()
            renewcont = renewcontact.get().strip()
        
            if not cdno or not pin or not oldcont or not newcont or not renewcont:
                messagebox.showerror("Error", "All fields are required!")
                return
        
            if len(cdno) != 16:
                messagebox.showerror("Error", "Card number must be 16 digits!")
                return
        
            if not pin.isdigit() or len(pin) < 4:
                messagebox.showerror("Error", "PIN must be at least 4 digits numeric!")
                return
        
            try:
                conn = get_conn()
                a = conn.cursor()
            
                # Authenticate user
                auth_row, error = authenticate(a, cdno, pin)
                if error:
                    messagebox.showerror("Error", error)
                    return

                a.execute("SELECT contact FROM customers WHERE card_no = %s", (cdno,))
                row = a.fetchone()
            
                if not oldcont.isdigit() or len(oldcont) != 10:
                    messagebox.showerror("Error", "Contact must be 10 digits numeric!")
                    return

                if row[0] != oldcont:
                    messagebox.showerror("Error", "Incorrect Old Contact.")
                    return
            
                if len(newcont) != 10 :
                    messagebox.showerror("Error", "New Number must be 10 digits and numeric!")
                    return
            
                if len(renewcont) != 10 :
                    messagebox.showerror("Error", "Re New Number must be 10 digits and numeric!")
                    return

                if newcont != renewcont:
                    messagebox.showerror("Error", "New Contact does not match!")
                    return

                if newcont == oldcont:
                    messagebox.showerror("Error", "New Contact cannot be same as old Contact!")
                    return

                # Update contact
                a.execute("UPDATE customers SET contact = %s WHERE card_no = %s", (newcont,cdno))
                conn.commit()
                
                messagebox.showinfo("Success", f"Contact updated successfully!")
            
                # Clear fields
                cardno.set("")
                pinno.set("")
                oldcontact.set("")
                newcontact.set("")
                renewcontact.set("")
                
            except Exception as e:
                if 'conn' in locals():
                    conn.rollback()
                messagebox.showerror("Error", f"Failed to update contact: {e}")
            finally:
                if 'conn' in locals():
                    conn.close()


        #Heading
        frame = Frame(upd_win, height = 60, bg = "#1E3A8A", bd = 8, relief = RIDGE).pack(side = "top",fill = X)
        lb = Label(upd_win, text = "Update Contact",font = ("Bell MT", 24, "bold"), bg = '#1E3A8A', fg = '#FFFFFF').place(x = 130,y = 8)

        #Card No.
        card_label = Label(upd_win, text = "Enter Card Number : ",font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 70)
        cardno = StringVar(value=result[1])
        card_txt = Entry(upd_win, textvariable = cardno)
        card_txt.place(x = 280, y =75)

        #Pin 
        pin_label = Label(upd_win, text = "Enter Pin : " ,font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 100)
        pinno = StringVar()
        pin_txt = Entry(upd_win, textvariable = pinno, show = "*")
        pin_txt.place(x = 280, y =105)

        #Old Contact
        old_cont_label = Label(upd_win, text = "Enter Old Contact No.: ",font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 130)
        oldcontact = StringVar()
        old_cont_txt = Entry(upd_win, textvariable = oldcontact)
        old_cont_txt.place(x = 280, y = 135)
    
        #New Contact
        new_cont_label = Label(upd_win, text = "Enter New Contact No.: ",font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 160)
        newcontact = StringVar()
        new_cont_txt = Entry(upd_win, textvariable = newcontact)
        new_cont_txt.place(x = 280, y = 165)
    
        #Re-Enter New Contact
        renew_cont_label = Label(upd_win, text = "Re-Enter New Contact No.: ",font = ("Bell MT", 14), bg = "#F5F7FA").place(x = 60, y = 190)
        renewcontact = StringVar()
        renew_cont_txt = Entry(upd_win, textvariable = renewcontact)
        renew_cont_txt.place(x = 280, y = 195)
    
    
        #Submit
        sub_btn = Button(upd_win, text = "Update", command = upd ,font = ("Bell MT", 10), bg = "#2563EB", fg = "#FFFFFF").place(x = 200, y = 230)
    
        
    #Heading
    frame = Frame(win, height = 70, bg = "#1E3A8A", bd = 8, relief = RIDGE).pack(side = "top",fill = X)
    main_menu_lb = Label(win, text = "Main Menu", font = ("Bell MT", 28, "bold"), bg = '#1E3A8A', fg = '#FFFFFF').place(x = 140,y = 10)

    #Options
    deposit_btn = Button(win, text = "Deposit Cash", width=15, font = ("Bell MT", 16), command = deposit, bg = "#FFFFFF").place(x = 30, y = 90)

    ministate_btn = Button(win, text = "Mini Statement", width=15, font = ("Bell MT", 16), command = ministate, bg = "#FFFFFF").place(x = 240, y = 90)

    withdraw_btn = Button(win, text = "Withdraw Cash", width=15, font = ("Bell MT", 16), command = withdraw, bg = "#FFFFFF").place(x = 30, y = 145)

    fastcash_btn = Button(win, text = "Fast Cash", width=15, font = ("Bell MT", 16), command = fastcash, bg = "#FFFFFF").place(x = 240, y = 145)

    balenq_btn = Button(win, text = "Balance Enquiry", width=15, font = ("Bell MT", 16), command = balenq, bg = "#FFFFFF").place(x = 30, y = 200)

    changepin_btn = Button(win, text = "Change Pin", width=15, font = ("Bell MT", 16), command = changepin, bg = "#FFFFFF").place(x = 240, y = 200)

    transferfund_btn = Button(win, text = "Transfer Fund", width=15, font = ("Bell MT", 16), command = transferfund, bg = "#FFFFFF").place(x = 30, y = 255)

    updcont_btn = Button(win, text = "Update Contact", width=15, font = ("Bell MT", 16), command = updcont, bg = "#FFFFFF").place(x = 240, y = 255)


