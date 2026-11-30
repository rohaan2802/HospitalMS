/* ── Shared nav helpers ── */
(function(){
  // highlight active nav item
  const page = location.pathname.split('/').pop() || 'index.html';
  document.querySelectorAll('.nav-item').forEach(a=>{
    const href = a.getAttribute('href');
    if(href === page) a.classList.add('active');
    else a.classList.remove('active');
  });

  // mobile hamburger
  const btn = document.getElementById('hamburgerBtn');
  const sidebar = document.getElementById('sidebar');
  if(btn && sidebar){
    btn.addEventListener('click',()=>sidebar.classList.toggle('open'));
    document.addEventListener('click',e=>{
      if(!sidebar.contains(e.target) && e.target!==btn) sidebar.classList.remove('open');
    });
  }

  // date badge
  const el = document.getElementById('currentDate');
  if(el){
    el.textContent = new Date().toLocaleDateString('en-GB',{weekday:'long',day:'numeric',month:'long',year:'numeric'});
  }

  // theme toggle
  const defaultTheme = localStorage.getItem('ipmh-theme') || 'dark';
  document.body.classList.toggle('light-mode', defaultTheme === 'light');

  const headerActions = document.querySelector('.page-header-actions');
  if (headerActions && !headerActions.querySelector('.theme-toggle')) {
    const toggleBtn = document.createElement('button');
    toggleBtn.type = 'button';
    toggleBtn.className = 'theme-toggle';
    toggleBtn.setAttribute('aria-label', 'Toggle theme');
    toggleBtn.innerHTML = '<span class="theme-icon">☀</span><span class="theme-label">Light</span>';

    const updateToggleText = () => {
      const isLight = document.body.classList.contains('light-mode');
      toggleBtn.innerHTML = isLight
        ? '<span class="theme-icon">🌙</span><span class="theme-label">Dark</span>'
        : '<span class="theme-icon">☀</span><span class="theme-label">Light</span>';
      localStorage.setItem('ipmh-theme', isLight ? 'light' : 'dark');
    };

    toggleBtn.addEventListener('click', () => {
      document.body.classList.toggle('light-mode');
      updateToggleText();
    });

    updateToggleText();
    headerActions.appendChild(toggleBtn);
  }

  // toast system
  window.showToast = function(msg, type='success'){
    let container = document.getElementById('toastContainer');
    if(!container){
      container = document.createElement('div');
      container.id = 'toastContainer';
      document.body.appendChild(container);
    }
    const t = document.createElement('div');
    t.className = 'toast' + (type==='error'?' error':'');
    t.textContent = msg;
    container.appendChild(t);
    setTimeout(()=>t.remove(), 3500);
  };

  // modal helpers
  window.openModal = function(id){ document.getElementById(id).classList.add('open'); };
  window.closeModal = function(id){ document.getElementById(id).classList.remove('open'); };
  document.addEventListener('click', e=>{
    if(e.target.classList.contains('modal-overlay')) e.target.classList.remove('open');
    if(e.target.classList.contains('modal-close')){
      e.target.closest('.modal-overlay').classList.remove('open');
    }
  });

  // back to top (clear arrow, responsive)
  if (!document.getElementById('backToTop')) {
    const btnTop = document.createElement('button');
    btnTop.id = 'backToTop';
    btnTop.type = 'button';
    btnTop.setAttribute('aria-label', 'Back to top');
    btnTop.title = 'Back to top';
    btnTop.innerHTML = '<svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 5l-7 8h4.5v6h5v-6H19l-7-8z" fill="currentColor"/></svg>';
    document.body.appendChild(btnTop);

    const toggleTop = () => {
      const y = window.scrollY || document.documentElement.scrollTop || 0;
      btnTop.classList.toggle('visible', y > 280);
    };
    window.addEventListener('scroll', toggleTop, { passive: true });
    toggleTop();
    btnTop.addEventListener('click', () => {
      window.scrollTo({ top: 0, behavior: 'smooth' });
    });
  }
})();
