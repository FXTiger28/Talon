# File: top_commands.talon
# Scope: global

# === ARROWS / NAV ===
up: key(up)
down: key(down)
right: key(right)
left: key(left)

bird: key(up enter)
fish: key(down enter)
snail: key(left enter)
fox: key(right enter)

eagle: key(up up enter)
duck: key(down down enter)
rabbit: key(right right enter)
turtle: key(left left enter)

dede: key(pageup)
de: key(pagedown) 

jump: key(ctrl-right)
jump back: key(ctrl-left)
claudia: key(tab)	
next: key(tab)	
previous: key(shift-tab)	
start: key(ctrl-home)
	
# === SYSTEM NAVIGATION ===
switch: key(alt-tab)
g: key(alt-tab)
fe: user.switch_to_second_last_window()
screens: key(ctrl-alt-tab)

# === WINDOW MANAGEMENT ===	
close window: key(alt-f4)
maximize window: key(super-up)
minimize window: key(super-down)
lara: key(super-down)
leftist: key(super-left)
rightist: key(super-right)

# === TABS ===	
duty: key(ctrl-t)
dismiss: key(ctrl-w)
bandit: key(ctrl-pagedown)
hero: key(ctrl-pageup)
bandit <number>: user.excel_next_tabs(number)
hero <number>: user.excel_previous_tabs(number)

# === SYSTEM ===
new file: key(ctrl-n)
save data: key(ctrl-s)
task manager: key(ctrl-shift-esc)

# === NUMBERS ===
null: key(0
#two: key(2)
	
# === TEXT EDITING ===
step: key(space)   
link: insert(", ")
terminate: insert(". ") 
Field: insert("(")
Seal: insert(")")
  	
# === TEXT FORMATTING ===
#bold: key(ctrl-b)

# === KEYBOARD ===
contrails: insert("\"")
		
# === FIND / EDIT CORE ===
list: key(alt-down)
find me: key(ctrl-f)
replace me: key(ctrl-h)
strange: key(ctrl-z)

# === ENTER ===
pile: key(home enter up)
nicola: key(ctrl-enter)
donkey: key(enter)
strike: key(enter enter)
harry: key(enter enter)
slap: key(end enter)

# === FUNCTION KEYS ===
baba: key(f2)
new title: key(f2)
jaff: key(esc)
run: key(f8)
katie: key(f12)
nori: key(shift-f12)

# === SYSTEM KEYS ===
elsa: key(alt)

# === Special characters===

# === COPY PASTE COMMANDS ===
clone: key(ctrl-c)
beam up: key(ctrl-x)
#lisa: key(a)
holo:
		key(home)
		key(shift-end)
		#key(delete)
		key(ctrl-c)
		
mandy:
		key(home)
		key(shift-end)
		key(delete)
		key(ctrl-v)
		key(enter)
		
copy all: key(ctrl-a) key(ctrl-c)
spawn: key(ctrl-v)
#holo: key(ctrl-v)

lolly: 
	key(ctrl-v)
	key(enter)

snip: user.snip_line()
e: user.insert_line()

# === DELETE COMMANDS ===
suck: 
	key(ctrl-shift-right)
	key(backspace)
	
suck middle: key(backspace) key(delete)
blow all: key(shift-end) key(delete)
strip: key(delete)
strip all:
    key(shift-end)
    key(delete)
	
be: key(backspace)
slam: key(backspace backspace)
clear: 
    key(shift-home)
    key(backspace)
starbuck: key(delete)
swat:
	key(ctrl-shift-left)
	key(backspace)
clear all: key(ctrl-a) key(delete)

# === MOUSE & POSITIONING ===
menu: user.click_right()
nana: user.click_nana()
squeeze: user.click_squeeze2()
#squeeze: user.click_squeeze()
nami: user.click_nami()
zami: user.click_zami()
nama: user.click_nama()
tina: user.click_tina()
taylor: user.taylor()
sweet: user.taylor()
#middle: mouse_move(960, 540)
middle: user.center_click()
squirrel: mouse_move(300, 200)
parrott: mouse_move(960, 200)
gorilla: mouse_move(1620, 200)
possum: mouse_move(300, 540)
antelope: mouse_move(1620, 540)
mole: mouse_move(300, 880)
panda: mouse_move(960, 880)
duck duck: mouse_move(1620, 880)
club: mouse_move(500, 234)

corner1: user.click_corner1()
corner2: user.click_corner2()
corner3: user.click_corner3()
corner4: user.click_corner4()

# === SPECIAL EXCEL ===
context: key(shift-f10)
lord: key(ctrl-d)
mary: key(ctrl-d)
#insert cells: key(ctrl-shift-plus)
supernova: key(ctrl-plus)
sniper: key(ctrl-minus)
copyright: key(ctrl-r)

filters: key(ctrl-shift-l)
horizontal: key(shift-space)
vertical: key(ctrl-space)
focus right: key(alt-pagedown)
focus left: key(alt-pageup)

block up: key(shift-up)
block down: key(shift-down)
block right: key(shift-right)
block right all: key(ctrl-shift-right)
block left: key(shift-left)
block bottom: key(ctrl-shift-down)
block top: key(ctrl-shift-up)
block all: key(ctrl-shift-end)

go to macro: key(alt-f8)

# === SPECIAL EXCEL FUNCTIONS===
bar: user.click_formulabar()
aliz: user.paste_values_excel()
hannah: user.insert_today()
destiny: user.insert_today2()
luce: user.insert_time()
ada: user.insert_one()
donna: user.insert_zero()
yoko: user.insert_minus_one()
klara: user.copy_line_below()

# === EXCEL WORKBOOKS ===
book:
    key(ctrl-f6)

book back:
    key(ctrl-shift-f6)
	
# === EXCEL TABS===
sheet first: user.excel_tab_first()
sheet last: user.excel_tab_last()
sheet duplicate: user.excel_tab_duplicate()
sheet rename: user.excel_tab_rename()
sheet delete: user.excel_tab_delete()
sheet <number>: user.excel_tab_goto_number(number)

# === MT4 ===
crosshair: key(ctrl-f)
#profiles: mouse_move(1280, 1022)
profiles: user.click_profiles()

# === BLACKWING ===
asset first: mouse_move(92, 310)
asset second: mouse_move(168, 310)

# === DICTATE ===
dictate: user.dictate_short()
dictate medium: user.dictate_medium()
dictate long: user.dictate_long()
wicky: user.dictate_word()
misty: user.microsoft_dictate()

key(ctrl-shift-f12):
    mode.disable("sleep")
    mode.enable("command")

# === SOFTWARE ===
Daenerys: key(super-2)
scan: user.beam_area()
#scan: key(super-shift-s)
notepad: key(super-5)
one note: key(super-6)


# === FILE EXPLORER ===
nexus: key(super-1)
sandra: key(super-1)
upper: key(alt-up)
#back: key(alt-left)
#forward: key(alt-right)
#path: key(ctrl-l)
new folder: key(ctrl-shift-n)
janet: key(ctrl-tab)
pamela: key(ctrl-shift-tab)

# === NATO phonetic alphabet ===
India: key(shift-i)
Sierra: key(shift-s)
Tango: key(shift-t)
Papa: key(shift-p) 
riley: key(r)
uniform: key(u)

# === DIFFICULT WORDS ===
Haley these: insert("these ") 
Haley should: insert("should ") 
Haley range: insert("range ") 
Haley Wide: insert("Wide ") 

# === CUSTOM ACTIONS ===
britney: user.britney() 

