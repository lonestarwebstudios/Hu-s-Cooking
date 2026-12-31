(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const calm = matchMedia('(prefers-reduced-motion: reduce)');
  const arrive = (items, from = 'translateY(14px)') => {
    if (calm.matches) return;
    items.slice(0, 12).forEach((el, i) => el.animate(
      [{ opacity: 0, transform: from }, { opacity: 1, transform: 'none' }],
      { duration: 320, delay: i * 35, easing: 'cubic-bezier(.2,.7,.2,1)', fill: 'backwards' }));
  };
  const arriveDishes = () => arrive($$('.cat:not([hidden]) li:not([hidden])'));

  // Open or closed right now, in Houston time.
  const openStatus = () => {
    const parts = Object.fromEntries(new Intl.DateTimeFormat('en-US', {
      timeZone: 'America/Chicago', weekday: 'short', hour: '2-digit', minute: '2-digit', hourCycle: 'h23'
    }).formatToParts(new Date()).map(p => [p.type, p.value]));
    const day = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(parts.weekday);
    const now = +parts.hour * 60 + +parts.minute;
    const late = day >= 3;
    const close = late ? 22 : 21;
    let text, open = true;
    if (now >= 660 && now < 900) text = 'Open now until 3pm';
    else if (now >= 1020 && now < close * 60) text = `Open now until ${close - 12}pm`;
    else {
      open = false;
      text = now < 660 ? 'Closed now. Opens today at 11am'
        : now < 1020 ? 'Closed now. Dinner starts at 5pm'
        : 'Closed now. Opens tomorrow at 11am';
    }
    const el = $('#openNow');
    el.textContent = text;
    el.classList.toggle('is-open', open);
    // Today's two sittings drawn on an 11am to 10pm line, with a marker for the time now.
    const at = m => (m - 660) / 660 * 100 + '%';
    const day$ = $('#day');
    day$.hidden = false;
    day$.style.setProperty('--end', at(close * 60));
    day$.style.setProperty('--now', at(Math.min(Math.max(now, 660), close * 60)));
    $('#closeTick').textContent = `${close - 12}pm`;
    $('#nowMark').hidden = now < 660 || now > close * 60;
    $('#dayNote').textContent = text.charAt(0).toLowerCase() + text.slice(1);
    $$('.hours tr').forEach(tr => tr.classList.toggle('today', tr.dataset.d.split(' ').includes(String(day))));
  };
  openStatus();
  // The marker travels to the current time when the hours scroll into view.
  new IntersectionObserver((entries, o) => entries.forEach(en => {
    if (en.isIntersecting) { $('#day').classList.add('seen'); o.disconnect(); }
  }), { threshold: .8 }).observe($('#day'));
  setInterval(openStatus, 60000);

  // Menu: one section at a time, unless searching or filtering by spice.
  const cats = $$('.cat'), tabs = $$('#tabs button'), q = $('#q'), heat = $('#heatSel'), count = $('#count');
  let current = 'm-chef';
  const render = () => {
    const term = q.value.trim().toLowerCase();
    const level = heat.value;
    const filtering = term !== '' || level !== '';
    let shown = 0;
    cats.forEach(cat => {
      let any = 0;
      $$('li', cat).forEach(li => {
        // Drinks have no spice rating, so a spice filter leaves them out.
        const rated = cat.id !== 'm-drinks' && cat.id !== 'm-beer';
        const hit = (!term || li.textContent.toLowerCase().includes(term)) &&
          (level === '' || (rated && li.dataset.heat === level));
        li.hidden = filtering && !hit;
        if (!li.hidden) any++;
      });
      cat.hidden = filtering ? !any : cat.id !== current;
      if (filtering) shown += any;
    });
    tabs.forEach(t => {
      const on = !filtering && t.dataset.cat === current;
      t.setAttribute('aria-pressed', String(on));
      if (on && t.parentElement.scrollWidth > t.parentElement.clientWidth) {
        t.parentElement.scrollLeft = t.offsetLeft - t.parentElement.offsetLeft - 16;
      }
    });
    $('#cats').classList.toggle('filtering', filtering);
    const i = tabs.findIndex(t => t.dataset.cat === current);
    const next = tabs[i + 1];
    $('#nextCat').hidden = filtering || !next;
    if (next) $('#nextCat').textContent = 'Next: ' + next.textContent;
    count.textContent = !filtering ? '' : shown ? `${shown} ${shown === 1 ? 'dish' : 'dishes'} found`
      : 'No dishes match. Try another word or set Spice to Any.';
  };
  tabs.forEach(t => t.addEventListener('click', () => {
    current = t.dataset.cat; q.value = ''; heat.value = ''; render(); arriveDishes();
  }));
  q.addEventListener('input', render);
  heat.addEventListener('change', () => { render(); arriveDishes(); });
  render();

  const toList = () => $('#cats').scrollIntoView();
  $('#nextCat').addEventListener('click', () => {
    tabs[tabs.findIndex(t => t.dataset.cat === current) + 1].click();
    toList();
  });

  // Jump from a photo card or a suggestion straight to the dish in the menu.
  $$('[data-dish]').forEach(a => a.addEventListener('click', ev => {
    ev.preventDefault();
    const li = document.getElementById(a.dataset.dish);
    current = li.closest('.cat').id; q.value = ''; heat.value = ''; render();
    $$('.found').forEach(x => x.classList.remove('found'));
    li.classList.add('found');
    li.scrollIntoView({ block: 'center' });
    setTimeout(() => li.classList.remove('found'), 2600);
  }));

  // Tap a menu photo to see it larger.
  const box = $('#photo');
  $$('.thumb').forEach(a => a.addEventListener('click', async ev => {
    ev.preventDefault();
    const big = $('#photoImg'), small = $('img', a);
    big.src = a.href;
    big.alt = a.dataset.name;
    $('#photoName').textContent = a.dataset.name;
    if (!document.startViewTransition || calm.matches) { box.showModal(); return; }
    await big.decode().catch(() => {});
    small.style.viewTransitionName = 'dish';
    const t = document.startViewTransition(() => {
      small.style.viewTransitionName = '';
      big.style.viewTransitionName = 'dish';
      box.showModal();
    });
    t.finished.finally(() => { big.style.viewTransitionName = ''; });
  }));
  box.addEventListener('click', ev => { if (ev.target === box) box.close(); });

  // Spice picker.
  const captions = ['Shrimp with broccoli', 'Eggplant in garlic sauce', 'Spicy fish bites', 'A dry pot'];
  const radios = $$('.levels button');
  let level = 1;
  const choose = n => {
    level = n;
    radios.forEach((b, i) => { b.setAttribute('aria-checked', String(i === n)); b.tabIndex = i === n ? 0 : -1; });
    $$('.picks').forEach(u => u.classList.toggle('on', +u.dataset.level === n));
    $$('.frame img').forEach(img => img.classList.toggle('on', +img.dataset.level === n));
    $('#dialCap').textContent = captions[n];
  };
  const turn = (n, before) => {
    if (calm.matches || n === before) return;
    const dir = n > before ? 1 : -1;
    $('.frame img.on').animate(
      [{ transform: `rotate(${-100 * dir}deg) scale(.82)`, opacity: 0 }, { transform: 'none', opacity: 1 }],
      { duration: 650, easing: 'cubic-bezier(.2,.8,.2,1)' });
    arrive($$('.picks.on li'), 'translateX(-22px)');
  };
  const pickLevel = n => { const before = level; choose(n); turn(n, before); };
  radios.forEach((b, i) => {
    b.addEventListener('click', () => pickLevel(i));
    b.addEventListener('keydown', ev => {
      const step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[ev.key];
      if (!step) return;
      ev.preventDefault();
      const n = (i + step + 4) % 4;
      pickLevel(n); radios[n].focus();
    });
  });
  choose(1);
  $('#showLevel').addEventListener('click', () => {
    q.value = ''; heat.value = String(level); render();
    $('#menu').scrollIntoView();
  });

  // Catering order builder. Nothing is sent or stored: it writes an email the visitor sends.
  const money = n => '$' + n.toFixed(2);
  const trays = $$('#trays dl > div').map(row => {
    const dt = $('dt', row), name = dt.childNodes[0].textContent.trim();
    const price = +$('dd', row).textContent.replace(/[^0-9.]/g, '');
    const step = document.createElement('span');
    step.className = 'step';
    step.innerHTML = '<button type="button">\u2212</button><output>0</output><button type="button">+</button>';
    const [less, more] = $$('button', step);
    less.setAttribute('aria-label', 'Remove one tray of ' + name);
    more.setAttribute('aria-label', 'Add one tray of ' + name);
    row.append(step);
    const tray = { name, price, qty: 0, row, out: $('output', step), group: $('h3', row.closest('dl').parentElement).textContent };
    less.addEventListener('click', () => { tray.qty = Math.max(0, tray.qty - 1); update(); });
    more.addEventListener('click', () => { tray.qty++; update(); });
    return tray;
  });
  let shownTotal = 0, people = 0, frame = 0;
  const orderText = total => ['Hello, I would like to ask about a catering order.', '',
    'Date and time needed: ', 'Pickup, or delivery address: ', 'Name and phone: ',
    ...(people ? ['Number of people: ' + people] : []), '',
    ...trays.filter(t => t.qty).map(t => `${t.qty} x ${t.name} (${money(t.qty * t.price)})`), '',
    'Food total: ' + money(total) + ', before tax and delivery.', 'Please confirm the order and the final price.'].join('\n');
  const total = () => trays.reduce((sum, t) => sum + t.qty * t.price, 0);
  const update = () => {
    const sum = total(), count = trays.reduce((n, t) => n + t.qty, 0), short = 150 - sum;
    trays.forEach(t => { t.out.textContent = t.qty; t.row.classList.toggle('picked', t.qty > 0); });
    $('#order').hidden = !count;
    $('#orderCount').textContent = `${count} ${count === 1 ? 'tray' : 'trays'}` +
      (people && count ? `, about ${money(sum / people)} a person` : '');
    $('#orderMeter').style.width = Math.min(100, sum / 1.5) + '%';
    $('#orderNote').textContent = short > 0 ? `Add ${money(short)} more to reach the $150 minimum.` : 'Over the $150 minimum.';
    const mail = $('#orderEmail');
    mail.setAttribute('aria-disabled', String(short > 0));
    mail.href = short > 0 ? '#catering' : 'mailto:txhuscooking@gmail.com?subject=' +
      encodeURIComponent('Catering order request') + '&body=' + encodeURIComponent(orderText(sum));
    // The total counts up or down to its new value.
    cancelAnimationFrame(frame);
    const from = shownTotal, began = performance.now();
    shownTotal = sum;
    const tick = now => {
      const k = calm.matches ? 1 : Math.min(1, (now - began) / 450);
      $('#orderTotal').textContent = money(from + (sum - from) * (1 - Math.pow(1 - k, 3)));
      if (k < 1) frame = requestAnimationFrame(tick);
    };
    tick(began);
  };
  $('#guestForm').hidden = false;
  $('#guestForm').addEventListener('submit', ev => {
    ev.preventDefault();
    people = +$('#guests').value;
    trays.forEach(t => t.qty = 0);
    const add = (names, times) => {
      for (let i = 0; i < times; i++) trays.find(t => t.name === names[i % names.length]).qty++;
    };
    add(['Vegetable Egg Rolls', 'Pan-Fried Pork Dumplings'], Math.ceil(people / 10));
    add(["General Tso's Chicken", 'Mongolian Beef', 'Stir-Fried String Beans', 'Three Cup Chicken', 'Twice Cooked Pork', 'Home-Style Tofu'], Math.ceil(people / 7));
    add(['House Combination Fried Rice', 'Vegetable Fried Noodles', 'Vegetable Fried Rice', 'House Combination Fried Noodles'], Math.ceil(people / 7));
    update();
    arrive($$('#trays .picked'), 'translateX(-18px)');
    $('#trays').scrollIntoView({ block: 'nearest' });
  });
  $('#orderEmail').addEventListener('click', ev => { if (total() < 150) ev.preventDefault(); });
  $('#orderCopy').addEventListener('click', async ev => {
    const b = ev.target;
    try { await navigator.clipboard.writeText(orderText(total())); b.textContent = 'Copied'; }
    catch { b.textContent = 'Copy did not work'; }
    setTimeout(() => b.textContent = 'Copy', 1800);
  });
  $('#orderClear').addEventListener('click', () => { people = 0; trays.forEach(t => t.qty = 0); update(); });

  // Keep the sticky menu categories just below the header, and mark the section in view.
  const header = $('.nav');
  // On phones only the row of links stays on screen; the logo row scrolls away (Order is in the bottom bar).
  const setNavHeight = () => {
    const row = $('.nav nav');
    const hide = matchMedia('(max-width:860px)').matches ? Math.max(0, row.offsetTop - 6) : 0;
    header.style.top = -hide + 'px';
    document.documentElement.style.setProperty('--navh', header.offsetHeight - hide + 'px');
  };
  setNavHeight();
  addEventListener('resize', setNavHeight);
  const links = $$('.nav nav a');
  const watch = new IntersectionObserver(entries => entries.forEach(en => {
    links.forEach(l => {
      if (l.hash === '#' + en.target.id) l.setAttribute('aria-current', String(en.isIntersecting));
    });
  }), { rootMargin: '-45% 0px -50% 0px' });
  ['menu', 'lunch', 'catering', 'visit'].forEach(id => watch.observe(document.getElementById(id)));
})();
