document.documentElement.classList.add('js');

const menuButton = document.querySelector('[data-menu-button]');
const siteNav = document.querySelector('[data-site-nav]');

if (menuButton && siteNav) {
  menuButton.addEventListener('click', () => {
    const isOpen = menuButton.getAttribute('aria-expanded') === 'true';
    menuButton.setAttribute('aria-expanded', String(!isOpen));
    siteNav.classList.toggle('is-open', !isOpen);
  });

  siteNav.addEventListener('click', (event) => {
    if (event.target.closest('a')) {
      menuButton.setAttribute('aria-expanded', 'false');
      siteNav.classList.remove('is-open');
    }
  });
}

const themeToggle = document.querySelector('[data-theme-toggle]');
if (themeToggle) {
  const root = document.documentElement;
  const themeMeta = document.querySelector('meta[name="theme-color"]');
  const darkQuery = window.matchMedia('(prefers-color-scheme: dark)');
  const readTheme = () => {
    try {
      const saved = localStorage.getItem('ab-theme');
      if (saved === 'light' || saved === 'dark') return saved;
    } catch (error) { /* storage unavailable: follow the system */ }
    return null;
  };
  const applyTheme = (theme) => {
    root.setAttribute('data-theme', theme);
    const label = theme === 'dark' ? themeToggle.dataset.labelLight : themeToggle.dataset.labelDark;
    themeToggle.setAttribute('aria-label', label);
    themeToggle.setAttribute('title', label);
    if (themeMeta) themeMeta.setAttribute('content', theme === 'dark' ? '#121110' : '#ffffff');
  };
  applyTheme(root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light');
  themeToggle.addEventListener('click', () => {
    const next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    applyTheme(next);
    try { localStorage.setItem('ab-theme', next); } catch (error) { /* choice lasts for this visit only */ }
  });
  const followSystem = (event) => {
    if (!readTheme()) applyTheme(event.matches ? 'dark' : 'light');
  };
  if (darkQuery.addEventListener) darkQuery.addEventListener('change', followSystem);
  else if (darkQuery.addListener) darkQuery.addListener(followSystem);
}

const langSwitch = document.querySelector('[data-lang-switch]');
if (langSwitch) {
  const langButton = langSwitch.querySelector('button');
  const langMenu = langSwitch.querySelector('.lang-switch__menu');
  const setLangOpen = (open) => {
    langButton.setAttribute('aria-expanded', String(open));
    langMenu.hidden = !open;
  };
  langButton.addEventListener('click', (event) => {
    event.stopPropagation();
    setLangOpen(langButton.getAttribute('aria-expanded') !== 'true');
  });
  document.addEventListener('click', (event) => {
    if (!langSwitch.contains(event.target)) setLangOpen(false);
  });
  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape') setLangOpen(false);
  });
}

const backToTop = document.querySelector('[data-back-to-top]');
if (backToTop) {
  const toggleBackToTop = () => {
    backToTop.hidden = window.scrollY < 480;
  };
  toggleBackToTop();
  window.addEventListener('scroll', toggleBackToTop, { passive: true });
  backToTop.addEventListener('click', () => {
    const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    window.scrollTo({ top: 0, behavior: reduce ? 'auto' : 'smooth' });
  });
}

const quoteLabel = (form, key, fallback) => form?.dataset[key] || fallback;

const applyQuoteIntent = (form, product, intent) => {
  if (!form) return;
  if (product && form.elements.product) form.elements.product.value = product;
  const sample = quoteLabel(form, 'sampleText', 'I would like to request a sample.');
  if (intent === 'sample' && form.elements.message && !form.elements.message.value.trim()) {
    form.elements.message.value = sample;
  }
};

document.querySelectorAll('[data-quote-open]').forEach((link) => {
  link.addEventListener('click', () => {
    applyQuoteIntent(
      document.querySelector('[data-quote-form]'),
      link.dataset.product || '',
      link.dataset.quoteIntent || ''
    );
  });
});

const quoteForm = document.querySelector('[data-quote-form]');
if (quoteForm) {
  const quoteIntent = new URLSearchParams(window.location.search).get('intent');
  if (quoteIntent) applyQuoteIntent(quoteForm, document.body.dataset.product || '', quoteIntent);
  const quoteFields = ['name', 'email', 'product', 'message'].map((name) => quoteForm.elements[name]);

  const setQuoteError = (field, message) => {
    const error = quoteForm.querySelector(`[data-error-for="${field.name}"]`);
    field.setAttribute('aria-invalid', message ? 'true' : 'false');
    if (error) error.textContent = message;
  };

  const quoteEmailOk = (value) => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);

  quoteForm.addEventListener('input', (event) => {
    const field = event.target;
    if (field instanceof HTMLElement && field.getAttribute('aria-invalid') === 'true') setQuoteError(field, '');
  });

  quoteForm.addEventListener('submit', (event) => {
    event.preventDefault();
    const name = quoteForm.elements.name.value.trim();
    const email = quoteForm.elements.email.value.trim();
    const company = quoteForm.elements.company.value.trim();
    const product = quoteForm.elements.product.value;
    const message = quoteForm.elements.message.value.trim();
    let valid = true;

    if (!name) { setQuoteError(quoteForm.elements.name, quoteLabel(quoteForm, 'errorName', 'Enter your name.')); valid = false; }
    else setQuoteError(quoteForm.elements.name, '');

    if (!email) { setQuoteError(quoteForm.elements.email, quoteLabel(quoteForm, 'errorEmail', 'Enter your email address.')); valid = false; }
    else if (!quoteEmailOk(email)) { setQuoteError(quoteForm.elements.email, quoteLabel(quoteForm, 'errorEmailInvalid', 'Enter a valid email address.')); valid = false; }
    else setQuoteError(quoteForm.elements.email, '');

    if (!product) { setQuoteError(quoteForm.elements.product, quoteLabel(quoteForm, 'errorProduct', 'Choose a product.')); valid = false; }
    else setQuoteError(quoteForm.elements.product, '');

    if (!message) { setQuoteError(quoteForm.elements.message, quoteLabel(quoteForm, 'errorMessage', 'Enter a message.')); valid = false; }
    else setQuoteError(quoteForm.elements.message, '');

    if (!valid) {
      quoteFields.find((field) => field.getAttribute('aria-invalid') === 'true')?.focus();
      return;
    }

    const lines = [
      `${quoteLabel(quoteForm, 'labelName', 'Name')}: ${name}`,
      `${quoteLabel(quoteForm, 'labelEmail', 'Email')}: ${email}`,
      `${quoteLabel(quoteForm, 'labelCompany', 'Company')}: ${company || '—'}`,
      `${quoteLabel(quoteForm, 'labelProduct', 'Product of interest')}: ${product}`,
      '',
      message
    ];
    const subjectPrefix = quoteLabel(quoteForm, 'quoteSubject', 'Quote request');
    const href = `mailto:ohashi@brightbridgegroup.com?subject=${encodeURIComponent(`${subjectPrefix} - ${product}`)}&body=${encodeURIComponent(lines.join('\n'))}`;
    if (typeof window.openQuoteMail === 'function') window.openQuoteMail(href);
    else window.location.href = href;
  });
}

document.querySelectorAll('[data-gallery]').forEach((gallery) => {
  const main = gallery.querySelector('[data-gallery-main]');
  const thumbs = [...gallery.querySelectorAll('[data-gallery-thumb]')];
  if (!main || !thumbs.length) return;

  const show = (index) => {
    const button = thumbs[(index % thumbs.length + thumbs.length) % thumbs.length];
    main.src = button.dataset.src;
    main.alt = button.dataset.alt || '';
    if (button.dataset.srcset) main.srcset = button.dataset.srcset;
    else main.removeAttribute('srcset');
    const picture = main.parentElement;
    const webp = picture && picture.tagName === 'PICTURE' ? picture.querySelector('source[type="image/webp"]') : null;
    if (webp) {
      const toWebp = (value) => value.replace(/\.png(?=(\s|$))/g, '.webp');
      if (/\.png$/.test(button.dataset.src)) webp.setAttribute('srcset', toWebp(button.dataset.srcset || button.dataset.src));
      else webp.removeAttribute('srcset');
    }
    if (button.dataset.width) main.setAttribute('width', button.dataset.width);
    if (button.dataset.height) main.setAttribute('height', button.dataset.height);
    thumbs.forEach((item) => item.setAttribute('aria-pressed', 'false'));
    button.setAttribute('aria-pressed', 'true');
  };

  thumbs.forEach((button, index) => {
    button.addEventListener('click', () => show(index));
  });

  const prev = gallery.querySelector('[data-gallery-prev]');
  const next = gallery.querySelector('[data-gallery-next]');
  if (thumbs.length < 2) {
    prev?.setAttribute('hidden', '');
    next?.setAttribute('hidden', '');
    return;
  }

  const currentIndex = () => {
    const index = thumbs.findIndex((item) => item.getAttribute('aria-pressed') === 'true');
    return index < 0 ? 0 : index;
  };

  prev?.addEventListener('click', () => show(currentIndex() - 1));
  next?.addEventListener('click', () => show(currentIndex() + 1));

  gallery.addEventListener('keydown', (event) => {
    if (event.key !== 'ArrowLeft' && event.key !== 'ArrowRight') return;
    event.preventDefault();
    show(currentIndex() + (event.key === 'ArrowRight' ? 1 : -1));
  });

  const stage = gallery.querySelector('.detail-gallery__stage');
  if (!stage) return;
  stage.addEventListener('pointerdown', (event) => {
    if (event.target.closest('button')) return;
    stage.focus({ preventScroll: true });
  });

  let startX = 0;
  let startY = 0;
  let tracking = false;
  stage.addEventListener('touchstart', (event) => {
    if (event.target.closest('button')) {
      tracking = false;
      return;
    }
    const touch = event.changedTouches[0];
    startX = touch.clientX;
    startY = touch.clientY;
    tracking = true;
  }, { passive: true });
  stage.addEventListener('touchend', (event) => {
    if (!tracking) return;
    tracking = false;
    const touch = event.changedTouches[0];
    const dx = touch.clientX - startX;
    const dy = touch.clientY - startY;
    if (Math.abs(dx) < 40 || Math.abs(dx) < Math.abs(dy)) return;
    show(currentIndex() + (dx < 0 ? 1 : -1));
  }, { passive: true });
});


// v4 motion: content remains visible unless JavaScript is active.
const motionQuery = window.matchMedia('(prefers-reduced-motion: reduce)');
if (!motionQuery.matches) {
  document.querySelectorAll('main .section-heading, main .content-grid, main .intro-grid, main .work-item, main .product-card, main .product-section__heading, main .callout, main .contact-card, main .quote-layout > *').forEach((element) => {
    if (!element.closest('.reveal') && element.getBoundingClientRect().top > window.innerHeight) element.classList.add('reveal');
  });
  const reveals = [...document.querySelectorAll('.reveal')];
  reveals.forEach((element) => {
    const siblings = [...element.parentElement.children].filter((child) => child.matches('.reveal'));
    if (siblings.length > 1) element.style.transitionDelay = `${Math.min(siblings.indexOf(element), 4) * 110}ms`;
  });
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver((entries) => entries.forEach((entry) => {
      if (entry.isIntersecting) { entry.target.classList.add('in'); observer.unobserve(entry.target); }
    }), { threshold: .08, rootMargin: '0px 0px -8% 0px' });
    reveals.forEach((element) => observer.observe(element));
  } else reveals.forEach((element) => element.classList.add('in'));
  const hero = document.querySelector('.hero');
  const spot = document.querySelector('.spot');
  const heroProduct = document.querySelector('.hero-visual img');
  const pin = document.querySelector('.story-pin img');
  const ring = document.querySelector('.about-mark .ring');
  if (hero && spot && heroProduct) {
    let queued = false;
    const updateMotion = () => {
      const progress = Math.max(0, Math.min(1, window.scrollY / hero.offsetHeight));
      spot.style.setProperty('--sx', `${progress * 160 - 40}px`);
      spot.style.setProperty('--sy', `${progress * 120}px`);
      heroProduct.style.transform = `translate3d(0,${progress * -60}px,0) scale(${1 - progress * .12})`;
      if (pin) {
        const box = pin.parentElement.getBoundingClientRect();
        const amount = Math.max(0, Math.min(1, 1 - box.top / window.innerHeight));
        pin.style.transform = `scale(${.86 + amount * .14})`;
      }
      if (ring) {
        const box = ring.getBoundingClientRect();
        const amount = Math.max(0, Math.min(1, 1 - box.top / window.innerHeight));
        ring.style.transform = `scale(${.8 + amount * .3})`;
      }
      queued = false;
    };
    window.addEventListener('scroll', () => {
      if (!queued) { queued = true; requestAnimationFrame(updateMotion); }
    }, { passive: true });
    updateMotion();
  }
}

// Native horizontal scrolling is the no-script baseline; this adds controls and the progress display.
document.querySelectorAll('[data-carousel]').forEach((root) => {
  const track = root.querySelector('[data-track]');
  if (!track) return;
  const slides = [...track.children];
  const count = root.querySelector('[data-count]');
  const bar = root.querySelector('[data-bar]');
  const prev = root.querySelector('[data-prev]');
  const next = root.querySelector('[data-next]');
  const maxX = () => Math.max(0, track.scrollWidth - track.clientWidth);
  const position = (index) => Math.min(maxX(), Math.max(0, slides[index].getBoundingClientRect().left - track.getBoundingClientRect().left + track.scrollLeft));
  const current = () => {
    let best = 0, distance = Infinity;
    slides.forEach((slide, i) => { const d = Math.abs(position(i) - track.scrollLeft); if (d < distance) { best = i; distance = d; } });
    return best;
  };
  let frame = 0, pending = null;
  const go = (index) => {
    const target = Math.max(0, Math.min(slides.length - 1, index));
    const from = track.scrollLeft, to = position(target);
    cancelAnimationFrame(frame);
    if (motionQuery.matches) { track.scrollLeft = to; return; }
    pending = target;
    track.style.scrollSnapType = 'none';
    const start = performance.now();
    const step = (now) => {
      const p = Math.min(1, Math.max(0, (now - start) / 650));
      const e = p < .5 ? 4 * p * p * p : 1 - Math.pow(-2 * p + 2, 3) / 2;
      track.scrollLeft = from + (to - from) * e;
      if (p < 1) frame = requestAnimationFrame(step);
      else { pending = null; track.style.scrollSnapType = ''; }
    };
    frame = requestAnimationFrame(step);
  };
  const base = () => (pending === null ? current() : pending);
  const update = () => {
    const index = current(), max = maxX();
    if (count) count.textContent = `${String(index + 1).padStart(2, '0')} / ${String(slides.length).padStart(2, '0')}`;
    if (bar) { const progress = max ? .1 + .9 * track.scrollLeft / max : 1; bar.style.setProperty('--p', String(progress)); bar.parentElement.style.setProperty('--p', String(progress)); }
    if (prev) prev.disabled = track.scrollLeft <= 2;
    if (next) next.disabled = track.scrollLeft >= max - 2;
  };
  track.addEventListener('scroll', () => requestAnimationFrame(update), { passive: true });
  window.addEventListener('resize', update);
  prev?.addEventListener('click', () => go(base() - 1));
  next?.addEventListener('click', () => go(base() + 1));
  track.tabIndex = 0;
  track.addEventListener('keydown', (event) => {
    if (event.key === 'ArrowRight' || event.key === 'ArrowLeft') { event.preventDefault(); go(base() + (event.key === 'ArrowRight' ? 1 : -1)); }
  });
  let drag = null;
  track.addEventListener('pointerdown', (event) => {
    if (event.pointerType === 'mouse' && event.button === 0) drag = { x: event.clientX, left: track.scrollLeft, moved: false };
  });
  window.addEventListener('pointermove', (event) => {
    if (!drag) return;
    const dx = event.clientX - drag.x;
    if (Math.abs(dx) > 5) { drag.moved = true; track.classList.add('dragging'); track.scrollLeft = drag.left - dx; }
  });
  window.addEventListener('pointerup', () => {
    if (!drag) return;
    const moved = drag.moved;
    drag = null;
    if (!moved) return;
    const index = current();
    track.classList.remove('dragging');
    go(index);
    const stop = (event) => { event.preventDefault(); event.stopPropagation(); };
    track.addEventListener('click', stop, { once: true, capture: true });
    setTimeout(() => track.removeEventListener('click', stop, true), 50);
  });
  root.carousel = { go, current, next: () => go(base() + 1) };
  update();
});
