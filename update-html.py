import re

with open('/home/user/server-site/index.html', 'r') as f:
    html = f.read()

# Remove the inline esewa logo in the 3 locations
html = re.sub(r'\s*<img class="esewa-logo-inline"[^>]+>\s*', ' ', html)

with open('/home/user/server-site/index.html', 'w') as f:
    f.write(html)
