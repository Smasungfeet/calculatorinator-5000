import tkinter as tk 
#creates main window
root = tk.Tk()
root.title("calculatorinator 5000")
root.geometry("400x200")

#Entry boxes for numbers
first_number = tk.Entry(root)
first_number.grid(row=0,column=0, columnspan=2,padx=5,pady=5)

second_number = tk.Entry(root)
second_number.grid(row=0, column = 2, columnspan = 2,padx=5,pady=5)


#label to display results
result_label = tk.Label(root, text="Result will appear here")
result_label.grid(row=2,column=0,columnspan=4,pady=10)

def add():
  try:
    num1 = float(first_number.get())
    num2 = float(second_number.get())
    result_label.config(text=f"{num1 + num2}")
  except ValueError:
      result_label.config(text="Please enter valid numbers.")

def subtract():
  try:
    num1 = float(first_number.get())
    num2 = float(second_number.get())
    result_label.config(text=f"{num1 - num2}")
  except ValueError:
      result_label.config(text="Please enter valid numbers.")

def multiply():
  try:
    num1 = float(first_number.get())
    num2 = float(second_number.get())
    result_label.config(text=f"{num1 * num2}")
  except ValueError:
      result_label.config(text="Please enter valid numbers.")

def divide():
  try:
    num1 = float(first_number.get())
    num2 = float(second_number.get())
    if num2 == 0:
      result_label.config(text="Error, division by zero.")
    else:
        result_label.config(text=f"{num1 / num2}")
  except ValueError:
      result_label.config(text="Please enter valid numbers.")

#buttons
addition = tk.Button(root,text = "+",command = add)
addition.grid(row=1, column=0)

subtraction = tk.Button(root, text="-", command = subtract)
subtraction.grid(row=1, column=1)

multiplication = tk.Button(root, text="x", command = multiply)
multiplication.grid(row=1, column=2)

division = tk.Button(root, text= "/", command = divide)
division.grid(row=1, column=3)

root.mainloop()
