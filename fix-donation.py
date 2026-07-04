import re

with open('/home/user/server-site/donation.html', 'r') as f:
    html = f.read()

# I want to revert the top grid to 3 columns, and remove the "Donate Now" block from inside the flex grid,
# placing it as a button below it or as a separate wide block.
# Wait, let's just make the "eSewa / UPI / Ticket" card normal and put the "Donate Now" box after the showcase grid,
# or perhaps inside the showcase grid but stretching 100% width?
# But the user asked: "make Donate normal like old and just Donate Now box down of eSewa / UPI / Ticket like staff application but open donation from make like old clean simple"
# Ah! They want the Donate form to be HIDDEN by default, and a "Donate Now" box (like the staff application open box) underneath the eSewa block. When they click "Donate Now", it opens the donation form just like the staff application panel.

# Let's fix the donation grid back to normal 3 columns
html = html.replace('''        <div class="glass-card join-staff-card reveal delay-2" style="cursor:pointer; display: flex; flex-direction: column; justify-content: center; align-items: center; text-align: center; height: 100%; margin-top: 0;" onclick="document.getElementById('donationForm').scrollIntoView({behavior:'smooth'})">
          <div class="question-mark">💖</div>
          <h3>Donate Now</h3>
          <p>Click here to fill out the donation form</p>
        </div>''', '')

# Make the form hidden and wrapped inside an application-panel style container
new_donate_form = """
        <div class="glass-card join-staff-card reveal delay-2" style="cursor:pointer; margin-top: 24px; padding: 24px; text-align: center; grid-column: 1 / -1;" id="openDonationBtn">
          <div class="question-mark" style="margin: 0 auto 14px;">💖</div>
          <h3>Donate Now</h3>
          <p>Click here to open the donation form</p>
        </div>

        <div class="staff-application-panel reveal" id="donationPanel" aria-hidden="true" style="grid-column: 1 / -1; display: none;">
          <div class="application-head">
            <div>
              <span class="eyebrow gold">Support</span>
              <h2>Donation Form</h2>
              <p>Thank you for supporting NamasteMC!</p>
            </div>
            <button class="close-panel" id="closeDonationBtn" aria-label="Close donation form">×</button>
          </div>
          <div class="application-note" style="border-color: rgba(245, 158, 11, 0.4); background: rgba(245, 158, 11, 0.1);">
            <strong style="color: #facc15;">Note:</strong> If you want a rank in Discord, please make a ticket to claim it after donating.
          </div>
          <form class="donation-form" id="donationForm">
            <label>Name<input type="text" placeholder="Your name or Minecraft username" required></label>
            <label>Amount<input type="number" min="1" placeholder="Donation amount in Rs." required></label>
            <label>Screenshot of Payment<input type="file" accept="image/*"></label>
            <button class="glow-btn primary" type="submit" style="margin-top: 16px;">Submit Donation</button>
            <p class="form-result" id="donationResult"></p>
          </form>
        </div>
"""

# Replace the current donation form with the new panel
html = re.sub(r'<form class="donation-form donation-form-wide glass-card reveal delay-3" id="donationForm">.*?</form>', new_donate_form, html, flags=re.DOTALL)

with open('/home/user/server-site/donation.html', 'w') as f:
    f.write(html)
