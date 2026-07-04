import re

with open('/home/user/server-site/script.js', 'r') as f:
    js = f.read()

# Fix the ctx.fillStyle replace that didn't work. The actual old code might be different.
js = re.sub(
    r'ctx\.fillStyle = `hsla\(\$\{140 \+ Math\.random\(\)\*60\}, 100%, 65%, \$\{p\.alpha\}\)`;',
    r'''
    const isDark = document.documentElement.getAttribute('data-theme') !== 'light';
    const l = isDark ? 65 : 40;
    ctx.fillStyle = `hsla(${140 + Math.random()*60}, 100%, ${l}%, ${p.alpha})`;
    ''',
    js
)

# And check for rgba replacement if it was still rgba
js = re.sub(
    r'ctx\.fillStyle = `rgba\(.*?\)`',
    r'''
    const isDark = document.documentElement.getAttribute('data-theme') !== 'light';
    const l = isDark ? 65 : 40;
    ctx.fillStyle = `hsla(${140 + p.x % 60}, 100%, ${l}%, ${p.alpha})`;
    ''',
    js
)

with open('/home/user/server-site/script.js', 'w') as f:
    f.write(js)
