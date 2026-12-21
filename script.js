const ENDPOINT = '/submit';
const form = document.getElementById('form');

form.addEventListener('submit', async e => {
  e.preventDefault();                       // only runs if all "required" fields are filled
  const row = Object.fromEntries(new FormData(form));
  for (const k in row) if (k !== 'sex') row[k] = Number(row[k]);

  const r = await fetch(ENDPOINT, {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify(row)
  });
  const j = await r.json();
  form.style.display = 'none';
  document.getElementById('done').style.display = 'block';
  document.getElementById('result').textContent = j.result || '';
});