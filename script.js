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
    tabs.forEach(t => t.setAttribute('aria-pressed', String(!filtering && t.dataset.cat === current)));
    count.textContent = !filtering ? '' : shown ? `${shown} ${shown === 1 ? 'dish' : 'dishes'} found`
      : 'No dishes match. Try another word or set Spice to Any.';
  };
  tabs.forEach(t => t.addEventListener('click', () => {
    current = t.dataset.cat; q.value = ''; heat.value = ''; render();
  }));
  q.addEventListener('input', render);
  heat.addEventListener('change', render);
  render();

  // Spice picker.
  const picks = [
    [['Sweet-Skinned Duck, half', '$24'], ['Scallion Pancake', '$5'], ['Sweet and Sour Short Ribs', '$14.50']],
    [['Mapo Tofu', '$15'], ['Dan Dan Noodles', '$9.50'], ['Three Cups Chicken', '$17']],
    [['Sautéed Lamb with Cumin', '$19.50'], ['Red Chili Oil Wontons', '$11.50'], ['Spicy Fish Bites', '$19']],
    [['Poached Fish in Szechuan Hot Chili Oil', '$19'], ['Chicken Wing Dry Pot', '$18.50'], ['Shabu-Shabu Lamb with Spearmint', '$21']]
  ];
  const radios = $$('.levels button');
  let level = 1;
  const choose = n => {
    level = n;
    radios.forEach((b, i) => { b.setAttribute('aria-checked', String(i === n)); b.tabIndex = i === n ? 0 : -1; });
    $('#picks').innerHTML = picks[n].map(([a, b]) => `<li><span>${a}</span><span>${b}</span></li>`).join('');
    $$('#dialFig img').forEach(img => img.classList.toggle('on', +img.dataset.level === n));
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
})();
