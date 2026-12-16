(() => {
  const by = id => document.getElementById(id);
  const filters = document.querySelector('.p-filter');
  if (filters) {
    filters.hidden = false;
    const clippings = [...document.querySelectorAll('.p-clipping')];
    filters.addEventListener('click', e => {
      if (!e.target.matches('button')) return;
      let count = 0;
      for (const el of filters.querySelectorAll('button')) el.setAttribute('aria-pressed', String(el === e.target));
      const choice = e.target.textContent;
      for (const row of clippings) {
        row.hidden = choice !== 'All' && row.dataset.group !== choice;
        if (!row.hidden) count++;
      }
      by('p-total').textContent = count + (count === 1 ? ' article' : ' articles');
    });
  }
  const destination = by('p-destination');
  if (destination) {
    const topic = by('topic'), copy = by('p-copy'), message = by('p-copied');
    function updateDestination() {
      const email = ['firc','payment'].includes(topic.value) ? 'support@salt.pe' : 'contact@salt.pe';
      destination.textContent = email;
      destination.href = 'mailto:' + email;
      message.textContent = '';
    }
    topic.addEventListener('change', updateDestination);
    window.addEventListener('pageshow',updateDestination);
    if (navigator.clipboard && navigator.clipboard.writeText) {
      copy.hidden = false;
      copy.addEventListener('click',async () => {
        try {
          await navigator.clipboard.writeText(destination.textContent);
          message.textContent = 'Email address copied.';
        } catch {
          message.textContent = 'Select and copy the address above.';
        }
      });
    }
    updateDestination();
  }
})();
