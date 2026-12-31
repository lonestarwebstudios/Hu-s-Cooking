(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];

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
    $$('.hours tr').forEach(tr => tr.classList.toggle('today', tr.dataset.d.split(' ').includes(String(day))));
  };
  openStatus();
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
    current = t.dataset.cat; q.value = ''; heat.value = ''; render();
  }));
  q.addEventListener('input', render);
  heat.addEventListener('change', render);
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
  $$('.thumb').forEach(a => a.addEventListener('click', ev => {
    ev.preventDefault();
    $('#photoImg').src = a.href;
    $('#photoImg').alt = a.dataset.name;
    $('#photoName').textContent = a.dataset.name;
    box.showModal();
  }));
  box.addEventListener('click', ev => { if (ev.target === box) box.close(); });

  // Spice picker.
  const captions = ['Corn and salted egg yolk', 'Eggplant in garlic sauce', 'Spicy fish bites', 'A dry pot'];
  const radios = $$('.levels button');
  let level = 1;
  const choose = n => {
    level = n;
    radios.forEach((b, i) => { b.setAttribute('aria-checked', String(i === n)); b.tabIndex = i === n ? 0 : -1; });
    $$('.picks').forEach(u => u.classList.toggle('on', +u.dataset.level === n));
    $$('.frame img').forEach(img => img.classList.toggle('on', +img.dataset.level === n));
    $('#dialCap').textContent = captions[n];
  };
  radios.forEach((b, i) => {
    b.addEventListener('click', () => choose(i));
    b.addEventListener('keydown', ev => {
      const step = { ArrowRight: 1, ArrowDown: 1, ArrowLeft: -1, ArrowUp: -1 }[ev.key];
      if (!step) return;
      ev.preventDefault();
      const n = (i + step + 4) % 4;
      choose(n); radios[n].focus();
    });
  });
  choose(1);
  $('#showLevel').addEventListener('click', () => {
    q.value = ''; heat.value = String(level); render();
    $('#menu').scrollIntoView();
  });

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
