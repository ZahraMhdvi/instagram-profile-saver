from tkinter import *
import instaloader
from urllib.request import urlopen
from PIL import ImageTk, Image, ImageDraw
import io


def get_image():
    L = instaloader.Instaloader()
    profile = instaloader.Profile.from_username(L.context, username.get())
    url = profile.get_profile_pic_url()
    response = urlopen(url)
    data = response.read()
    response.close()

    image = Image.open(io.BytesIO(data)).convert("RGBA")
    size = (min(image.size),) * 2
    mask = Image.new('L', size, 0)
    draw = ImageDraw.Draw(mask)
    draw.ellipse((0, 0) + size, fill=255)

    image = image.resize(size, Image.Resampling.LANCZOS)

    circular_image = Image.new('RGBA', size)
    circular_image.paste(image, (0, 0), mask=mask)

    pic = ImageTk.PhotoImage(circular_image)

    label.config(image=pic, bg='black')
    label.image = pic
    label.pack(pady=10)


def on_entry_change(var, index, mode):
    if entry_var.get():
        watermark_label.place_forget()
    else:
        watermark_label.place(x=5, y=3)


def focus_entry(event):
    username.focus_set()


window = Tk()
window.title('Instagram Profile Downloader')
window_width = 500
window_height = 500

screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

x = int((screen_width / 2) - (window_width / 2))
y = int((screen_height / 2) - (window_height / 2))

window.geometry(f"{window_width}x{window_height}+{x}+{y}")
window.configure(bg='black')

Label(window, text='Enter instagram username', bg='black', fg='white').pack(pady=(10, 5))

entry_frame = Frame(window, width=300, height=30, bg='black')
entry_frame.pack()

entry_var = StringVar()
entry_var.trace_add('write', on_entry_change)

username = Entry(entry_frame, width=30, textvariable=entry_var, font=('Arial', 14), fg='white', bg='#4a4a4a',
                 insertbackground='white')
username.place(x=0, y=0, width=300, height=30)

watermark_label = Label(entry_frame, text="Enter Instagram username", fg='grey', bg='#4a4a4a', font=('Arial', 10))
watermark_label.place(x=5, y=3)

watermark_label.bind("<Button-1>", focus_entry)

button = Button(window, text='Start Downloading', command=get_image, bg='#2c2c2c', fg='white',
                activebackground='#444444')
button.pack(pady=10)

label = Label(window, bg='black')
label.pack()

window.mainloop()
