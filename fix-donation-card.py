import re

with open('/home/user/server-site/donation.html', 'r') as f:
    html = f.read()

donate_card = """
        <div class="glass-card join-staff-card reveal delay-2" style="cursor:pointer;" onclick="document.getElementById('donationForm').scrollIntoView({behavior:'smooth'})">
          <div class="question-mark">💖</div>
          <h3>Donate Now</h3>
          <p>Click here to fill out the donation form</p>
        </div>
"""

# Insert right after donation-method-card
html = re.sub(
    r'(<div class="donation-method-card.*?</div>)',
    r'\1\n' + donate_card,
    html, flags=re.DOTALL
)

# And make sure donation form itself is transparent/vibe matching
html = html.replace('class="donation-form donation-form-wide reveal delay-3"', 'class="donation-form donation-form-wide glass-card reveal delay-3"')

with open('/home/user/server-site/donation.html', 'w') as f:
    f.write(html)
