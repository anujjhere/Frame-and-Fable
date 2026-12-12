// 1. Grab the parts of the page we want to control
const form = document.querySelector(".search");
const hero = document.querySelector(".hero");
const stage = document.querySelector(".stage");
const carousel = document.getElementById("carousel");

// Make text safe to put inside HTML (titles can contain quotes or < >)
function escapeHtml(text) {
  return String(text)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

// Draw a poster ourselves: coloured gradient + the movie title (no internet needed)
function makePoster(title) {
  let hue = 0;
  for (const ch of title) hue = (hue * 31 + ch.charCodeAt(0)) % 360;

  const lines = [];                       // split the title into short lines
  let line = "";
  for (const word of title.split(" ")) {
    const next = line ? line + " " + word : word;
    if (next.length > 12 && line) { lines.push(line); line = word; }
    else line = next;
  }
  lines.push(line);

  const text = lines.slice(0, 4).map((l, i) =>
    `<text x="120" y="${150 + i * 30}" text-anchor="middle" font-size="24"
      font-family="sans-serif" font-weight="bold" fill="white">${escapeHtml(l)}</text>`
  ).join("");

  const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="240" height="340">
    <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="hsl(${hue},60%,35%)"/>
      <stop offset="1" stop-color="hsl(${(hue + 60) % 360},60%,15%)"/>
    </linearGradient></defs>
    <rect width="240" height="340" fill="url(#g)"/>${text}</svg>`;
  return "data:image/svg+xml;charset=utf-8," + encodeURIComponent(svg);
}

// 2. Turn a list of movies into circles + cards
function showMovies(list) {
  carousel.innerHTML = "";
  list.forEach((movie, index) => {
    const title = escapeHtml(movie.title);
    const poster = movie.poster || makePoster(movie.title);   // real poster if we have one
    carousel.innerHTML += `
      <article class="movie">
        <img class="dot" src="${poster}" alt="${title}">
        <div class="card">
          <img src="${poster}" alt="${title} poster">
          <h3>#${index + 1} ${title}</h3>
          <span class="rating">IMDb ${movie.rating}</span>
          <p>${escapeHtml(movie.about)}</p>
        </div>
      </article>`;
  });
  carousel.scrollLeft = 0;
  startSliding();
}

// 3. Show a message instead of circles (errors, nothing found)
function showMessage(text) {
  hero.style.display = "";
  hero.querySelector("p").textContent = text;
  carousel.innerHTML = "";
  stopSliding();
}

// 4. When the form is submitted, ask our Flask server
form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const query = form.querySelector("input").value.trim();
  if (!query) return;

  try {
    const response = await fetch("/api/search?q=" + encodeURIComponent(query));
    const data = await response.json();
    if (!response.ok) return showMessage(data.error);
    if (data.movies.length === 0) return showMessage("No movies found. Try another mood!");

    hero.style.display = "none";
    showMovies(data.movies);
  } catch {
    showMessage("Something went wrong. Is the server running?");
  }
});

// ---------- Sliding ----------
let slider = null;

// Slide right once. It stops by itself at the end of the list.
function startSliding() {
  stopSliding();
  slider = setInterval(() => {
    const max = carousel.scrollWidth - carousel.clientWidth;
    carousel.scrollLeft += 2;                                // 2px every 20ms
    if (carousel.scrollLeft >= max - 2) stopSliding();       // reached the end: stop
  }, 20);
}
function stopSliding() { clearInterval(slider); }

// The moment the user takes control, stop for good (until the next search)
stage.addEventListener("mouseenter", stopSliding);
stage.addEventListener("touchstart", stopSliding, { passive: true });

// arrow buttons
document.getElementById("prev").onclick = () =>
  carousel.scrollBy({ left: -300, behavior: "smooth" });
document.getElementById("next").onclick = () =>
  carousel.scrollBy({ left: 300, behavior: "smooth" });

// mouse wheel scrolls sideways
carousel.addEventListener("wheel", (e) => {
  e.preventDefault();
  stopSliding();
  carousel.scrollLeft += e.deltaY + e.deltaX;
}, { passive: false });