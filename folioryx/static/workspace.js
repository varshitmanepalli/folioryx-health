const documentInput = document.getElementById("document");
const pickerLabel = document.getElementById("picker-label");

documentInput.addEventListener("change", () => {
  pickerLabel.textContent = documentInput.files[0]?.name ?? "Choose a file";
});
