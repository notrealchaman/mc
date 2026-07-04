import re

with open('/home/user/server-site/script.js', 'r') as f:
    js = f.read()

# Change particle color to soft green/gold since background is light
js = re.sub(
    r'ctx\.fillStyle = `rgba\(255, 255, 255, \$\{p\.alpha\}\)`;',
    r'ctx.fillStyle = `rgba(32, 199, 107, ${p.alpha * 1.5})`;',
    js
)

with open('/home/user/server-site/script.js', 'w') as f:
    f.write(js)
