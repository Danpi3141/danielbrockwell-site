// The Sort by buttons on the list pages. The lists come from the server A to Z; Newest puts the
// latest updated first (data-date), and entries with the same date stay A to Z. The items
// themselves are moved, so the keyboard and screen readers follow the order on the screen.
// Without this script the buttons are hidden (site.css) and the lists stay A to Z.
const lists = [...document.querySelectorAll('[data-sort]')].map((el) => ({ el, az: [...el.children] }));
const newest = document.getElementById('sort-new');
let shown = false;
const apply = () => {
  if (newest.checked === shown) return;
  shown = newest.checked;
  for (const { el, az } of lists) {
    el.append(...(shown ? [...az].sort((a, b) => b.dataset.date.localeCompare(a.dataset.date)) : az));
  }
};
for (const r of document.querySelectorAll('input[name="sort"]')) r.addEventListener('change', apply);
addEventListener('pageshow', apply);   // a browser may put back the choice after Back or a reload
apply();
