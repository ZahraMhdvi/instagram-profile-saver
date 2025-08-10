from tkinter import *
import instaloader
from urllib.request import urlopen
from PIL import ImageTk, Image, ImageDraw
import io


def fetch_profile(username):

    loader = instaloader.Instaloader()
    return instaloader.Profile.from_username(loader.context, username)


def fetch_profile_image(url):

    data = urlopen(url).read()
    image = Image.open(io.BytesIO(data)).convert("RGBA")
    size = (150, 150)
    mask = Image.new('L', size, 0)
    ImageDraw.Draw(mask).ellipse((0, 0) + size, fill=255)
    image = image.resize(size, Image.Resampling.LANCZOS)
    circle_img = Image.new('RGBA', size)
    circle_img.paste(image, (0, 0), mask=mask)
    return ImageTk.PhotoImage(circle_img)


def update_ui(profile):

    pic = fetch_profile_image(profile.get_profile_pic_url())
    profile_pic_label.config(image=pic)
    profile_pic_label.image = pic

    username_label.config(text=profile.username)
    fullname_label.config(text=profile.full_name or "No Full Name")
    posts_label.config(text=f"Posts\n{profile.mediacount}")
    followers_label.config(text=f"Followers\n{profile.followers}")
    following_label.config(text=f"Following\n{profile.followees}")
    bio_label.config(text=f"Biography:\n{profile.biography or 'No biography available.'}")


def start_download():

    if entry_var.get().strip():
        profile = fetch_profile(entry_var.get().strip())
        update_ui(profile)


def on_entry_change(*_):

    if entry_var.get():
        watermark_label.place_forget()
    else:
        watermark_label.place(x=5, y=3)


def focus_entry(_):
    username_entry.focus_set()


window = Tk()
window.title('Instagram Profile Downloader')
window_width = 500
window_height = 400

screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

x = int((screen_width / 2) - (window_width / 2))
y = int((screen_height / 2) - (window_height / 2))

window.geometry(f"{window_width}x{window_height}+{x}+{y}")
window.configure(bg='black')

Label(window, text='Enter Instagram username', bg='black', fg='white', font=('Arial', 14)).pack(pady=(10, 5))

entry_frame = Frame(window, bg='black')
entry_frame.pack(pady=(0, 10))

entry_var = StringVar()
entry_var.trace_add('write', on_entry_change)

username_entry = Entry(entry_frame, width=30, textvariable=entry_var, font=('Arial', 14),
                       fg='white', bg='#4a4a4a', insertbackground='white')
username_entry.grid(row=0, column=0, ipady=5)

watermark_label = Label(entry_frame, text="Enter Instagram username", fg='grey', bg='#4a4a4a', font=('Arial', 10))
watermark_label.place(x=5, y=5)
watermark_label.bind("<Button-1>", focus_entry)

Button(window, text='Start Downloading', command=start_download,
       bg='#2c2c2c', fg='white', activebackground='#444444').pack(pady=(0, 20))

profile_frame = Frame(window, bg='black')
profile_frame.pack(pady=10, fill=X)

profile_pic_label = Label(profile_frame, bg='black')
profile_pic_label.grid(row=0, column=0, rowspan=3, padx=20)

username_label = Label(profile_frame, text="", font=('Arial', 18, 'bold'), fg='white', bg='black')
username_label.grid(row=0, column=1, sticky='w')

fullname_label = Label(profile_frame, text="", font=('Arial', 14), fg='lightgrey', bg='black')
fullname_label.grid(row=1, column=1, sticky='w')

stats_frame = Frame(profile_frame, bg='black')
stats_frame.grid(row=2, column=1, sticky='w', pady=10)

posts_label = Label(stats_frame, text="Posts\n0", font=('Arial', 12), fg='white', bg='black', justify=CENTER)
posts_label.grid(row=0, column=0, padx=15)

followers_label = Label(stats_frame, text="Followers\n0", font=('Arial', 12), fg='white', bg='black', justify=CENTER)
followers_label.grid(row=0, column=1, padx=15)

following_label = Label(stats_frame, text="Following\n0", font=('Arial', 12), fg='white', bg='black', justify=CENTER)
following_label.grid(row=0, column=2, padx=15)

bio_label = Label(window, text="", font=('Arial', 12), fg='white', bg='black', justify=LEFT, wraplength=460)
bio_label.pack(anchor='w', padx=30, pady=(10, 20))

window.mainloop()
