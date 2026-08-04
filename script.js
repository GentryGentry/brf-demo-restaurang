document.addEventListener('DOMContentLoaded', function () {
  var hamburger = document.querySelector('.hamburger');
  var mobileMenu = document.querySelector('.mobile-menu');
  if (hamburger && mobileMenu) {
    hamburger.addEventListener('click', function () { mobileMenu.classList.toggle('open'); });
  }

  var dateInput = document.getElementById('booking-date');
  if (dateInput) {
    var today = new Date();
    var iso = today.getFullYear() + '-' + String(today.getMonth() + 1).padStart(2, '0') + '-' + String(today.getDate()).padStart(2, '0');
    dateInput.setAttribute('min', iso);
  }

  function validateEmail(v) { return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v || ''); }
  function validatePhone(v) { return /^[0-9+()\s-]{6,20}$/.test(v || ''); }

  function showError(field, msg) {
    var wrapper = field.closest('.field');
    wrapper.classList.add('has-error');
    var err = wrapper.querySelector('.error');
    if (!err) {
      err = document.createElement('p');
      err.className = 'error';
      wrapper.appendChild(err);
    }
    err.textContent = msg;
  }
  function clearError(field) {
    var wrapper = field.closest('.field');
    wrapper.classList.remove('has-error');
    var err = wrapper.querySelector('.error');
    if (err) err.remove();
  }

  var bookingForm = document.getElementById('booking-form');
  if (bookingForm) {
    bookingForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = document.getElementById('booking-name');
      var email = document.getElementById('booking-email');
      var phone = document.getElementById('booking-phone');
      var date = document.getElementById('booking-date');
      var time = document.getElementById('booking-time');
      var guests = document.getElementById('booking-guests');
      var fields = [name, email, phone, date, time, guests];
      fields.forEach(clearError);
      var valid = true;

      if (!name.value.trim() || name.value.trim().length < 2) { showError(name, 'Ange ditt namn.'); valid = false; }
      if (!email.value || !validateEmail(email.value)) { showError(email, 'Ange en giltig e-postadress.'); valid = false; }
      if (!phone.value || !validatePhone(phone.value)) { showError(phone, 'Ange ett giltigt telefonnummer.'); valid = false; }
      if (!date.value) { showError(date, 'Välj ett datum.'); valid = false; }
      if (!time.value) { showError(time, 'Välj en tid.'); valid = false; }
      if (!guests.value) { showError(guests, 'Ange antal gäster.'); valid = false; }

      if (valid) {
        document.getElementById('summary-name').textContent = name.value;
        document.getElementById('summary-guests').textContent = guests.value;
        document.getElementById('summary-date').textContent = date.value;
        document.getElementById('summary-time').textContent = time.value;
        document.getElementById('booking-form-wrapper').classList.add('hidden');
        document.getElementById('booking-success').classList.remove('hidden');
      }
    });
    var resetBtn = document.getElementById('booking-reset');
    if (resetBtn) {
      resetBtn.addEventListener('click', function () {
        bookingForm.reset();
        document.getElementById('booking-success').classList.add('hidden');
        document.getElementById('booking-form-wrapper').classList.remove('hidden');
      });
    }
  }

  var contactForm = document.getElementById('contact-form');
  if (contactForm) {
    contactForm.addEventListener('submit', function (e) {
      e.preventDefault();
      var name = document.getElementById('contact-name');
      var email = document.getElementById('contact-email');
      var message = document.getElementById('contact-message');
      var fields = [name, email, message];
      fields.forEach(clearError);
      var valid = true;

      if (!name.value.trim() || name.value.trim().length < 2) { showError(name, 'Ange ditt namn.'); valid = false; }
      if (!email.value || !validateEmail(email.value)) { showError(email, 'Ange en giltig e-postadress.'); valid = false; }
      if (!message.value.trim() || message.value.trim().length < 5) { showError(message, 'Skriv ett meddelande.'); valid = false; }

      if (valid) {
        document.getElementById('contact-form-wrapper').classList.add('hidden');
        document.getElementById('contact-success').classList.remove('hidden');
      }
    });
    var resetBtn2 = document.getElementById('contact-reset');
    if (resetBtn2) {
      resetBtn2.addEventListener('click', function () {
        contactForm.reset();
        document.getElementById('contact-success').classList.add('hidden');
        document.getElementById('contact-form-wrapper').classList.remove('hidden');
      });
    }
  }
});
