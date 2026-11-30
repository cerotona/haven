const header = document.getElementById('nav');
const menu = document.getElementById('menu');
const navigation = document.getElementById('primary-nav');
const mobileLayout = matchMedia('(max-width: 800px)');

function updateHeader() {
  header.classList.toggle('scrolled', scrollY > 30);
}

function setMenuOpen(isOpen) {
  navigation.classList.toggle('is-open', isOpen);
  menu.setAttribute('aria-expanded', String(isOpen));
}

updateHeader();
addEventListener('scroll', updateHeader, { passive: true });
menu.addEventListener('click', () => setMenuOpen(!navigation.classList.contains('is-open')));
mobileLayout.addEventListener('change', () => setMenuOpen(false));

navigation.querySelectorAll('a').forEach(link => {
  link.addEventListener('click', () => setMenuOpen(false));
});

document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && navigation.classList.contains('is-open')) {
    setMenuOpen(false);
    menu.focus();
  }
});
