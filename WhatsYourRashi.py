from tkinter import *
from datetime import datetime

root = Tk()
root.title("Whats Your Rashi")
root.geometry("800x600+350+80")
root.configure(bg="#f4f6f9")  


header_font = ("Arial", 32, "bold")
label_font = ("Arial", 22, "bold")
entry_font = ("Arial", 22)
button_font = ("Arial", 20, "bold")
msg_font = ("Arial", 24, "bold")

def find_rashi():
    try:
        dob = ent_dob.get()
        birth_date = datetime.strptime(dob, "%d-%m-%Y")
        day = birth_date.day
        month = birth_date.month

        if (month == 3 and day >= 21) or (month == 4 and day <= 19):
            zodiac = "♈ Aries "
        elif (month == 4 and day >= 20) or (month == 5 and day <= 20):
            zodiac = "♉ Taurus "
        elif (month == 5 and day >= 21) or (month == 6 and day <= 20):
            zodiac = "♊ Gemini "
        elif (month == 6 and day >= 21) or (month == 7 and day <= 22):
            zodiac = "♋ Cancer "
        elif (month == 7 and day >= 23) or (month == 8 and day <= 22):
            zodiac = "♌ Leo "
        elif (month == 8 and day >= 23) or (month == 9 and day <= 22):
            zodiac = "♍ Virgo "
        elif (month == 9 and day >= 23) or (month == 10 and day <= 22):
            zodiac = "♎ Libra "
        elif (month == 10 and day >= 23) or (month == 11 and day <= 21):
            zodiac = "♏ Scorpio "
        elif (month == 11 and day >= 22) or (month == 12 and day <= 21):
            zodiac = "♐ Sagittarius "
        elif (month == 12 and day >= 22) or (month == 1 and day <= 19):
            zodiac = "♑ Capricorn "
        elif (month == 1 and day >= 20) or (month == 2 and day <= 18):
            zodiac = "♒ Aquarius"
        elif (month == 2 and day >= 19) or (month == 3 and day <= 20):
            zodiac = "♓ Pisces"
        else:
            zodiac = "Invalid Date"

        lab_msg.configure(text=f"✨ Your Rashi / Zodiac: {zodiac} ✨", fg="#0b6ef6")
    except ValueError:
        lab_msg.configure(text="❌ Please enter DOB in dd-mm-yyyy format", fg="red")


lab_header = Label(root, text="Whats Your Rashi", font=header_font, bg="#f4f6f9", fg="#333")
lab_header.pack(pady=30)


lab_dob = Label(root, text="Enter DOB", font=label_font, bg="#f4f6f9", fg="#222")
lab_dob.pack()

lab_format = Label(root, text="Format: dd-mm-yyyy", font=("Arial", 16, "italic"), bg="#f4f6f9", fg="#555")
lab_format.pack()


ent_dob = Entry(root, font=entry_font, justify="center", bd=3, relief="solid", width=20)
ent_dob.pack(pady=20)

btn_find = Button(root, text="Find Rashi / Zodiac", font=button_font,bg="#0b6ef6", fg="white", activebackground="#084c9e",activeforeground="white", cursor="hand2", relief="raised", bd=3,command=find_rashi)
btn_find.pack(pady=30, ipadx=20, ipady=10)


lab_msg = Label(root, font=msg_font, bg="#f4f6f9")
lab_msg.pack(pady=40)

root.mainloop()
