document.addEventListener('DOMContentLoaded', () => {
  document.querySelectorAll('.chip input').forEach(cb => {
    cb.addEventListener('change', () => cb.closest('.chip').classList.toggle('active', cb.checked));
  });
  document.querySelectorAll('.news-react form').forEach(form => {
    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const btn = form.querySelector('button');
      btn.disabled = true;
      try {
        const res = await fetch(form.action, {method: 'POST', body: new FormData(form), headers: {'X-Requested-With': 'XMLHttpRequest'}});
        if (res.ok) {
          btn.style.transform = 'scale(1.2)';
          setTimeout(() => btn.style.transform = '', 200);
        }
      } catch (err) { console.warn('react failed', err); }
      finally { btn.disabled = false; }
    });
  });
});