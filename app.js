const ideaInput = document.getElementById("idea");
const output = document.getElementById("output");

ideaInput.addEventListener("keydown", async (e) => {
  // Submit on Cmd+Enter or Ctrl+Enter
  if (e.key === "Enter" && (e.metaKey || e.ctrlKey)) {
    e.preventDefault();

    const idea = ideaInput.value.trim();
    if (!idea) return;

    output.style.display = "block";
    output.textContent = "PitchSlap is thinking...";

    try {
      const res = await fetch("http://localhost:8000/analyze", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ idea })
      });

      if (!res.ok) {
        throw new Error("Backend error");
      }

      const data = await res.json();
      output.textContent = data.result || "No response returned.";
    } catch (err) {
      output.textContent = "Backend not reachable. Is Flask running?";
    }
  }
});