try {
  document.documentElement.dataset.theme = localStorage.getItem('portfolio-theme') || 'light';
} catch {
  document.documentElement.dataset.theme = 'light';
}
