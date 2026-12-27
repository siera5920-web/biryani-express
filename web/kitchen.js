// The kitchen board: three columns, refreshed every two seconds.
const kinds = [["new", "Waiting for a ticket", ""], ["cooking", "Cooking", "cooking"], ["on the way", "On the way", "way"]];
const minutes = t => Math.floor((Date.now() - new Date(t)) / 60000);
async function refresh() {
  document.getElementById("clock").textContent = new Date().toLocaleTimeString("en-US", { hour: "numeric", minute: "2-digit" });
  try {
    const orders = await (await fetch("/api/orders")).json();
    document.getElementById("state").textContent = orders.length + (orders.length === 1 ? " open order" : " open orders");
    document.getElementById("columns").innerHTML = kinds.map(([status, title, css]) => {
      const mine = orders.filter(o => o.status === status);
      return `<section class="column"><h2>${title} <span>${mine.length}</span></h2>${mine.slice(0, 4).map(o => `<article class="slip ${css} ${minutes(o.created_at) >= 30 ? "late" : ""}">
        <div class="head"><span>${o.id}</span><small>${o.area} · ${minutes(o.created_at)} min</small></div><ul>${o.items.map(i => `<li>${i.qty} × ${i.name}</li>`).join("")}</ul>
        <button data-id="${o.id}">Next step</button></article>`).join("")}</section>`;
    }).join("");
  } catch { document.getElementById("state").textContent = "No connection to the API"; }
}
document.addEventListener("click", async e => { if (e.target.dataset.id) { await fetch(`/api/orders/${e.target.dataset.id}/next`, { method: "POST" }); refresh(); } });
refresh(); setInterval(refresh, 2000);
