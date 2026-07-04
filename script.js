const pages = document.querySelectorAll('.page');
const navLinks = document.querySelectorAll('[data-page]');
const navMenu = document.getElementById('navLinks');
const mobileMenu = document.getElementById('mobileMenu');
const toast = document.getElementById('toast');
const playerBar = document.getElementById('playerBar');
const playerCount = document.getElementById('playerCount');

function showToast(message){
  toast.textContent = message;
  toast.classList.add('show');
  setTimeout(()=>toast.classList.remove('show'), 2100);
}




document.querySelectorAll('[data-scroll="join"]').forEach(link => {
  link.addEventListener('click', e => {
    e.preventDefault();
    if (document.getElementById('join')) {
      document.getElementById('join').scrollIntoView({behavior: 'smooth'});
    } else {
      window.location.href = 'index.html#join';
    }
  });
});

mobileMenu?.addEventListener('click', () => {
  const open = navMenu.classList.toggle('open');
  mobileMenu.setAttribute('aria-expanded', String(open));
});



// Copy IP / Join buttons
const copyIp = document.getElementById('copyIp');
const joinNow = document.getElementById('joinNow');
copyIp?.addEventListener('click', async () => {
  const ip = document.getElementById('serverIp').textContent.trim();
  try { await navigator.clipboard.writeText(ip); }
  catch { /* fallback for local previews */ }
  showToast(`Copied ${ip}`);
});
joinNow?.addEventListener('click', () => copyIp?.click());

// Animated player count mock live status
let currentPlayers = 128;
function updatePlayers(){
  if(!playerCount || !playerBar) return;
  currentPlayers += Math.floor(Math.random()*7)-3;
  currentPlayers = Math.max(90, Math.min(210, currentPlayers));
  playerCount.textContent = `${currentPlayers} / 250`;
  playerBar.style.width = `${(currentPlayers/250)*100}%`;
}
updatePlayers();
if(playerCount && playerBar) setInterval(updatePlayers, 4200);

// Reveal on scroll
const reveals = document.querySelectorAll('.reveal');
const observer = new IntersectionObserver(entries => {
  entries.forEach(entry => {
    if(entry.isIntersecting){
      entry.target.classList.add('visible');
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.13, rootMargin: '0px 0px -40px 0px' });
reveals.forEach(el => observer.observe(el));
function revealVisible(){
  document.querySelectorAll('.page.active .reveal').forEach(el => {
    const rect = el.getBoundingClientRect();
    if(rect.top < innerHeight - 30) el.classList.add('visible');
  });
}
addEventListener('scroll', revealVisible, { passive:true });
addEventListener('load', revealVisible);

// Navbar tilt/compact glow on scroll
const navbar = document.getElementById('navbar');
addEventListener('scroll', () => {
  const y = scrollY;
  navbar.style.boxShadow = y > 20 ? '0 14px 42px rgba(25,70,45,.14)' : '0 12px 40px rgba(25,70,45,.10)';
}, { passive:true });

// Support form demo
const supportForm = document.getElementById('supportForm');
supportForm?.addEventListener('submit', e => {
  e.preventDefault();
  document.getElementById('formResult').textContent = 'Ticket preview submitted! Connect this form to your backend or Discord webhook.';
  showToast('Support ticket created');
});

// Subtle parallax backgrounds
const bgLayers = document.querySelectorAll('.bg-layer');
addEventListener('scroll', () => {
  const y = scrollY;
  bgLayers.forEach((layer, i) => {
    layer.style.transform = `scale(${1.07 + i*.015}) translate3d(${Math.sin(y/800+i)*8}px, ${-y*(0.018+i*.01)}px, 0)`;
  });
}, { passive:true });

// Floating glowing pixel particles
const canvas = document.getElementById('particles');
const ctx = canvas.getContext('2d');
let particles = [];
let mouse = { x: innerWidth/2, y: innerHeight/2 };
function resizeCanvas(){
  canvas.width = innerWidth * devicePixelRatio;
  canvas.height = innerHeight * devicePixelRatio;
  canvas.style.width = innerWidth + 'px';
  canvas.style.height = innerHeight + 'px';
  ctx.setTransform(devicePixelRatio,0,0,devicePixelRatio,0,0);
  const count = Math.min(95, Math.floor(innerWidth / 14));
  particles = Array.from({length: count}, () => ({
    x: Math.random() * innerWidth,
    y: Math.random() * innerHeight,
    vx: (Math.random() - 0.5) * 0.4,
    vy: (Math.random() - 0.5) * 0.4,
    s: Math.random() * 2.5 + 0.5,
    alpha: Math.random() * 0.5 + 0.1
  }));
}
function drawParticles(){
  ctx.clearRect(0,0,innerWidth,innerHeight);
  particles.forEach(p => {
    p.x += p.vx + (mouse.x-innerWidth/2)*0.000015;
    p.y += p.vy + (mouse.y-innerHeight/2)*0.000015;
    if(p.x < -10) p.x = innerWidth+10; if(p.x > innerWidth+10) p.x = -10;
    if(p.y < -10) p.y = innerHeight+10; if(p.y > innerHeight+10) p.y = -10;
    ctx.beginPath();
    ctx.arc(p.x, p.y, p.s, 0, Math.PI * 2);
    
    ctx.fillStyle = `hsla(${40 + Math.random() * 40}, 100%, 65%, ${p.alpha * 1.5})`;
    
    ctx.fill();
  });
  requestAnimationFrame(drawParticles);
}
addEventListener('resize', resizeCanvas);
addEventListener('mousemove', e => { mouse.x = e.clientX; mouse.y = e.clientY; }, { passive:true });
resizeCanvas();
drawParticles();

// NamasteMC cart + store filters
const cart = new Map();
const cartItemsEl = document.getElementById('cartItems');
const cartTotalEl = document.getElementById('cartTotal');
const paymentBox = document.getElementById('paymentBox');

function renderCart(){
  if(!cartItemsEl || !cartTotalEl) return;
  cartItemsEl.innerHTML = '';
  let total = 0;
  if(cart.size === 0){
    cartItemsEl.className = 'cart-items empty';
    cartItemsEl.textContent = 'No items yet. Add products from the store.';
  } else {
    cartItemsEl.className = 'cart-items';
    cart.forEach((item, key) => {
      total += item.price * item.qty;
      const row = document.createElement('div');
      row.className = 'cart-row';
      row.innerHTML = `
        <div><b>${item.name}</b><span>${item.category} • Rs. ${item.price} × ${item.qty}</span></div>
        <div class="qty-controls">
          <button aria-label="Remove one ${item.name}" data-cart-minus="${key}">−</button>
          <strong>${item.qty}</strong>
          <button aria-label="Add one ${item.name}" data-cart-plus="${key}">+</button>
        </div>`;
      cartItemsEl.appendChild(row);
    });
  }
  cartTotalEl.textContent = `Rs. ${total}`;
}

document.addEventListener('click', e => {
  const add = e.target.closest('.add-cart');
  if(add){
    const name = add.dataset.name;
    const price = Number(add.dataset.price);
    const category = add.dataset.category;
    const key = `${category}:${name}:${price}`;
    const existing = cart.get(key) || { name, price, category, qty: 0 };
    existing.qty += 1;
    cart.set(key, existing);
    paymentBox?.classList.remove('show');
    renderCart();
    showToast(`${name} added to cart`);
  }
  const minus = e.target.closest('[data-cart-minus]');
  if(minus){
    const key = minus.dataset.cartMinus;
    const item = cart.get(key);
    if(item){ item.qty -= 1; if(item.qty <= 0) cart.delete(key); }
    renderCart();
  }
  const plus = e.target.closest('[data-cart-plus]');
  if(plus){
    const key = plus.dataset.cartPlus;
    const item = cart.get(key);
    if(item){ item.qty += 1; cart.set(key, item); }
    renderCart();
  }
});

document.getElementById('checkoutBtn')?.addEventListener('click', () => {
  if(cart.size === 0){ showToast('Add an item to cart first'); return; }
  paymentBox?.classList.add('show');
  showToast('Scan eSewa QR to pay');
});

const shopTabs = document.getElementById('shopTabs');
shopTabs?.addEventListener('click', e => {
  const btn = e.target.closest('button[data-filter]');
  if(!btn) return;
  shopTabs.querySelectorAll('button').forEach(b => b.classList.remove('active'));
  btn.classList.add('active');
  const filter = btn.dataset.filter;
  
  const catTitle = document.getElementById('currentCategoryTitle');
  if(catTitle) {
      if(filter === 'all') catTitle.innerText = "AVAILABLE PACKAGES";
      else if(filter === 'Rank') catTitle.innerText = "AVAILABLE RANKS";
      else if(filter === 'Shard Booster') catTitle.innerText = "AVAILABLE BOOSTERS";
      else if(filter === 'Crate Key') catTitle.innerText = "AVAILABLE CRATE KEYS";
      else if(filter === 'Coins') catTitle.innerText = "AVAILABLE COINS";
  }

  document.querySelectorAll('[data-shop-category]').forEach(section => {
    section.style.display = (filter === 'all' || section.dataset.shopCategory === filter) ? '' : 'none';
  });
});

renderCart();

// Staff application panel
const openStaffApplication = document.getElementById('openStaffApplication');
const closeStaffApplication = document.getElementById('closeStaffApplication');
const staffApplicationPanel = document.getElementById('staffApplicationPanel');
openStaffApplication?.addEventListener('click', () => {
  staffApplicationPanel?.classList.add('open');
  staffApplicationPanel?.setAttribute('aria-hidden','false');
  setTimeout(()=>staffApplicationPanel?.scrollIntoView({behavior:'smooth', block:'center'}), 80);
});
closeStaffApplication?.addEventListener('click', () => {
  staffApplicationPanel?.classList.remove('open');
  staffApplicationPanel?.setAttribute('aria-hidden','true');
});

// Player login / logout
const loginToggle = document.getElementById('loginToggle');
const loginModal = document.getElementById('loginModal');
const closeLogin = document.getElementById('closeLogin');
const saveLogin = document.getElementById('saveLogin');
const logoutBtn = document.getElementById('logoutBtn');
const loginName = document.getElementById('loginName');
const loginResult = document.getElementById('loginResult');
function refreshLogin(){
  const name = localStorage.getItem('namastePlayerName');
  if(loginToggle){
    loginToggle.textContent = name ? `Logout: ${name}` : 'Login';
    loginToggle.classList.toggle('logged-in', Boolean(name));
  }
  if(loginName && name) loginName.value = name;
}
loginToggle?.addEventListener('click', () => {
  const name = localStorage.getItem('namastePlayerName');
  if(name){
    localStorage.removeItem('namastePlayerName');
    refreshLogin();
    showToast('Logged out');
  } else {
    loginModal?.classList.add('open');
    loginModal?.setAttribute('aria-hidden','false');
  }
});
closeLogin?.addEventListener('click', () => { loginModal?.classList.remove('open'); loginModal?.setAttribute('aria-hidden','true'); });
saveLogin?.addEventListener('click', () => {
  const name = loginName?.value.trim();
  if(!name){ if(loginResult) loginResult.textContent = 'Enter your Minecraft username.'; return; }
  localStorage.setItem('namastePlayerName', name);
  if(loginResult) loginResult.textContent = `Logged in as ${name}`;
  refreshLogin();
  showToast(`Logged in as ${name}`);
  setTimeout(()=>loginModal?.classList.remove('open'), 650);
});
logoutBtn?.addEventListener('click', () => { localStorage.removeItem('namastePlayerName'); refreshLogin(); showToast('Logged out'); });
refreshLogin();

// Discord webhook submissions
const WEBHOOKS = {
  shop: 'https://discordapp.com/api/webhooks/1520393057454002196/90G0diiGWP9VM993daNFv9j0DlOA25jrLAkNYDWSasV4eCo-44idbnqrxHMTMw8xoQnL',
  staff: 'https://discordapp.com/api/webhooks/1520460416860557403/V7oYE6WNCr_IS9NhgVK6jIWN2Ix46IHy4HEXND2uBZAE14JOtptAWgrEQjB-JglGC8do',
  donation: 'https://discordapp.com/api/webhooks/1520459090956914689/qUGQjHwwOMNloMAAZmKf-wm1xv649JvvpOD6eH-fAy26w3bMhJy0GBTQdbtSCTHi4gZ8'
};

function makeOrderId(prefix='NMC'){
  return `${prefix}-${Math.random().toString(36).slice(2,10).toUpperCase()}`;
}
function cartSummary(){
  const items = [];
  let total = 0;
  cart.forEach(item => { items.push(`${item.name} x${item.qty} — Rs. ${item.price * item.qty}`); total += item.price * item.qty; });
  return { items, total };
}
async function postDiscordWebhook(url, embed, fileInput, fallbackAsset){
  const file = fileInput?.files?.[0];
  if(file || fallbackAsset){
    const form = new FormData();
    let attachmentName = 'attachment.png';
    if(file){
      attachmentName = file.name.replace(/[^a-zA-Z0-9._-]/g,'_') || 'payment.png';
      form.append('files[0]', file, attachmentName);
    } else if(fallbackAsset){
      const blob = await fetch(fallbackAsset).then(r => r.blob());
      attachmentName = 'order-banner.png';
      form.append('files[0]', blob, attachmentName);
    }
    embed.image = { url: `attachment://${attachmentName}` };
    form.append('payload_json', JSON.stringify({ username:'NAMASTE MC', embeds:[embed] }));
    const res = await fetch(url, { method:'POST', body:form });
    if(!res.ok) throw new Error('Webhook failed');
    return;
  }
  const res = await fetch(url, { method:'POST', headers:{'Content-Type':'application/json'}, body:JSON.stringify({ username:'NAMASTE MC', embeds:[embed] }) });
  if(!res.ok) throw new Error('Webhook failed');
}

// Shop order webhook
const submitOrderBtn = document.getElementById('submitOrderBtn');
submitOrderBtn?.addEventListener('click', async () => {
  const { items, total } = cartSummary();
  if(!items.length){ showToast('Cart is empty'); return; }
  const ign = document.getElementById('orderIgn')?.value.trim() || localStorage.getItem('namastePlayerName') || 'Not provided';
  const discord = document.getElementById('orderDiscord')?.value.trim() || 'Not provided';
  const screenshot = document.getElementById('orderScreenshot');
  const orderId = makeOrderId('NMC');
  submitOrderBtn.disabled = true;
  submitOrderBtn.textContent = 'Submitting...';
  try{
    await postDiscordWebhook(WEBHOOKS.shop, {
      title: 'New Order',
      color: 0x20c76b,
      fields: [
        { name:'Items', value: items.join('\n').slice(0,1024) || 'None', inline:false },
        { name:'Total', value:`Rs. ${total}`, inline:true },
        { name:'Minecraft IGN', value:ign, inline:true },
        { name:'Discord', value:discord, inline:true },
        { name:'Payment Method', value:'eSewa / UPI', inline:true },
        { name:'Status', value:screenshot?.files?.[0] ? 'Payment Screenshot Submitted' : 'No screenshot uploaded', inline:true },
        { name:'Order ID', value:orderId, inline:false }
      ],
      footer:{ text:`NAMASTE MC • ${new Date().toLocaleString()}` }
    }, screenshot, 'assets/order-banner.png');
    showToast('Order sent to Discord');
    submitOrderBtn.textContent = 'Submitted';
  } catch(err){
    console.error(err);
    showToast('Failed to send order');
    submitOrderBtn.textContent = 'Submit Order';
  } finally { submitOrderBtn.disabled = false; }
});

// Override staff application submit with webhook
const staffApply = document.getElementById('staffApplyForm');
staffApply?.addEventListener('submit', async e => {
  e.preventDefault();
  const values = [...staffApply.querySelectorAll('input, select, textarea')].map(el => el.value.trim());
  const [mc, discord, age, langs, why, exp] = values;
  try{
    await postDiscordWebhook(WEBHOOKS.staff, {
      title:'New Staff Application',
      color:0x13b8d6,
      fields:[
        {name:'Minecraft Username', value:mc || 'N/A', inline:true},
        {name:'Discord Username', value:discord || 'N/A', inline:true},
        {name:'Age', value:age || 'N/A', inline:true},
        {name:'Languages', value:langs || 'N/A', inline:false},
        {name:'Why they want to join', value:(why || 'N/A').slice(0,1024), inline:false},
        {name:'Past experience', value:(exp || 'N/A').slice(0,1024), inline:false}
      ],
      footer:{text:`NAMASTE MC Staff • ${new Date().toLocaleString()}`}
    });
    document.getElementById('staffApplyResult').textContent = 'Application sent to Discord.';
    showToast('Staff application sent');
    staffApply.reset();
  } catch(err){
    console.error(err);
    document.getElementById('staffApplyResult').textContent = 'Failed to send. Please open a Discord ticket.';
    showToast('Failed to send application');
  }
}, true);

// Donation webhook
const donationFormWebhook = document.getElementById('donationForm');
donationFormWebhook?.addEventListener('submit', async e => {
  e.preventDefault();
  const inputs = donationFormWebhook.querySelectorAll('input');
  const name = inputs[0]?.value.trim() || 'N/A';
  const amount = inputs[1]?.value.trim() || 'N/A';
  const fileInput = inputs[2];
  try{
    await postDiscordWebhook(WEBHOOKS.donation, {
      title:'New Donation Submission',
      color:0xf4b735,
      fields:[
        {name:'Name / IGN', value:name, inline:true},
        {name:'Amount', value:`Rs. ${amount}`, inline:true},
        {name:'Status', value:fileInput?.files?.[0] ? 'Payment Screenshot Submitted' : 'No screenshot uploaded', inline:false}
      ],
      footer:{text:`NAMASTE MC Donation • ${new Date().toLocaleString()}`}
    }, fileInput);
    document.getElementById('donationResult').textContent = 'Donation sent to Discord. Thank you for supporting NAMASTE MC.';
    showToast('Donation sent');
    donationFormWebhook.reset();
  } catch(err){
    console.error(err);
    document.getElementById('donationResult').textContent = 'Failed to send. Please open a Discord ticket.';
    showToast('Failed to send donation');
  }
}, true);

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


// Theme Toggle Logic
document.addEventListener('DOMContentLoaded', () => {
    const themeToggle = document.getElementById('themeToggle');
    const currentTheme = localStorage.getItem('theme') || 'dark';
    document.documentElement.setAttribute('data-theme', currentTheme);
    if(themeToggle) {
        themeToggle.innerHTML = currentTheme === 'dark' ? '☀️' : '🌙';
        themeToggle.addEventListener('click', () => {
            let theme = document.documentElement.getAttribute('data-theme');
            let newTheme = theme === 'dark' ? 'light' : 'dark';
            document.documentElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('theme', newTheme);
            themeToggle.innerHTML = newTheme === 'dark' ? '☀️' : '🌙';
        });
    }
});

document.getElementById('copyFooterIp')?.addEventListener('click', () => { document.getElementById('copyIp')?.click(); });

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
