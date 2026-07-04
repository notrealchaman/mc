import re

with open('/home/user/server-site/styles.css', 'r') as f:
    css = f.read()

# Fix the regex pattern \opacity instead of opacity
css = re.sub(
    r'\.glass-card::before, \.store-product::before, \.staff-card::before \{.*?opacity: 1;\n\}',
    r'''
.glass-card::before, .store-product::before, .staff-card::before {
    content: "";
    position: absolute;
    inset: 0;
    border-radius: inherit;
    padding: 2px;
    background: linear-gradient(135deg, rgba(32, 199, 107, 0.4), transparent 40%, transparent 60%, rgba(19, 184, 214, 0.4));
    -webkit-mask: linear-gradient(#fff 0 0) content-box, linear-gradient(#fff 0 0);
    -webkit-mask-composite: xor;
    mask-composite: exclude;
    pointer-events: none;
    opacity: 0.5;
    transition: opacity 0.4s ease;
    z-index: 1;
}
.glass-card:hover::before, .store-product:hover::before, .staff-card:hover::before {
    opacity: 1;
    background: linear-gradient(135deg, rgba(32, 199, 107, 0.8), transparent 30%, transparent 70%, rgba(19, 184, 214, 0.8));
}
''',
    css, flags=re.DOTALL
)

with open('/home/user/server-site/styles.css', 'w') as f:
    f.write(css)
