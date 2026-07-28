function toggleTheme() {
  document.body.classList.toggle('dark');
}

window.addEventListener('DOMContentLoaded', () => {
  const themeToggle = document.querySelector('[onclick="toggleTheme()"]');
  if (themeToggle) {
    themeToggle.addEventListener('click', toggleTheme);
  }
});
