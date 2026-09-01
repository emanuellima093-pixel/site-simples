'use strict'
const switcher = document.querySelector('.btn');

if (switcher) {
  switcher.addEventListener('click', function () {
  document.body.classList.toggle('dark-theme');
  document.body.classList.toggle('light-theme');

  const isDark = document.body.classList.contains('dark-theme');
  this.textContent = isDark ? 'Dark' : 'Light';
  });
}
