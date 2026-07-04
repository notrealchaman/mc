import re

with open('/home/user/server-site/script.js', 'r') as f:
    js = f.read()

# Fix particles for dark mode
js = re.sub(
    r'ctx\.fillStyle = `rgba\(32, 199, 107, \$\{p\.alpha \* 1\.5\}\)`;',
    r'ctx.fillStyle = `hsla(${140 + Math.random()*60}, 100%, 65%, ${p.alpha})`;',
    js
)
js = re.sub(
    r'ctx\.fillStyle = `rgba\(255, 255, 255, \$\{p\.alpha\}\)`;',
    r'ctx.fillStyle = `hsla(${140 + Math.random()*60}, 100%, 65%, ${p.alpha})`;',
    js
)

# Add Counter Animation Logic
counter_logic = """
// Animated Counters
document.addEventListener('DOMContentLoaded', () => {
  const counters = document.querySelectorAll('.quick-stats b, .method-stats b');
  const counterObserver = new IntersectionObserver((entries, observer) => {
    entries.forEach(entry => {
      if(entry.isIntersecting) {
        const el = entry.target;
        const text = el.innerText;
        const target = parseFloat(text.replace(/[^0-9.]/g, ''));
        const suffix = text.replace(/[0-9.]/g, '');
        if(!isNaN(target)) {
          let start = 0;
          const duration = 2000;
          const startTime = performance.now();
          const updateCounter = (currentTime) => {
            const elapsed = currentTime - startTime;
            const progress = Math.min(elapsed / duration, 1);
            const ease = 1 - Math.pow(1 - progress, 3);
            const current = start + (target - start) * ease;
            el.innerText = (current % 1 === 0 ? Math.floor(current) : current.toFixed(1)) + suffix;
            if(progress < 1) requestAnimationFrame(updateCounter);
            else el.innerText = text;
          };
          requestAnimationFrame(updateCounter);
          observer.unobserve(el);
        }
      }
    });
  }, {threshold: 0.5});
  counters.forEach(c => counterObserver.observe(c));
});
"""

if "// Animated Counters" not in js:
    js += "\n" + counter_logic

with open('/home/user/server-site/script.js', 'w') as f:
    f.write(js)
