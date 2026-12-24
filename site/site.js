const notes = document.querySelectorAll('.code details')
const openAll = document.getElementById('open-all')
const rulesBox = document.getElementById('rules-box')

const labelOpenAll = () => {
  const allOpen = [...notes].every(note => note.open)
  openAll.textContent = allOpen ? 'Close all' : 'Open all'
  return allOpen
}

openAll.addEventListener('click', () => {
  const open = !labelOpenAll()
  for (const note of notes) note.open = open
  labelOpenAll()
})
for (const note of notes) note.addEventListener('toggle', labelOpenAll)

for (const button of document.querySelectorAll('.copy')) {
  const label = button.textContent
  button.addEventListener('click', async () => {
    const code = document.getElementById(button.dataset.copy)
    try {
      await navigator.clipboard.writeText(code.textContent)
      button.textContent = 'Copied'
    } catch {
      getSelection().selectAllChildren(code)
      button.textContent = 'Selected'
    }
    setTimeout(() => { button.textContent = label }, 2000)
  })
  if (button.dataset.copy !== 'rules') button.hidden = false
}

openAll.hidden = false

const response = await fetch('CLAUDE.md')
if (response.ok) {
  document.getElementById('rules').textContent = await response.text()
  rulesBox.hidden = false
  document.querySelector('[data-copy="rules"]').hidden = false
}
