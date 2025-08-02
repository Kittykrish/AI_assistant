from tkinter import*
from PIL import Image,ImageTk
import speech_to_text
import action
root=Tk()
root.title("AI_Human")
# for width and height
root.geometry("550x675")
# dont want resize of window for that
root.resizable(False,False)
# for background color
root.config(bg="#6FbFAF")

# implementing ask function

def ask():
    user_val= speech_to_text.speech_to_text()
    bot_val=action.action(user_val)
    text.insert(END,'user---->'+user_val+"\n")
    if bot_val !=None:
        text.insert(END,"BOT---->"+str(bot_val)+"\n")
    if bot_val == "ok sir":
        root.destroy()
    
    
# implementing send function

def send():
    send_text=entry.get()
    bot= action.action(send_text)
    text.insert(END,'user---->'+send+"\n")
    if bot!=None:
        text.insert(END,"BOT---->"+str(bot)+"\n")
    if bot == "ok sir":
        root.destroy()
    
    
# implementing delete funtion
def delete_text():
    text.delete('1.0',"end")

# Frame

frame = LabelFrame(root,padx=100, pady=7,borderwidth=3,relief="raised")
frame.config(bg="#6FbFAF")
frame.grid(row=0,column=1,padx=55,pady=10)

# Adding text inside Frame

text_label= Label(frame,text="AI Human",font=("comic sans ms",14,"bold"),bg="#ffffff")
text_label.grid(row=0,column=0,padx=20,pady=10)

# adding image tkinter wont support png and jpg for that install
# pip install pillow (it support all types of images)

image=ImageTk.PhotoImage(Image.open("image/images.jpg"))
image_label=Label(frame,image=image)
image_label.grid(row=1,column=0,pady=10)


# adding some text after frame

text= Text(root,font=('courier 10 bold'),bg="#6FbFAF")
text.grid(row=2,column=0)
text.place(x=100,y=375,width=375,height=100)

# Entry text

entry= Entry(root,justify=CENTER)
entry.place(x=100,y=500,width=350,height=30)


# Buttons

# button1

button1=Button(root,text="ASK",bg="#356676",pady=16,padx=40,borderwidth=3,relief=SOLID,command=ask)
button1.place(x=70,y=575)

# button2
button2=Button(root,text="SEND",bg="#356676",pady=16,padx=40,borderwidth=3,relief=SOLID,command=send)
button2.place(x=400,y=575)

# button3
button3=Button(root,text="DELETE",bg="#356676",pady=16,padx=40,borderwidth=3,relief=SOLID,command=delete_text)
button3.place(x=225,y=575)

 




root.mainloop()