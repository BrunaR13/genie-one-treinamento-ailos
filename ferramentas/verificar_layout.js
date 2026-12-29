// Cole no console do navegador (ou rode via Chrome DevTools) com o deck aberto.
// Lista, por slide, até onde vai o conteúdo (em px de um slide 1280x720).
// Acima de ~690 o conteúdo encosta no rodapé.
(() => {
  const out = [];
  document.querySelectorAll('section.slide').forEach((s, k) => {
    const prev = s.style.display; s.style.display = 'flex';
    const sr = s.getBoundingClientRect(); const sc = sr.height / 720;
    let maxB = 0;
    s.querySelectorAll('*').forEach(el => {
      if (el.closest('aside') || el.closest('.footer') || el.classList.contains('bar')) return;
      const r = el.getBoundingClientRect(); if (r.height > 0) maxB = Math.max(maxB, (r.bottom - sr.top) / sc);
    });
    s.style.display = prev;
    out.push(`${k + 1}:${Math.round(maxB)}${maxB > 690 ? ' ⚠️' : ''}`);
  });
  return out.join('  ');
})();

// Guia de bolso: altura da página em mm (precisa ser <= 297 para caber em A4)
// (() => { const p=document.querySelector('.page'); p.style.minHeight='0';
//   return Math.round(p.getBoundingClientRect().height/(p.getBoundingClientRect().width/210)); })();
