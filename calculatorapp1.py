
import tkinter

button_values = [
    ["AC", "1/x", "+/-", "\u232B"],
    ["x\u00B2", "x\u00B3", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "√", "="]
]

right_symbols = ["÷", "×", "-", "+", "="]
top_symbols = ["AC", "1/x", "+/-", "\u232B", "x\u00B2", "x\u00B3", "%"]

row_count = len(button_values)
column_count = len(button_values[0])

color_lightgray = "#D4D4D2"
color_black = "#1C1C1C"
color_orange = "#FF9500"
color_white = "white"
color_darkgray = "#505050"

window = tkinter.Tk()
window.title("Calculator")
window.resizable(False, False)

frame = tkinter.Frame(window)
label = tkinter.Label(frame, text="0", foreground=color_white, background=color_black, font=("Arial", 40),
                      anchor = "e", width= column_count)
label.grid(row=0, column=0, columnspan= column_count, sticky="we")

for row in range(row_count):
    for column in range(column_count):
        value = button_values[row][column]
        button = tkinter.Button(frame, text= value, font= ("Arial", 20), width= column_count -1, height=1,
                                command= lambda value = value:button_clicked(value))
        if value in right_symbols:
            button.configure(background=color_black, foreground=color_white)
        elif value in top_symbols:
            button.configure(background=color_darkgray, foreground=color_white)
        else:
            button.configure(background=color_lightgray, foreground=color_white)
        button.grid(row=row+1, column=column)

frame.pack()

A = 0
operator = None
B = None

def clear_all():
    global A, operator, B
    A = "0"
    operator = None
    B = None
def remove_zero_decimal(num):
    if num % 1 == 0:
        num = int(num)
    return str(num)

def button_clicked(value):
    global right_symbols, top_symbols, label, A, operator, B

    if value in right_symbols:
        if value == "=":
            if A is not None and operator is not None:
                B= label["text"]
                numA = float(A)
                numB = float(B)

                if operator == "+":
                    label["text"] = remove_zero_decimal((numA + numB))
                elif operator == "-":
                    label["text"] = remove_zero_decimal((numA - numB))
                elif operator == "×":
                    label["text"] = remove_zero_decimal((numA * numB))
                elif operator == "÷":
                    if numB == 0:
                        label["text"] = "Error"
                    else:
                        label["text"] = remove_zero_decimal((numA / numB))

                clear_all()
        elif value in "÷×-+":
            if operator is None:
                A = label["text"]
                label["text"] = "0"
                B = "0"

                operator = value
    elif value in top_symbols:
        if value == "AC":
            clear_all()
            label["text"]="0"

        elif value == "+/-":
            result = float(label["text"]) * -1
            label["text"] = remove_zero_decimal(result)

        elif value == "%":
            result = float(label["text"]) /100
            label["text"] = remove_zero_decimal(result)

        elif value == "\u232B":
            if label["text"] != "0":
                label["text"] = label["text"][:-1]
                if label["text"] == "":
                    label["text"] = "0"
        elif value == "x\u00B2":
            result = float(label["text"]) ** 2
            label["text"] = remove_zero_decimal(result)

        elif value == "x\u00B3":
            result = float(label["text"]) ** 3
            label["text"] = remove_zero_decimal(result)

        elif value == "1/x":
            num = float(label["text"])
            if num != 0:
                result = 1/num
                label["text"] = remove_zero_decimal(result)
            else:
                label["text"] = "Error"

    else:
        if value in "1234567890":
            if label["text"]=="0" or label["text"]=="Error":
                label["text"] = value
            else:
                label["text"] += value

        elif value == ".":
            if value not in label["text"]:
                label["text"] += value

        elif value == "√":
            result = float(label["text"]) ** .5
            label["text"] = remove_zero_decimal(result)

def key_pressed(event):
    key = event.char

    if key in "1234567890":
        button_clicked(key)

    elif key in "/*-+":
        if key == "/":
            button_clicked("÷")
        elif key == "*":
            button_clicked("×")
        elif key == "-":
            button_clicked("-")
        else:
            button_clicked("+")

    elif key == "\x08":
        button_clicked("\u232B")

    elif key == "=" or key == "\r":
        button_clicked("=")

    elif key == ".":
        button_clicked(".")

window.bind("<Key>", lambda event: key_pressed(event))

window.update()
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = int((screen_width / 2) - (window_width / 2))
window_y = int((screen_height / 2) - (window_height / 2))

window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

window.mainloop()




