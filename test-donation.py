import re

with open('/home/user/server-site/donation.html', 'r') as f:
    html = f.read()

# I want to verify if the layout is correct
print(re.search(r'<section class="content-section donation-showcase">.*?</section>', html, re.DOTALL).group(0)[:1000])
