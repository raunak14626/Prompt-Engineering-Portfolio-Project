(function() {
  // ── Portfolio Setup Modal ──
  const SETUP_KEY = 'pe_portfolio_setup_done';

  function showSetupModal() {
    // Build modal DOM
    const overlay = document.createElement('div');
    overlay.id = 'portfolioSetupOverlay';
    overlay.style.cssText = `
      position:fixed; top:0; left:0; width:100%; height:100%;
      background:rgba(0,0,0,0.65); z-index:9999;
      display:flex; align-items:center; justify-content:center;
    `;

    const card = document.createElement('div');
    card.className = 'card p-4';
    card.style.cssText = 'max-width:520px; width:90%;';
    card.innerHTML = `
      <h3 style="text-align:center; margin-bottom:16px;">🛠️ Portfolio Setup</h3>
      <p style="text-align:center; margin-bottom:24px;">
        Would you like to use a <strong>default portfolio</strong> with sample data,
        or <strong>create your own</strong> using the defaults as placeholders?
      </p>
      <div style="display:flex; gap:12px; justify-content:center; flex-wrap:wrap;">
        <button id="btnUseDefault" class="btn btn-primary" style="min-width:140px;">
          📋 Use Defaults
        </button>
        <button id="btnCreateOwn" class="btn btn-outline-primary" style="min-width:140px;">
          ✏️ Create My Own
        </button>
      </div>
      <p id="setupModalMsg" style="text-align:center; margin-top:16px; font-size:0.9rem;"></p>
    `;

    overlay.appendChild(card);
    document.body.appendChild(overlay);

    document.getElementById('btnUseDefault').addEventListener('click', function() {
      setPortfolioChoice('default');
    });
    document.getElementById('btnCreateOwn').addEventListener('click', function() {
      setPortfolioChoice('own');
    });
  }

  function setPortfolioChoice(choice) {
    const msg = document.getElementById('setupModalMsg');
    msg.textContent = 'Applying...';
    fetch('/portfolio/setup', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ choice: choice })
    })
    .then(function(r) { return r.json(); })
    .then(function(data) {
      if (data.success) {
        localStorage.setItem(SETUP_KEY, 'true');
        document.getElementById('portfolioSetupOverlay').remove();
        msg.textContent = '';
        if (choice === 'default') {
          window.location.href = '/portfolio/view';
        } else {
          // Start wizard flow
          startWizard();
        }
      } else {
        msg.textContent = 'Error: ' + (data.message || 'Something went wrong');
      }
    })
    .catch(function(err) {
      msg.textContent = 'Network error. Try again.';
    });
  }

  // ── Step-by-Step Wizard ──
  function startWizard() {
    // Redirect to profile edit which will now be question-based
    window.location.href = '/profile/edit/wizard';
  }

  // ── Wizard Step Controller (on /profile/edit/wizard) ──
  function initWizard() {
    var steps = ['profile', 'skills', 'projects', 'achievements'];
    var currentStep = parseInt(document.body.getAttribute('data-wizard-step') || '0');

    // Show only current step
    function showStep(idx) {
      for (var i = 0; i < steps.length; i++) {
        var el = document.getElementById('wizard-step-' + steps[i]);
        if (el) el.style.display = (i === idx) ? 'block' : 'none';
      }
      // Update progress indicator
      var dots = document.querySelectorAll('.wizard-dot');
      dots.forEach(function(dot, i) {
        if (i < idx) dot.className = 'wizard-dot completed';
        else if (i === idx) dot.className = 'wizard-dot active';
        else dot.className = 'wizard-dot';
      });
    }

    showStep(currentStep);

    // Next button
    var nextBtns = document.querySelectorAll('.wizard-next');
    nextBtns.forEach(function(btn) {
      btn.addEventListener('click', function(e) {
        e.preventDefault();
        var form = btn.closest('form');
        if (form) {
          // Submit via fetch
          var fd = new FormData(form);
          fetch(form.action, { method: 'POST', body: fd })
            .then(function(r) { return r.json(); })
            .then(function(data) {
              if (data.success) {
                var nextIdx = currentStep + 1;
                if (nextIdx >= steps.length) {
                  window.location.href = '/portfolio/view';
                } else {
                  showStep(nextIdx);
                  currentStep = nextIdx;
                  document.body.setAttribute('data-wizard-step', nextIdx);
                }
              } else {
                showWizardErrors(data.errors || {});
              }
            });
        }
      });
    });

    // Skip button
    var skipBtns = document.querySelectorAll('.wizard-skip');
    skipBtns.forEach(function(btn) {
      btn.addEventListener('click', function(e) {
        e.preventDefault();
        var nextIdx = currentStep + 1;
        if (nextIdx >= steps.length) {
          window.location.href = '/portfolio/view';
        } else {
          showStep(nextIdx);
          currentStep = nextIdx;
          document.body.setAttribute('data-wizard-step', nextIdx);
        }
      });
    });
  }

  function showWizardErrors(errors) {
    // Clear old errors
    document.querySelectorAll('.wizard-error').forEach(function(el) { el.textContent = ''; });
    for (var field in errors) {
      var el = document.getElementById('error-' + field);
      if (el) el.textContent = errors[field];
    }
  }

  // ── Auto-detect page and init ──
  var path = window.location.pathname;

  if (path === '/profile/' || path === '/profile') {
    // Show setup modal if not already done
    if (!localStorage.getItem(SETUP_KEY)) {
      showSetupModal();
    }
  }

  if (path === '/profile/edit/wizard') {
    initWizard();
  }
})();
