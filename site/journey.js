"use strict";

(() => {
  const stages = [...document.querySelectorAll(".stage")];
  const links = [...document.querySelectorAll(".stage-nav a")];
  const previous = document.getElementById("previous");
  const next = document.getElementById("next");
  const feedback = document.getElementById("feedback");
  let current = 0;

  function showStage(focus) {
    const index = stages.findIndex((stage) => `#${stage.id}` === location.hash);
    current = index < 0 ? 0 : index;
    stages.forEach((stage, i) => {
      stage.hidden = i !== current;
      if (i === current) {
        links[i].setAttribute("aria-current", "step");
      } else {
        links[i].removeAttribute("aria-current");
      }
    });
    document.getElementById("position").textContent = `Exploring stage ${current + 1} of ${stages.length}`;
    document.getElementById("position-bar").style.width = `${((current + 1) / stages.length) * 100}%`;
    previous.disabled = current === 0;
    next.disabled = current === stages.length - 1;
    feedback.textContent = "";
    if (focus) {
      stages[current].querySelector("h3").focus({ preventScroll: true });
      stages[current].scrollIntoView({ block: "start" });
    }
  }

  function moveStage(offset) {
    const target = stages[current + offset];
    if (target) location.hash = target.id;
  }

  previous.addEventListener("click", () => moveStage(-1));
  next.addEventListener("click", () => moveStage(1));
  window.addEventListener("hashchange", () => {
    const isStage = stages.some((stage) => `#${stage.id}` === location.hash);
    if (isStage || !location.hash) showStage(isStage);
  });
  links.forEach((link, index) => {
    link.addEventListener("click", () => {
      if (index === current) stages[current].querySelector("h3").focus({ preventScroll: true });
    });
  });

  document.querySelectorAll("[data-copy]").forEach((button) => {
    button.hidden = false;
    button.addEventListener("click", async () => {
      const prompt = document.getElementById(button.dataset.copy);
      try {
        if (!navigator.clipboard?.writeText) {
          throw new Error("Clipboard API unavailable");
        }
        await navigator.clipboard.writeText(prompt.textContent.trim());
        feedback.textContent = "Prompt copied. Verify its payer, period and supported scope before using it.";
      } catch {
        feedback.textContent = "Could not copy the prompt. Select the prompt text and copy it manually.";
      }
    });
  });

  document.body.classList.add("enhanced");
  document.querySelector(".explorer-status").hidden = false;
  document.querySelector(".stage-controls").hidden = false;
  showStage(false);
})();
