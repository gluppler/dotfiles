"use strict";

const query = document.querySelector("#query");
const entries = document.querySelector("#entries");
const rows = [...entries.children];
const description = document.querySelector("#description");
const empty = document.querySelector("#empty");

function select(row) {
  entries.querySelector("[data-selected]")?.removeAttribute("data-selected");
  row?.setAttribute("data-selected", "");
  description.textContent = row?.dataset.description ?? "";
  description.hidden = !row;
}

function filter() {
  const terms = query.value.normalize("NFKC").toLocaleLowerCase("ja").trim().split(/\s+/);
  for (const row of rows) {
    const searchable = `${row.textContent} ${row.dataset.keywords} ${row.dataset.description}`
      .normalize("NFKC").toLocaleLowerCase("ja");
    row.hidden = !terms.every((term) => searchable.includes(term));
  }
  const first = rows.find((row) => !row.hidden);
  select(first);
  empty.hidden = Boolean(first);
}

query.addEventListener("input", filter);
query.addEventListener("focus", filter);
document.querySelector(".filter").hidden = false;
document.querySelector(".keys").hidden = false;
filter();
query.focus({ preventScroll: true });

document.addEventListener("keydown", (event) => {
  if (event.key !== "/" || event.defaultPrevented || event.isComposing || event.altKey || event.ctrlKey || event.metaKey) return;
  if (event.target.closest("input, textarea, select, [contenteditable]")) return;
  event.preventDefault();
  query.focus();
});

entries.addEventListener("focusin", (event) => select(event.target.closest("li")));
entries.addEventListener("pointerover", (event) => {
  const row = event.target.closest("li");
  if (row) select(row);
});
entries.addEventListener("pointerleave", () => {
  const focused = document.activeElement.closest("#entries li");
  select(focused ?? rows.find((row) => !row.hidden));
});

entries.closest(".catalogue").addEventListener("keydown", (event) => {
  if (event.isComposing || event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) return;
  const inFilter = event.target === query;
  const current = event.target.closest("#entries li");
  if (!inFilter && !current) return;

  if (event.key === "Escape" && current) {
    event.preventDefault();
    query.focus();
  } else if (event.key === "Enter" && inFilter) {
    event.preventDefault();
    entries.querySelector("[data-selected] a")?.click();
  } else if (event.key === "ArrowDown" || event.key === "ArrowUp") {
    const visible = rows.filter((row) => !row.hidden);
    if (!visible.length) return;
    event.preventDefault();
    const index = visible.indexOf(current);
    const next = event.key === "ArrowDown"
      ? (index + 1) % visible.length
      : (index < 1 ? visible.length - 1 : index - 1);
    visible[next].querySelector("a").focus();
  }
});
