document.addEventListener("DOMContentLoaded", () => {
    const themeToggleBtn = document.getElementById("theme-toggle");
    const body = document.body;

    // Applica subito il tema salvato tra le sessioni
    if (localStorage.getItem("waven-theme") === "dark") {
        body.classList.add("dark-mode");
    }

    if (themeToggleBtn) {
        themeToggleBtn.addEventListener("click", () => {
            body.classList.toggle("dark-mode");
            const isDark = body.classList.contains("dark-mode");
            localStorage.setItem("waven-theme", isDark ? "dark" : "light");
        });
    }
});

// Popola il form laterale per modificare una canzone esistente
function caricaModifica(canzoneId, titolo, bpm, chiave, genere, stato) {
    document.getElementById("form-title").textContent = "Modifica canzone";
    document.getElementById("submit-btn").textContent = "Aggiorna canzone";

    const cancelBtn = document.getElementById("cancel-edit-btn");
    cancelBtn.classList.remove("is-hidden");
    cancelBtn.style.display = "block";

    const form = document.getElementById("song-form");
    form.action = "/modifica/" + canzoneId;

    document.getElementById("titolo").value = titolo;
    document.getElementById("bpm").value = bpm;
    document.getElementById("chiave").value = chiave;
    document.getElementById("genere").value = genere;

    const radios = document.querySelectorAll('input[name="stato"]');
    radios.forEach((radio) => {
        radio.checked = (radio.value === stato);
    });

    document.getElementById("form-canzone").scrollIntoView({ behavior: "smooth" });
}

// Ripristina il form in modalità aggiunta nuovo brano
function resetForm() {
    document.getElementById("form-title").textContent = "Nuova canzone";
    document.getElementById("submit-btn").textContent = "Salva canzone";

    const cancelBtn = document.getElementById("cancel-edit-btn");
    cancelBtn.classList.add("is-hidden");
    cancelBtn.style.display = "none";

    const form = document.getElementById("song-form");
    form.action = "/aggiungi";
    form.reset();
}