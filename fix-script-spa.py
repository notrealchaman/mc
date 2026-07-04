import re

with open('/home/user/server-site/script.js', 'r') as f:
    js = f.read()

# Remove openPage
js = re.sub(r'function openPage.*?requestAnimationFrame\(\(\) => revealVisible\(\)\);\n\}', '', js, flags=re.DOTALL)

# Remove the hashchange logic
js = re.sub(r'const startPage = location\.hash\?\.replace.*?false\);', '', js, flags=re.DOTALL)

# Remove the navLinks listener calling openPage
js = re.sub(r'navLinks\.forEach\(link => \{.*?openPage\(page\);\n    \}\n  \}\);\n\}\);', '', js, flags=re.DOTALL)

# Remove the override openPage
js = re.sub(r'const originalOpenPage = openPage;.*?setTimeout\(init3DCards, 100\);\n\};', '', js, flags=re.DOTALL)

with open('/home/user/server-site/script.js', 'w') as f:
    f.write(js)
