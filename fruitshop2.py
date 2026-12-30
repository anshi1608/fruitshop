from tkinter import *

window=Tk()
window.geometry("600x600")
window.title("fruit shop")
window.config(background="light blue")

heading = Label(window, text="fruit shopping", font=("arial", 30))
heading.place(x=200, y= 50)

fruit = Label(window, text="select fruit", font=("arial", 15))
fruit.place(x=100, y=175)

fruittype = Spinbox(window, values=("mango", "strawberry", "banana", "watermelon"), font=("arial", 15))
fruittype.place(x=200, y=175)

quantity = Label(window, text="select quantity", font=("arial", 15))
quantity.place(x=100, y=225)

number = Spinbox(window, values=(1, 2, 3, 4, 5), font=("arial",15))
number.place(x=240, y= 225)

def display():
    fruitoutput = fruittype.get()
    amountoutput = int(number.get())
    if fruitoutput == "mango":
        foodprice = 2
    elif fruitoutput == "strawberry":
        foodprice = 3
    elif fruitoutput == "banana":
        foodprice = 1.50
    elif fruitoutput == "watermelon":
        foodprice = 4.50
    price = foodprice * amountoutput
    priceoutput.config (text="your price is $" + str(price))
    

    
button = Button(window, text="display", font=("arial", 10), command=(display))
button.place(x=200, y=410)
priceoutput = Label(window, text="", font=("arial",20))
priceoutput.place(x=200, y= 440)


window = mainloop()

