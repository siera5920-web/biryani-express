// The customer page: show the menu, keep the basket, place the order, follow its status.
const page = document.getElementById("page");
const rupees = n => "Rs " + n.toLocaleString("en-US");
const FREE_FROM = 1500;
let menu = [], offers = [], basket = {}, coupon = "";

const get = path => fetch(path).then(r => r.json());
const post = (path, body) => fetch(path, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
const lines = () => Object.entries(basket).filter(([, qty]) => qty > 0).map(([id, qty]) => ({ id, qty }));

async function showMenu() {
  const bill = lines().length ? await (await post("/api/bill", { lines: lines(), coupon })).json() : null;
  page.innerHTML = offers.map(o => `<section class="offer"><div><b>${o.title}</b><span>${o.text}</span></div><code>${o.code}</code></section>`).join("")
    + menu.map(d => `<article class="dish"><img src="img/${d.img}" alt="${d.name}"><div class="grow"><h2>${d.name}</h2><p>${d.note}</p><span class="price">${rupees(d.price)}</span></div>
        <div class="qty">${basket[d.id] ? `<button data-less="${d.id}" aria-label="One less ${d.name}">−</button><span>${basket[d.id]}</span>` : ""}<button class="add" data-more="${d.id}" aria-label="Add ${d.name}">+</button></div></article>`).join("")
    + (bill ? `<div class="cart"><div class="fee ${bill.delivery ? "" : "free"}"><span>${bill.delivery ? `Add ${rupees(FREE_FROM - bill.food)} more for free delivery` : "Free delivery"}</span><span>${bill.delivery ? "Delivery " + rupees(bill.delivery) : ""}</span></div>
        <button class="go" id="order"><span>Place order</span><span>${rupees(bill.total)}</span></button></div>` : "");
}

async function showOrder(id) {
  const order = await get("/api/orders/" + id);
  const steps = ["new", "cooking", "on the way", "delivered"];
  const words = ["Order confirmed", "Cooking", "On the way", "Delivered"];
  page.innerHTML = `<section class="track"><div class="where">Your order</div><div class="number">${order.id}</div>
    <ol class="steps">${steps.map((s, i) => `<li class="${i <= steps.indexOf(order.status) ? "done" : ""}">${words[i]}</li>`).join("")}</ol>
    <div class="receipt">${order.items.map(i => `<div><span>${i.qty} × ${i.name}</span></div>`).join("")}
      <div><span>Food</span><span>${rupees(order.food)}</span></div>${order.discount ? `<div><span>Coupon</span><span>−${rupees(order.discount)}</span></div>` : ""}
      <div><span>Delivery</span><span>${order.delivery ? rupees(order.delivery) : "Free"}</span></div>
      <div class="total"><span>Total</span><span>${rupees(order.total)}</span></div></div></section>`;
  if (order.status !== "delivered") setTimeout(() => location.hash.slice(1) === id && showOrder(id), 3000);
}

page.addEventListener("click", async event => {
  const button = event.target.closest("button");
  if (!button) return;
  if (button.dataset.more) { basket[button.dataset.more] = (basket[button.dataset.more] || 0) + 1; showMenu(); }
  if (button.dataset.less) { basket[button.dataset.less] -= 1; showMenu(); }
  if (button.id === "order") {
    const answer = await post("/api/orders", { lines: lines(), coupon });
    if (!answer.ok) return alert("Sorry, the order did not go through. Please try again.");
    basket = {};
    location.hash = (await answer.json()).id;
  }
});

async function start() {
  const id = location.hash.slice(1);
  if (id) return showOrder(id);
  [menu, offers] = await Promise.all([get("/api/menu"), get("/api/offers")]);
  if (offers.some(o => o.code === "RESULT20")) coupon = "RESULT20";
  showMenu();
}
addEventListener("hashchange", start);
start();
