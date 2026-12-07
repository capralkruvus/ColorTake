import ctypes
from ctypes import wintypes

import threading #main
import mouse #For mode 1
from tkinter import Tk, Toplevel, Frame, Label, Entry, Button, Menu, StringVar, IntVar, DoubleVar, PhotoImage, NW, N, NE, S, X, SOLID
from tkinter import ttk, colorchooser
import webbrowser #not main - info
import base64



CURRENT_THEME = "dark"

pali = '''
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
'''

icon_ico_base64 = '''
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
'''

THEMES = {
    "dark": {
        "root_bg":      "#22262A",
        "frame_bg":     "#2E3238",
        "label_bg":     "#2E3238",
        "label_fg":     "orange",
        "entry_bg":     "#828282",
        "entry_fg":     "white",
        "entry_ins":    "white",
        "btn_bg":       "#FF9800",
        "btn_fg":       "black",
        "btn_active_bg":"#828282",
        "btn_active_fg":"#FF9800",
        "btn_img_bg":   "#2E3238",
    },
    "light": {
        "root_bg":      "#F0F0F0",
        "frame_bg":     "#FFFFFF",
        "label_bg":     "#FFFFFF",
        "label_fg":     "#333333",
        "entry_bg":     "#E0E0E0",
        "entry_fg":     "black",
        "entry_ins":    "black",
        "btn_bg":       "#4A90D9",
        "btn_fg":       "white",
        "btn_active_bg":"#357ABD",
        "btn_active_fg":"white",
        "btn_img_bg":   "#FFFFFF",
    },
}

root = Tk()
root.geometry("325x500")
root.configure(bg="#22262A")  # Цвет фона



def base_64_to_image(base64img):
	image_data = base64.b64decode(base64img)
	photo_img = PhotoImage(data=image_data)
	return photo_img



image_btn = base_64_to_image(pali)
icon = base_64_to_image(icon_ico_base64)


root.title("ColorTake") 
root.option_add("*tearOff", False)
root.resizable(0, 0)

root.iconphoto(True, icon)

style = ttk.Style()
style.theme_use('clam')  # 'alt', 'default', 'classic' тоже подойдут

label_bg, label_fg = '#2E3238', 'orange'


style.configure("Custom.TFrame", background="#2E3238")
bg_color_forbutton = "#2E3238"


style.configure("Custom.TButton", background="#FF9800", foreground="black")

style.map("Custom.TButton",
          background=[("active", "#828282")],
          foreground=[("active", "#FF9800")])

entry_bg, entry_fg, entry_ins_bg = "#828282", "white", "white"

hexvar = StringVar(value='#000000')
rvar = IntVar(value=0)
gvar = IntVar(value=0)
bvar = IntVar(value=0)

#xyz
xvard = DoubleVar()
yvard = DoubleVar()
zvard = DoubleVar()
#lab
lvard1 = DoubleVar()
avard = DoubleVar()
bvard = DoubleVar()
#cmyk
cvard = DoubleVar()
mvard = DoubleVar()
y_cmyk = DoubleVar()
kvard = DoubleVar()
#hsl
hvari = StringVar(value='0°')
svard = DoubleVar()
lvard2 = DoubleVar()



def apply_theme(name):
    t = THEMES[name]

    # 1. ttk-стили
    style.configure("Custom.TFrame", background=t["frame_bg"])
    style.configure("Custom.TButton",
                    background=t["btn_bg"], foreground=t["btn_fg"])
    style.map("Custom.TButton",
              background=[("active", t["btn_active_bg"])],
              foreground=[("active", t["btn_active_fg"])])

    # 2. корневое окно
    root.configure(bg=t["root_bg"])

    # 3. обычные (не-ttk) виджеты — рекурсивный обход
    def walk(widget):
        cls = widget.winfo_class()
        if widget is globals().get("frame4s"):
            return   # не трогаем — там выбранный цвет
        try:
            if cls == "Label":
                widget.config(bg=t["label_bg"], fg=t["label_fg"])
            elif cls == "Entry":
                widget.config(background=t["entry_bg"],
                              foreground=t["entry_fg"],
                              insertbackground=t["entry_ins"])
            elif cls == "Frame":
                widget.config(bg=t["frame_bg"])
            elif cls == "Toplevel":
                widget.config(bg=t["root_bg"])
            elif cls == "Button":
                widget.config(bg=t["btn_img_bg"])
            elif cls == "Button":
                widget.config(bg=t["btn_img_bg"], activebackground=t["btn_img_bg"])
        except Exception:
            pass
        for child in widget.winfo_children():
            walk(child)

    walk(root)

    # 4. цветовой квадрат (он меняется динамически, но при смене темы лучше сбросить)
    # frame4s оставляем как есть — там выбранный цвет


def color_converter_my(r, g, b):
    # Нормализуем RGB из 0-255 в 0-1
    rgb_01 = [c / 255.0 for c in (r, g, b)]
    
    # 1. sRGB -> XYZ
    def inv_gamma(u):
        return ((u + 0.055) / 1.055) ** 2.4 if u > 0.04045 else u / 12.92

    R = inv_gamma(rgb_01[0])
    G = inv_gamma(rgb_01[1])
    B = inv_gamma(rgb_01[2])

    X = R * 0.4124 + G * 0.3576 + B * 0.1805
    Y = R * 0.2126 + G * 0.7152 + B * 0.0722
    Z = R * 0.0193 + G * 0.1192 + B * 0.9505
    xyz = (X, Y, Z)

    # 2. XYZ -> Lab
    Xn, Yn, Zn = 0.95047, 1.00000, 1.08883
    def f(t):
        return t ** (1/3) if t > 0.008856 else (7.787 * t) + (16 / 116)

    fx = f(X / Xn)
    fy = f(Y / Yn)
    fz = f(Z / Zn)

    L = 116 * fy - 16
    a_lab = 500 * (fx - fy)
    b_lab = 200 * (fy - fz)
    lab = (L, a_lab, b_lab)

    # 3. RGB -> CMYK
    r_, g_, b_ = rgb_01
    if (r_, g_, b_) == (0, 0, 0):
        cmyk = (0, 0, 0, 1)
    else:
        c = 1 - r_
        m = 1 - g_
        y = 1 - b_
        k = min(c, m, y)
        c = (c - k) / (1 - k) if (1 - k) != 0 else 0
        m = (m - k) / (1 - k) if (1 - k) != 0 else 0
        y = (y - k) / (1 - k) if (1 - k) != 0 else 0
        cmyk = (c, m, y, k)

    # 4. RGB -> HSL
    max_c = max(rgb_01)
    min_c = min(rgb_01)
    l = (max_c + min_c) / 2

    if max_c == min_c:
        h = 0
        s = 0
    else:
        d = max_c - min_c
        s = d / (2 - max_c - min_c) if l > 0.5 else d / (max_c + min_c)

        if max_c == rgb_01[0]:
            h = (rgb_01[1] - rgb_01[2]) / d + (6 if rgb_01[1] < rgb_01[2] else 0)
        elif max_c == rgb_01[1]:
            h = (rgb_01[2] - rgb_01[0]) / d + 2
        else:
            h = (rgb_01[0] - rgb_01[1]) / d + 4
        h /= 6
    hsl = (h * 360, s, l)

    return xyz, lab, cmyk, hsl


def color_converter_to(r, g, b):
	xyz, lab, cmyk, hsl = color_converter_my(r, g, b)
	#xyz = round(xyz * 100, 2)
	xyz = tuple((x * 100) for x in xyz)
	xyz = tuple(round(x, 2) for x in xyz)
	lab = tuple(round(y, 2) for y in lab)
	cmyk = tuple(round(z, 2) for z in cmyk)
	H, S, L = hsl 
	H = round(H)
	SL = (S, L)
	SL = tuple((b * 100) for b in SL)
	SL = tuple(round(l, 2) for l in SL)
	S, L = SL
	hsl = (H, S, L)
	return xyz, lab, cmyk, hsl







def changer_fot_tuple(hexd, r, g, b):
	xyz, lab, cmyk, hsl = color_converter_to(r, g, b)
	#rgb
	rvar.set(r)
	gvar.set(g)
	bvar.set(b)
	#hex
	hex_upper = hexd.upper()
	hexvar.set(hex_upper)
	#xyz
	x,y,z = xyz
	xvard.set(x)
	yvard.set(y)
	zvard.set(z)
	#lab
	l1,a,b = lab
	lvard1.set(l1)
	avard.set(a)
	bvard.set(b)
	#cmyk
	c,m,y_c,k = cmyk
	cvard.set(c)
	mvard.set(m)
	y_cmyk.set(y_c)
	kvard.set(k)
	#hsl
	h,s,l2 = hsl
	h = (str(h)+"°")
	hvari.set(h)
	svard.set(s)
	lvard2.set(l2)





def info_window():
    t = THEMES[CURRENT_THEME]
    window_info = Toplevel(root)
    window_info.title("INFO")
    window_info.geometry("250x200")
    window_info.configure(bg=t["frame_bg"])
    window_info.resizable(False, False)

    # заголовок
    title = Label(window_info, text="ColorTake",
                  font=("Segoe UI", 12, "bold"),
                  bg=t["frame_bg"], fg=t["label_fg"])
    title.pack(pady=(15, 10))

    # ссылки с отступами и нормальным цветом
    link1 = Label(window_info, text="GitHub",
                  fg="#4A90D9", bg=t["frame_bg"],
                  cursor="hand2", font=("Segoe UI", 10, "underline"))
    link1.pack(pady=4)
    link1.bind("<Button-1>", lambda e: callback("https://github.com/capralkruvus"))

    link2 = Label(window_info, text="YouTube",
                  fg="#4A90D9", bg=t["frame_bg"],
                  cursor="hand2", font=("Segoe UI", 10, "underline"))
    link2.pack(pady=4)
    link2.bind("<Button-1>", lambda e: callback("https://www.youtube.com/@CAPRAL-KRUVUS"))




# Дополнительное скрытое окно для блокировки кликов
class BlockClickWindow:
    def __init__(self, master):
        # Создаем скрытое окно поверх основного
        self.block_window = Toplevel(master)
        self.block_window.attributes("-fullscreen", True)  # Окно на весь экран
        self.block_window.attributes("-topmost", True)  # Поверх всех окон
        self.block_window.attributes("-alpha", 0.002)  # Прозрачное окно
        self.block_window.bind("<Button-1>", self.block_click)  # Блокируем ЛКМ

    def block_click(self, event):
        print("ЛКМ заблокирована!")
        self.block_window.destroy()  # Закрыть окно после одного клика

    def run(self):
        self.block_window.after(0, self.block_window.update_idletasks)  # Начинаем обработку событий окна
        self.block_window.lift()  # Повышаем окно поверх других окон


# Функция для вызова блокировки клика
def block_one_click():
    blocker = BlockClickWindow(root)  # Создаем окно поверх основного
    blocker.run()  # Запускаем блокировку


def callback(url):
    webbrowser.open_new(url)

def get_cursor_pos():
    pt = wintypes.POINT()
    ctypes.windll.user32.GetCursorPos(ctypes.byref(pt))
    return pt.x, pt.y


def color(image):
	currentMouseX, currentMouseY = get_cursor_pos() # Get the XY position of the mouse.
	#currentMouseX, currentMouseY = x, y # Get the XY position of the mouse.
	px = image.getpixel((currentMouseX, currentMouseY))
	return currentMouseX, currentMouseY, px


	
def choose_color_another():
	color = colorchooser.askcolor(title="Выбери цвет")
	if color[1]:  # Если цвет был выбран
		hexcolor = color[1]
		r, g, b = color[0]
		frame4s["bg"] = f"{hexcolor}"
		status['text'] = 'Status: Готово'
		changer_fot_tuple(hexcolor, r, g, b)

def rgb_to_hex(r, g, b):
    # Проверяем, чтобы значения были в пределах допустимого диапазона
    if not all(0 <= x <= 255 for x in [r, g, b]):
        raise ValueError("Значения для R, G и B должны быть в пределах от 0 до 255.")
    
    # Преобразуем каждую компоненту в шестнадцатеричное представление и объединяем в строку
    return f"#{r:02x}{g:02x}{b:02x}"


def change_color(image):
    posx, posy, rgb = color(image)
    r, g, b = rgb
    hexc = rgb_to_hex(r, g, b)
    root.after(0, lambda: _apply_color(hexc, r, g, b))


def _apply_color(hexc, r, g, b):
    changer_fot_tuple(hexc, r, g, b)
    frame4s["bg"] = hexc
    status['text'] = 'Status: Готово'


def screenshot():
	from PIL import ImageGrab
	screen_img = ImageGrab.grab()
	return screen_img





#MODE 1
def main_function_mode1():
	root.after(0, lambda: status.config(text='Status: Выбери место'))
	screen = screenshot()
	block_one_click()
	mouse.wait('left')
	change_color(screen)




def clipboard(buttontext):
    root.clipboard_clear()
    root.clipboard_append(buttontext)



# ЗАПУСК ПОТОКА

def threading_func():
	try:
		start = threading.Thread(target=main_function_mode1)
		start.start()
	except Exception as e:
	# Выводим описание ошибки
		print(f"Произошла ошибка: {e}")

def rgb_clip():
	r = rvar.get()
	g = gvar.get()
	b = bvar.get()
	rgb = (r, g, b)
	clipboard(rgb)

def xyz_clip():
	x = xvard.get()
	y = yvard.get()
	z = zvard.get()
	xyz = (x, y, z)
	clipboard(xyz)

def lab_clip():
	l = lvard1.get()
	a = avard.get()
	b = bvard.get()
	lab = (l, a, b)
	clipboard(lab)

def cmyk_clip():
	c = cvard.get()
	m = mvard.get()
	y = y_cmyk.get()
	k = kvard.get()
	cmyk = (c, m, y, k)
	clipboard(cmyk)

def hsl_clip():
	h = hvari.get().rstrip('°')
	s = svard.get()
	l = lvard2.get()
	hsl = (h, s, l)
	clipboard(hsl)


main_menu = Menu()
file_menu = Menu()
file_menu.add_command(label="Dark", command=lambda: apply_theme("dark"))
file_menu.add_command(label="Light", command=lambda: apply_theme("light"))
 
main_menu.add_cascade(label="Theme", menu=file_menu)
main_menu.add_cascade(label="Info", command=info_window)
root.config(menu=main_menu)





framem = ttk.Frame(root, borderwidth=1, relief=SOLID, padding=[8, 10], width=150, height=180, style="Custom.TFrame")

status = Label(framem, text=f'Status: Please start', bg=label_bg, fg=label_fg)
status.pack(anchor=NW)



btnauto = Button(framem, image=image_btn, command=lambda: choose_color_another(), width=100, height=100,bd=0.1, relief='ridge', bg=bg_color_forbutton)
btnauto.pack(pady=15)


framem.place(anchor=NW, x=5, y=5)
framem.pack_propagate(False)


frame2m = ttk.Frame(root, borderwidth=1, relief=SOLID, padding=[8, 10], width=160, height=180, style="Custom.TFrame")

frame4s = Frame(frame2m, borderwidth=1, relief=SOLID, width=120, height=120, bg='black')
frame4s.pack(anchor=NW, padx=10, pady=5)
btn = ttk.Button(frame2m, text="Пипетка", command=threading_func, style="Custom.TButton")
btn.pack(anchor=NW, fill=X)

frame2m.place(anchor=NE, x=320, y=5)
frame2m.pack_propagate(False)



frame3m = ttk.Frame(borderwidth=1, relief=SOLID, width=315, height=300, style="Custom.TFrame")
#HEX
hexl = Label(frame3m, text="HEX", bg=label_bg, fg=label_fg)
hexl.pack(anchor=NW, padx=5, pady=4)

hexentry = Entry(frame3m, textvariable=hexvar, width=27, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
hexentry.place(anchor=N, x=142, y=5)

hexbtn = ttk.Button(frame3m, text="📋", command=lambda: clipboard(hexvar.get()), width=4, style="Custom.TButton")
hexbtn.place(anchor=NE, x=305, y=5)


#RGB
rgbl = Label(frame3m, text='RGB', bg=label_bg, fg=label_fg)
rgbl.pack(anchor=NW, padx=5, pady=12)

rentry = Entry(frame3m, textvariable=rvar, width=8, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
rentry.place(anchor=N, x=75, y=45)

gentry = Entry(frame3m, textvariable=gvar, width=8, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
gentry.place(anchor=N, x=140, y=45)

bentry = Entry(frame3m, textvariable=bvar, width=8, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
bentry.place(anchor=N, x=210, y=45)

rgbbtn = ttk.Button(frame3m, text="📋", command=lambda: rgb_clip(), width=4, style="Custom.TButton")
rgbbtn.place(anchor=NE, x=305, y=43)

#XYZ

xyzl = Label(frame3m, text='XYZ', bg=label_bg, fg=label_fg)
xyzl.pack(anchor=NW, padx=5, pady=6)

xentry = Entry(frame3m, textvariable=xvard, width=8, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
xentry.place(anchor=N, x=75, y=85)

yentry = Entry(frame3m, textvariable=yvard, width=8, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
yentry.place(anchor=N, x=140, y=85)

zentry = Entry(frame3m, textvariable=zvard, width=8, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
zentry.place(anchor=N, x=210, y=85)

xyzbtn = ttk.Button(frame3m, text="📋", command=lambda: xyz_clip(), width=4, style="Custom.TButton")
xyzbtn.place(anchor=NE, x=305, y=83)



labl = Label(frame3m, text='Lab', bg=label_bg, fg=label_fg)
labl.pack(anchor=NW, padx=5, pady=9)

lab1entry = Entry(frame3m, textvariable=lvard1, width=8, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
lab1entry.place(anchor=N, x=75, y=125)

lab2entry = Entry(frame3m, textvariable=avard, width=8, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
lab2entry.place(anchor=N, x=140, y=125)

lab3entry = Entry(frame3m, textvariable=bvard, width=8, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
lab3entry.place(anchor=N, x=210, y=125)

labbtn = ttk.Button(frame3m, text="📋", command=lambda: lab_clip(), width=4, style="Custom.TButton")
labbtn.place(anchor=NE, x=305, y=123)


c3mykl = Label(frame3m, text='CMYK', bg=label_bg, fg=label_fg)
c3mykl.pack(anchor=NW, padx=3, pady=10)

c3entry = Entry(frame3m, textvariable=cvard, width=6, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
c3entry.place(anchor=N, x=68, y=165)

m3entry = Entry(frame3m, textvariable=mvard, width=6, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
m3entry.place(anchor=N, x=117, y=165)

y3entry = Entry(frame3m, textvariable=y_cmyk, width=6, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
y3entry.place(anchor=N, x=167, y=165)

k3entry = Entry(frame3m, textvariable=kvard, width=6, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
k3entry.place(anchor=N, x=217, y=165)


c3mykbtn = ttk.Button(frame3m, text="📋", command=lambda: cmyk_clip(), width=4, style="Custom.TButton")
c3mykbtn.place(anchor=NE, x=305, y=163)


hsll = Label(frame3m, text='HSL', bg=label_bg, fg=label_fg)
hsll.pack(anchor=NW, padx=5, pady=9)

h2entry = Entry(frame3m, textvariable=hvari, width=8, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
h2entry.place(anchor=N, x=75, y=205)

s2entry = Entry(frame3m, textvariable=svard, width=8, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
s2entry.place(anchor=N, x=140, y=205)

l2entry = Entry(frame3m, textvariable=lvard2, width=8, background=entry_bg, foreground=entry_fg, insertbackground=entry_ins_bg)
l2entry.place(anchor=N, x=210, y=205)

hslbtn = ttk.Button(frame3m, text="📋", command=lambda: hsl_clip(), width=4, style="Custom.TButton")
hslbtn.place(anchor=NE, x=305, y=203)




frame3m.pack(anchor=S, pady=5, expand=True)
frame3m.pack_propagate(False)
apply_theme(CURRENT_THEME)






root.mainloop()



