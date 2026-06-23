(function(){
  const toggleBtn = document.getElementById('themeToggle');
  if(!toggleBtn) return;

  const STORAGE_KEY = 'pe_theme';

  function applyTheme(theme){
    if(theme === 'dark') document.documentElement.setAttribute('data-theme','dark');
    else document.documentElement.removeAttribute('data-theme');
  }

  function init(){
    const stored = localStorage.getItem(STORAGE_KEY);
    if(stored === 'dark') applyTheme('dark');
    else applyTheme('light');
  }

  toggleBtn.addEventListener('click', function(){
    const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
    const next = isDark ? 'light' : 'dark';
    if(next === 'dark'){
      localStorage.setItem(STORAGE_KEY,'dark');
      applyTheme('dark');
    }else{
      localStorage.removeItem(STORAGE_KEY);
      applyTheme('light');
    }
  });

  init();
})();

