with open('desktop.html', encoding='utf-8') as f:
    html = f.read()

# 1. White taskbar
html = html.replace('background:rgba(243,243,243,0.88);', 'background:rgba(255,255,255,0.98);')

# 2. Calculator icon replacements
calc_sm = '<img src="calc-icon.svg" style="width:18px;height:18px">'
calc_tb = '<img src="calc-icon.svg" style="width:26px;height:26px">'
calc_lg = '<img src="calc-icon.svg" style="width:30px;height:30px">'

# In window titlebar
html = html.replace(
    '<span class="tb-app-icon">\U0001f9ee</span>',
    f'<span class="tb-app-icon">{calc_sm}</span>',
    1
)

# In taskbar dock - replace the emoji text inside the div
old_tb = 'id="ti-calc">\U0001f9ee</div>'
new_tb = f'id="ti-calc">{calc_tb}</div>'
html = html.replace(old_tb, new_tb)

# In start menu
html = html.replace(
    '<div class="icon">\U0001f9ee</div><span>Calculator</span>',
    f'<div class="icon">{calc_lg}</div><span>Calculator</span>'
)

with open('desktop.html', 'w', encoding='utf-8') as f:
    f.write(html)

print('Patched successfully')
