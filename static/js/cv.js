/* RungseangCV — พฤติกรรมของหน้า (vanilla JS ไม่ต้องใช้ library) */
(function () {
  'use strict';

  var root = document.documentElement;
  root.classList.add('js');

  /* ---------- ตัวช่วย ---------- */
  function $(sel, ctx) { return (ctx || document).querySelector(sel); }
  function $all(sel, ctx) { return Array.prototype.slice.call((ctx || document).querySelectorAll(sel)); }

  var toastEl = $('#toast');
  var toastTimer = null;
  function toast(msg) {
    if (!toastEl) return;
    toastEl.textContent = msg;
    toastEl.classList.add('is-show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(function () { toastEl.classList.remove('is-show'); }, 2200);
  }

  /* ---------- โหมดมืด/สว่าง ---------- */
  var themeBtn = $('#themeToggle');
  if (themeBtn) {
    themeBtn.addEventListener('click', function () {
      var next = root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
      root.setAttribute('data-theme', next);
      try { localStorage.setItem('cv-theme', next); } catch (e) { /* ใช้ต่อได้แม้เก็บค่าไม่ได้ */ }
    });
  }

  /* ---------- พิมพ์ / บันทึกเป็น PDF ---------- */
  ['#printBtn', '#printBtn2'].forEach(function (id) {
    var b = $(id);
    if (b) b.addEventListener('click', function () { window.print(); });
  });

  /* ---------- คัดลอกอีเมล ---------- */
  var copyBtn = $('#copyEmail');
  if (copyBtn) {
    copyBtn.addEventListener('click', function () {
      var email = copyBtn.getAttribute('data-email');
      function fallback() {
        var ta = document.createElement('textarea');
        ta.value = email;
        ta.style.position = 'fixed';
        ta.style.opacity = '0';
        document.body.appendChild(ta);
        ta.select();
        var ok = false;
        try { ok = document.execCommand('copy'); } catch (e) {}
        document.body.removeChild(ta);
        toast(ok ? 'คัดลอกอีเมลแล้ว' : 'คัดลอกไม่สำเร็จ: ' + email);
      }
      if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(email).then(
          function () { toast('คัดลอกอีเมลแล้ว'); },
          fallback
        );
      } else {
        fallback();
      }
    });
  }

  /* ---------- ข้อมูล: ดูเพิ่มเติม / ย่อ ---------- */
  var about = $('#aboutText');
  var aboutBtn = $('#aboutToggle');
  if (about && aboutBtn) {
    about.classList.add('is-clamped');
    if (about.scrollHeight > about.clientHeight + 2) {
      aboutBtn.hidden = false;
      aboutBtn.addEventListener('click', function () {
        var open = about.classList.toggle('is-clamped') === false;
        aboutBtn.textContent = open ? 'ย่อ' : '…ดูเพิ่มเติม';
        aboutBtn.setAttribute('aria-expanded', String(open));
      });
    } else {
      about.classList.remove('is-clamped');
    }
  }

  /* ---------- ทักษะ: กรองตามหมวด ---------- */
  var chips = $all('.chip');
  var skills = $all('.skill');
  chips.forEach(function (chip) {
    chip.addEventListener('click', function () {
      var f = chip.getAttribute('data-filter');
      chips.forEach(function (c) {
        var on = c === chip;
        c.classList.toggle('is-active', on);
        c.setAttribute('aria-selected', String(on));
      });
      skills.forEach(function (s) {
        s.hidden = !(f === 'all' || s.getAttribute('data-group') === f);
      });
    });
  });

  /* ---------- แอนิเมชันตอนเลื่อน + เมนูไฮไลต์ตามส่วนที่กำลังดู ---------- */
  var reveals = $all('.reveal');
  if ('IntersectionObserver' in window) {
    var revealIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); revealIO.unobserve(e.target); }
      });
    }, { threshold: 0.08 });
    reveals.forEach(function (el) { revealIO.observe(el); });

    var links = $all('.topnav a[href^="#"]');
    var map = {};
    links.forEach(function (a) { map[a.getAttribute('href').slice(1)] = a; });
    var spyIO = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting && map[e.target.id]) {
          links.forEach(function (l) { l.classList.remove('is-active'); });
          map[e.target.id].classList.add('is-active');
        }
      });
    }, { rootMargin: '-30% 0px -60% 0px' });
    Object.keys(map).forEach(function (id) {
      var sec = document.getElementById(id);
      if (sec) spyIO.observe(sec);
    });
  } else {
    reveals.forEach(function (el) { el.classList.add('in'); });
  }
})();
