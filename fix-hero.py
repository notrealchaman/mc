import re

with open('/home/user/server-site/index.html', 'r') as f:
    html = f.read()

html = re.sub(
    r'<button class="glow-btn primary" id="joinNow">Join Now</button>\s*<a class="ghost-btn" href="[^"]*" data-page="vote">Vote Rewards</a>',
    r'<a class="glow-btn primary" href="https://discord.gg/AdCEfFkCKe" target="_blank" rel="noreferrer">Join Us</a>',
    html, flags=re.DOTALL | re.IGNORECASE
)

with open('/home/user/server-site/index.html', 'w') as f:
    f.write(html)
