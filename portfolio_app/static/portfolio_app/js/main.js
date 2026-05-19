document.addEventListener('DOMContentLoaded', function () {
  const form = document.querySelector('.contact-form');
  const playButtons = document.querySelectorAll('.play-button');

  playButtons.forEach(function (button) {
    button.addEventListener('click', function () {
      button.classList.toggle('is-playing');
    });
  });

  if (form) {
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      const button = form.querySelector('button') || form.querySelector('input[type="submit"]');

      if (!button) {
        form.reset();
        return;
      }

      const isInput = button.tagName.toLowerCase() === 'input';
      const originalText = isInput ? button.value : button.textContent;

      if (isInput) {
        button.value = 'Message Ready';
      } else {
        button.textContent = 'Message Ready';
      }
      button.disabled = true;

      window.setTimeout(function () {
        if (isInput) {
          button.value = originalText;
        } else {
          button.textContent = originalText;
        }
        button.disabled = false;
        form.reset();
      }, 1800);
    });
  }
});
