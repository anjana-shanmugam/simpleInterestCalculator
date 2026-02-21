from tkinter import*

root=Tk()
root.title("simple interest calculator")
root.geometry("600x800")

Label(root, text="Enter principal amount:").pack()
user_principal = Entry(root)
user_principal.pack()

Label(root, text="Enter interest rate (%):").pack()
user_rate = Entry(root)
user_rate.pack()

Label(root, text="Enter time period (years):").pack()
user_time = Entry(root)
user_time.pack()

result_label = Label(root, text="")
result_label.pack()

def calculate():
    principal = float(user_principal.get())
    rate = float(user_rate.get())
    time = float(user_time.get())
    simple_interest = principal * rate * time / 100
    result_label.config(text=f"Simple Interest is: {simple_interest}")


btn=Button(root,text="calculate",bg="pink",fg="white",command=calculate)
btn.pack(pady=20)

root.mainloop()