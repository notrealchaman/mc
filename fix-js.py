import re

with open('/home/user/server-site/script.js', 'r') as f:
    js = f.read()

# Make particles warm gold/orange/yellow to match the sunlight in the fox image
js = re.sub(
    r'const isDark = .*?ctx\.fillStyle = `hsla\([^`]+\)`;',
    r'ctx.fillStyle = `hsla(${40 + Math.random() * 40}, 100%, 65%, ${p.alpha * 1.5})`;',
    js, flags=re.DOTALL
)

with open('/home/user/server-site/script.js', 'w') as f:
    f.write(js)
