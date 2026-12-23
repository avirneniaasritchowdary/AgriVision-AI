// Small progressive enhancement: preview selected plant image filename.
document.addEventListener("change", (event) => {
  if (event.target.matches('input[type="file"]') && event.target.files.length) {
    const note = event.target.closest("form")?.querySelector(".muted");
    if (note) note.textContent = `Selected: ${event.target.files[0].name}`;
  }
});