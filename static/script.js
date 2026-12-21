const form = document.getElementById('form');
const done = document.getElementById('done');
const resultEl = document.getElementById('result');
const msgEl = document.getElementById('msg');

form.addEventListener('submit', async e => {
  e.preventDefault();                          // only runs once all "required" questions are answered
  const row = Object.fromEntries(new FormData(form));
  for (const k in row) if (k !== 'sex') row[k] = Number(row[k]);
  console.log('Sending:', row);

  form.style.display = 'none';
  done.style.display = 'block';
  msgEl.textContent = 'Working...';
  resultEl.textContent = '';

  try {
    const r = await fetch('/submit', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify(row)
    });
    if (!r.ok) throw new Error('Server error ' + r.status + ': ' + await r.text());
    const j = await r.json();
    msgEl.textContent = 'Your result:';
    resultEl.textContent = j.result;
  } catch (err) {
    console.error(err);
    msgEl.textContent = 'Something went wrong: ' + err.message;
  }
});