document.addEventListener('DOMContentLoaded', function () {
  const form = document.querySelector('.contact-form');

  if (!form) {
    return;
  }

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    const button = form.querySelector('button');
    const originalText = button.textContent;

    button.textContent = 'Message Ready';
    button.disabled = true;

    window.setTimeout(function () {
      button.textContent = originalText;
      button.disabled = false;
      form.reset();
    }, 1800);
  });
});
