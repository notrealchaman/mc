with open('/home/user/server-site/script.js', 'a') as f:
    js = """
// Donation panel logic
const openDonationBtn = document.getElementById('openDonationBtn');
const donationPanel = document.getElementById('donationPanel');
const closeDonationBtn = document.getElementById('closeDonationBtn');

openDonationBtn?.addEventListener('click', () => {
    donationPanel.style.display = 'block';
    donationPanel.classList.add('open');
    donationPanel.setAttribute('aria-hidden', 'false');
    setTimeout(() => donationPanel.scrollIntoView({behavior: 'smooth', block: 'center'}), 80);
});

closeDonationBtn?.addEventListener('click', () => {
    donationPanel.classList.remove('open');
    donationPanel.setAttribute('aria-hidden', 'true');
    setTimeout(() => donationPanel.style.display = 'none', 400); // Wait for animation
});
"""
    f.write(js)
