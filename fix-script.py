import re

with open('/home/user/server-site/script.js', 'r') as f:
    js = f.read()

# Update particles initialization
js = re.sub(
    r'particles = Array.from\(\{length: count\}, \(\) => \(\{.*?\}\)\);',
    r'''particles = Array.from({length: count}, () => ({
    x: Math.random() * innerWidth,
    y: Math.random() * innerHeight,
    vx: (Math.random() - 0.5) * 0.4,
    vy: (Math.random() - 0.5) * 0.4,
    s: Math.random() * 2.5 + 0.5,
    alpha: Math.random() * 0.5 + 0.1
  }));''',
    js, flags=re.DOTALL
)

# Update drawParticles function
js = re.sub(
    r'function drawParticles\(\)\{.*?requestAnimationFrame\(drawParticles\);\n\}',
    r'''function drawParticles(){
  ctx.clearRect(0,0,innerWidth,innerHeight);
  particles.forEach(p => {
    p.x += p.vx + (mouse.x-innerWidth/2)*0.000015;
    p.y += p.vy + (mouse.y-innerHeight/2)*0.000015;
    if(p.x < -10) p.x = innerWidth+10; if(p.x > innerWidth+10) p.x = -10;
    if(p.y < -10) p.y = innerHeight+10; if(p.y > innerHeight+10) p.y = -10;
    ctx.beginPath();
    ctx.arc(p.x, p.y, p.s, 0, Math.PI * 2);
    ctx.fillStyle = `rgba(255, 255, 255, ${p.alpha})`;
    ctx.fill();
  });
  requestAnimationFrame(drawParticles);
}''',
    js, flags=re.DOTALL
)

# Append 3D tilt logic
tilt_logic = """
// 3D Card Hover Effect
function init3DCards() {
  document.querySelectorAll('.glass-card, .product-card, .staff-card, .rule-card, .vote-detail-card, .donation-info-card, .donation-method-card, .donation-qr-card, .support-category-card').forEach(card => {
    card.addEventListener('mousemove', e => {
      const rect = card.getBoundingClientRect();
      const x = e.clientX - rect.left;
      const y = e.clientY - rect.top;
      const centerX = rect.width / 2;
      const centerY = rect.height / 2;
      const rotateX = ((y - centerY) / centerY) * -4;
      const rotateY = ((x - centerX) / centerX) * 4;
      card.style.transform = `perspective(1000px) translateY(-5px) rotateX(${rotateX}deg) rotateY(${rotateY}deg)`;
      card.style.transition = 'none';
    });
    card.addEventListener('mouseleave', () => {
      card.style.transform = `perspective(1000px) translateY(0) rotateX(0deg) rotateY(0deg)`;
      card.style.transition = 'transform 0.4s ease';
    });
  });
}
document.addEventListener('DOMContentLoaded', init3DCards);
// Re-init on page open (for dynamic content if any)
const originalOpenPage = openPage;
openPage = function(pageName, push = true) {
    originalOpenPage(pageName, push);
    setTimeout(init3DCards, 100);
};
"""
js += tilt_logic

with open('/home/user/server-site/script.js', 'w') as f:
    f.write(js)
