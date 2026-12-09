const form = document.querySelector('form');
const email = document.querySelector('#email');
const contact = document.querySelector('#contato');
const registration = document.querySelector('#inscricao');
const confirmation = document.querySelector('#confirmacao');
const submit = form.querySelector('button[type=submit]');

function validate(field) {
  const error = document.querySelector(`#${field.id}-erro`);
  let message = '';
  if (field.validity.valueMissing) {
    message = field === email ? 'Informe seu e-mail.' : 'Confirme que deseja receber as novidades.';
  } else if (field.validity.typeMismatch || (field === email && !email.value.split('@').at(-1).includes('.'))) {
    message = 'Digite um e-mail válido, como voce@example.com.';
  }
  error.textContent = message;
  error.hidden = !message;
  if (message) field.setAttribute('aria-invalid', 'true');
  else field.removeAttribute('aria-invalid');
  return !message;
}

for (const field of [email, contact]) {
  field.addEventListener('input', () => {
    if (field.hasAttribute('aria-invalid')) validate(field);
  });
}
form.addEventListener('submit', (event) => {
  event.preventDefault();
  const invalidFields = [email, contact].filter(field => !validate(field));
  if (invalidFields.length) {
    invalidFields[0].focus();
    return;
  }
  form.reset();
  registration.hidden = true;
  confirmation.hidden = false;
  confirmation.focus();
});
document.querySelector('#reiniciar').addEventListener('click', () => {
  confirmation.hidden = true;
  registration.hidden = false;
  email.focus();
});
submit.disabled = false;
