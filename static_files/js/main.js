/* ============================================
   EventHub — Main JavaScript
   ============================================ */

document.addEventListener('DOMContentLoaded', function () {

  // ─── Active Nav Highlighting ─────────────────────────
  (function () {
    const currentPage = window.location.pathname.split('/').pop() || 'index.html';
    document.querySelectorAll('.navbar .nav-link').forEach(link => {
      const href = link.getAttribute('href');
      if (href === currentPage) {
        link.classList.add('active');
      }
    });
  })();

  // ─── Card Reveal Animation on Scroll ─────────────────
  (function () {
    const reveals = document.querySelectorAll('.reveal');
    if (!reveals.length) return;

    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('revealed');
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.15 });

    reveals.forEach(el => observer.observe(el));
  })();

  // ─── Search / Filter Events ──────────────────────────
  (function () {
    const searchInput = document.getElementById('eventSearch');
    if (!searchInput) return;

    searchInput.addEventListener('input', function () {
      const query = this.value.toLowerCase();
      document.querySelectorAll('.event-card-col').forEach(col => {
        const card = col.querySelector('.event-card');
        const text = card ? card.textContent.toLowerCase() : '';
        col.style.display = text.includes(query) ? '' : 'none';
      });
    });
  })();

  // ─── Countdown Timers ────────────────────────────────
  (function () {
    const timers = document.querySelectorAll('[data-countdown]');
    if (!timers.length) return;

    function updateTimers() {
      const now = Date.now();
      timers.forEach(el => {
        const target = new Date(el.dataset.countdown).getTime();
        const diff = target - now;

        if (diff <= 0) {
          el.innerHTML = '<span class="text-danger fw-bold">Event Started!</span>';
          return;
        }

        const d = Math.floor(diff / 86400000);
        const h = Math.floor((diff % 86400000) / 3600000);
        const m = Math.floor((diff % 3600000) / 60000);
        const s = Math.floor((diff % 60000) / 1000);

        el.innerHTML =
          '<div class="countdown">' +
            '<div class="countdown-unit"><span class="count-value">' + d + '</span><span class="count-label">Days</span></div>' +
            '<div class="countdown-unit"><span class="count-value">' + h + '</span><span class="count-label">Hours</span></div>' +
            '<div class="countdown-unit"><span class="count-value">' + m + '</span><span class="count-label">Mins</span></div>' +
            '<div class="countdown-unit"><span class="count-value">' + s + '</span><span class="count-label">Secs</span></div>' +
          '</div>';
      });
    }

    updateTimers();
    setInterval(updateTimers, 1000);
  })();

  // ─── Star Rating Selector ────────────────────────────
  (function () {
    document.querySelectorAll('.star-rating input').forEach(input => {
      input.addEventListener('change', function () {
        const val = this.value;
        const display = document.getElementById('ratingValue');
        if (display) display.textContent = val + ' / 5';
      });
    });
  })();

  // ─── Ticket Quantity +/- Buttons ─────────────────────
  (function () {
    const qtyDisplay = document.getElementById('ticketQty');
    const btnPlus = document.getElementById('qtyPlus');
    const btnMinus = document.getElementById('qtyMinus');
    if (!qtyDisplay || !btnPlus || !btnMinus) return;

    const pricePerTicket = parseFloat(document.getElementById('pricePerTicket')?.dataset.price || '0');
    const totalDisplay = document.getElementById('totalPrice');

    function updateTotal() {
      const qty = parseInt(qtyDisplay.value) || 0;
      if (totalDisplay) {
        totalDisplay.textContent = '₹' + (qty * pricePerTicket).toLocaleString('en-IN');
      }
    }

    btnPlus.addEventListener('click', function () {
      let v = parseInt(qtyDisplay.value) || 0;
      if (v < 10) { qtyDisplay.value = v + 1; updateTotal(); }
    });

    btnMinus.addEventListener('click', function () {
      let v = parseInt(qtyDisplay.value) || 0;
      if (v > 1) { qtyDisplay.value = v - 1; updateTotal(); }
    });

    updateTotal();
  })();

  // ─── Confirm Cancel / Delete Dialogs ─────────────────
  (function () {
    document.querySelectorAll('[data-confirm]').forEach(btn => {
      btn.addEventListener('click', function (e) {
        const message = this.dataset.confirm || 'Are you sure?';
        if (!confirm(message)) {
          e.preventDefault();
        }
      });
    });
  })();

  // ─── Auto-dismiss Alerts ─────────────────────────────
  (function () {
    document.querySelectorAll('.alert-auto-dismiss').forEach(alert => {
      setTimeout(() => {
        const bsAlert = bootstrap.Alert.getOrCreateInstance(alert);
        bsAlert.close();
      }, 4000);
    });
  })();

  // ─── Form Validation ─────────────────────────────────
  (function () {
    document.querySelectorAll('.needs-validation').forEach(form => {
      form.addEventListener('submit', function (e) {
        if (!form.checkValidity()) {
          e.preventDefault();
          e.stopPropagation();
        }
        form.classList.add('was-validated');
      });
    });
  })();

  // ─── Grid / List View Toggle ─────────────────────────
  (function () {
    const btnGrid = document.getElementById('viewGrid');
    const btnList = document.getElementById('viewList');
    const container = document.getElementById('eventsContainer');
    if (!btnGrid || !btnList || !container) return;

    btnGrid.addEventListener('click', function () {
      container.classList.remove('list-view');
      btnGrid.classList.add('active');
      btnList.classList.remove('active');
      container.querySelectorAll('.event-card-col').forEach(col => {
        col.className = col.className.replace(/col-\S+/g, '');
        col.classList.add('col-md-6', 'col-lg-3', 'event-card-col', 'mb-4');
      });
    });

    btnList.addEventListener('click', function () {
      container.classList.add('list-view');
      btnList.classList.add('active');
      btnGrid.classList.remove('active');
      container.querySelectorAll('.event-card-col').forEach(col => {
        col.className = col.className.replace(/col-\S+/g, '');
        col.classList.add('col-12', 'event-card-col', 'mb-4');
      });
    });
  })();

  // ─── Image Preview on File Input ─────────────────────
  (function () {
    const fileInput = document.getElementById('bannerImage');
    const preview = document.getElementById('imagePreview');
    if (!fileInput || !preview) return;

    fileInput.addEventListener('change', function () {
      const file = this.files[0];
      if (file) {
        const reader = new FileReader();
        reader.onload = (e) => {
          preview.innerHTML = '<img src="' + e.target.result + '" alt="Preview">';
        };
        reader.readAsDataURL(file);
      } else {
        preview.innerHTML = '<span>Banner image preview will appear here</span>';
      }
    });
  })();

  // ─── Payment Option Selection Highlight ──────────────
  (function () {
    document.querySelectorAll('.payment-option input[type="radio"]').forEach(radio => {
      radio.addEventListener('change', function () {
        document.querySelectorAll('.payment-option').forEach(opt => opt.classList.remove('selected'));
        this.closest('.payment-option').classList.add('selected');
      });
    });
  })();

});
