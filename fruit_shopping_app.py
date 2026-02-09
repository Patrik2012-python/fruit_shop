from tkinter import *

#this will create output window
window = Tk()

#a title for the window
window.title('fruit shop')
#window size
window.geometry('900x600')
#bg color
window.configure(bg='white')

def get_fruit():
    fruit=fruit_chooser.get()
    print('The selected fruit is',fruit)
    return fruit

def get_quantity():
    quantity=fruit_quantity.get()
    print('the amount you selected is',quantity)
    return quantity

def price_calculator():
    fruit=get_fruit()
    quantity=int(get_quantity())
    total_price2=quantity*0.42
    print('the price of your order is',total_price2,('$'))
    total_price.config(text=str(total_price2)+'£')



heading= Label(window,text='Fruit shop',bg='sky blue',width=40,font=('Ariel',20))
heading.place(x=150,y=50)

fruit_chooser_instruction= Label(window,text='select the fruit',width=18,font=('Ariel',16))
fruit_chooser_instruction.place(x=60,y=140)
fruit_chooser= Spinbox(window,width=20,bg='grey',font=('Ariel',20),values=('Banana','apple','orange','cherry','plum','mango','lichi','blueberry','strawberry','raspberry','grape','watermelon','elderberry'))
fruit_chooser.place(x=50,y=190)

fruit_quantity_instruction= Label(window,text='select the amount',width=18,font=('Ariel',16))
fruit_quantity_instruction.place(x=600,y=140)
fruit_quantity= Spinbox(window,width=20,bg='grey',font=('Ariel',20),values=(1,2,3,4,5,6,7,8,9,10))
fruit_quantity.place(x=530,y=190)

submit= Button(window,text='Buy',bg='light green',width=20,font=('Ariel',20),command= price_calculator)
submit.place(x=270,y=300)

total_price= Label(window,text='',bg='sky blue',width=13,font=('Ariel',60))
total_price.place(x=140,y=450)





window.mainloop()