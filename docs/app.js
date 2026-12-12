"use strict";
const repository = "psalovsky/vibe_science";
const base = "https://github.com/" + repository + "/issues/";
const grid = document.getElementById("research-grid");
const search = document.getElementById("search");
const status = document.getElementById("feed-status");
const initial = [...grid.querySelectorAll("[data-search]")];
function filter() {
  const q = search.value.toLowerCase().trim();
  for (const card of grid.querySelectorAll("[data-search]")) {
    card.hidden = !card.dataset.search.toLowerCase().includes(q);
  }
}
search.addEventListener("input", filter);
function excerpt(body) {
  const lines = String(body || "").split(/\r?\n/).map(x => x.trim());
  const first = lines.find(x => x.length > 45 && !/^[#*|>\-]/.test(x)) || "Read the full proposal and join the discussion on GitHub.";
  return first.replace(/\[([^\]]+)\]\([^)]*\)/g, "$1").replace(/[*_`]/g, "").slice(0, 220);
}
function element(tag, className, value) {
  const e = document.createElement(tag); if (className) e.className = className; if (value) e.textContent = value; return e;
}
function makeCard(issue) {
  const card = element("article", "research-card");
  card.dataset.issue = String(issue.number);
  const art = element("div", "art general"); art.setAttribute("aria-hidden", "true");
  art.append(element("span", "art-label", "VS / " + String(issue.number).padStart(2,"0")), element("div","motif"));
  const body = element("div","card-copy");
  const tag = element("p","tag","Community research · #" + issue.number);
  const h = element("h3"); const link = element("a", "", issue.title); link.href = base + issue.number; h.append(link);
  const description = excerpt(issue.body);
  const p = element("p","",description); const bottom = element("div","card-bottom");
  const state = element("span","science-status","Discussion: " + issue.state + " · scientific status not classified");
  const arrow = element("a","arrow","↗"); arrow.href = base + issue.number; arrow.setAttribute("aria-label","Read and discuss " + issue.title);
  bottom.append(state,arrow);body.append(tag,h,p,bottom);card.append(art,body);
  card.dataset.search = issue.title + " " + description;
  return card;
}
async function refresh() {
  try {
    let issues = [];
    let complete = false;
    for (let page = 1; page <= 10; page++) {
      const response = await fetch("https://api.github.com/repos/" + repository + "/issues?state=all&per_page=100&page=" + page, {headers:{"Accept":"application/vnd.github+json"}});
      if (!response.ok) throw new Error("GitHub API unavailable");
      const batch = await response.json(); if (!Array.isArray(batch)) throw new Error("Unexpected response");
      issues.push(...batch.filter(x => !x.pull_request && Number.isSafeInteger(x.number) && typeof x.title === "string"));
      if (batch.length < 100) { complete = true; break; }
    }
    const map = new Map(issues.map(x => [String(x.number),x]));
    const fragment = document.createDocumentFragment();
    for (const card of initial) {
      // Cards without a GitHub issue link to an external journal and always stay.
      if (!card.dataset.issue) { fragment.append(card); continue; }
      const issue = map.get(card.dataset.issue);
      if (!issue && complete) continue;
      if (issue) {
        const label = card.querySelector(".tag");
        label.textContent += " · " + issue.state;
        card.dataset.search += " " + issue.title + " " + issue.state;
        map.delete(card.dataset.issue);
      }
      fragment.append(card);
    }
    [...map.values()].sort((a,b)=>b.number-a.number).forEach(issue=>fragment.append(makeCard(issue)));
    grid.replaceChildren(fragment);
    filter();
    status.textContent = complete ? "Live from public GitHub Issues · " + issues.length + " discussions" : "Latest GitHub discussions · see GitHub for the complete list";
  } catch {
    status.textContent = "Live feed unavailable. Showing the saved research catalog.";
  }
}
refresh();