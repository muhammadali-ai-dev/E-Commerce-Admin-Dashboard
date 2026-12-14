import streamlit as st
from html import escape as esc
from product_management import Store

st.set_page_config(page_title="NEXA Admin", page_icon="🔷", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');
:root { --navy:#0B1426; --card:#1E2530; --teal:#14B8A6; --text:#E6EDF3; --muted:#8B98A9; --line:#2A3342; }
html, body, [class*="css"], .stApp { font-family:'Inter',sans-serif; color:var(--text); }
.stApp { background: radial-gradient(900px 500px at 8% -8%, #14336B 0%, transparent 60%),
                     radial-gradient(800px 450px at 100% 0%, #0D4452 0%, transparent 55%), var(--navy); }
header[data-testid="stHeader"] { background:transparent; }
h1 { font-weight:700; letter-spacing:-0.5px; }
h1::after { content:""; display:block; width:56px; height:4px; margin-top:8px; background:var(--teal); border-radius:2px; }
h2, h3 { font-weight:600; }
section[data-testid="stSidebar"] { background:rgba(11,20,38,.92); border-right:1px solid var(--line); }
section[data-testid="stSidebar"] label p { color:var(--text) !important; }

.stTextInput input, .stNumberInput input, div[data-baseweb="select"] > div {
    background:var(--card) !important; color:var(--text) !important; border:1px solid var(--line) !important;
    border-radius:10px !important; box-shadow:0 2px 6px rgba(0,0,0,.25); }
.stTextInput input:focus, .stNumberInput input:focus { border-color:var(--teal) !important; }
label p { color:var(--muted) !important; font-weight:500; }
.stButton > button { background:var(--teal); color:#06201D; font-weight:600; border:none; border-radius:10px;
    padding:.55rem 1.4rem; box-shadow:0 4px 14px rgba(20,184,166,.25); transition:all .2s; }
.stButton > button:hover { background:#2DD4BF; color:#06201D; transform:translateY(-1px); }
[data-testid="stTable"] { background:rgba(30,37,48,.7); border-radius:14px; padding:8px; box-shadow:0 8px 24px rgba(0,0,0,.35); margin:12px 0; }
[data-testid="stTable"] table { border-collapse:collapse; width:100%; }
[data-testid="stTable"] th { color:var(--teal) !important; background:transparent !important; text-transform:uppercase;
    font-size:.75rem; letter-spacing:.08em; border-bottom:1px solid var(--line) !important; }
[data-testid="stTable"] td { color:var(--text) !important; border-bottom:1px solid #262E3B !important; }

.logo { display:flex; align-items:center; gap:10px; margin-bottom:14px; }
.logo span { font-size:1.45rem; font-weight:700; letter-spacing:.14em; }
.stat, .panel { background:rgba(30,37,48,.62); border:1px solid rgba(255,255,255,.07); border-radius:16px;
    padding:20px; box-shadow:0 10px 30px rgba(0,0,0,.35); backdrop-filter:blur(8px); }
.stat { position:relative; min-height:130px; }
.panel { min-height:290px; margin-bottom:6px; }
.lbl { color:var(--muted); font-size:.78rem; text-transform:uppercase; letter-spacing:.08em; }
.val { font-size:1.9rem; font-weight:700; margin-top:4px; }
.badge { position:absolute; top:16px; right:16px; font-size:.68rem; padding:2px 10px; border-radius:20px;
    background:rgba(20,184,166,.15); color:var(--teal); }
.spark { width:100%; height:40px; margin-top:6px; }
.ptitle { font-weight:600; margin-bottom:14px; }
.empty { color:var(--muted); padding:30px 0; text-align:center; }
.donutwrap { display:flex; align-items:center; gap:22px; }
.donut { width:180px; height:180px; flex-shrink:0; }
.donut .dtot { fill:#E6EDF3; font-size:11px; font-weight:700; }
.donut .dsub { fill:#8B98A9; font-size:5px; }
.donutwrap > div { flex:1; }
.leg { display:flex; align-items:center; gap:8px; font-size:.85rem; margin:7px 0; }
.leg b { margin-left:auto; font-weight:600; }
.leg i { color:var(--muted); font-style:normal; width:50px; text-align:right; }
.dot { width:10px; height:10px; border-radius:50%; display:inline-block; }
.brow { display:grid; grid-template-columns:120px 1fr 50px; align-items:center; gap:10px; margin:14px 0; font-size:.85rem; }
.brow span { overflow:hidden; text-overflow:ellipsis; white-space:nowrap; }
.brow em { font-style:normal; text-align:right; color:var(--muted); }
.bar { height:8px; background:rgba(255,255,255,.07); border-radius:4px; }
.bar div { height:100%; border-radius:4px; background:linear-gradient(90deg,#6366F1,#14B8A6); }
.bubs { display:flex; flex-wrap:wrap; gap:10px; align-items:center; justify-content:center; padding-top:6px; }
.bub { border-radius:50%; display:flex; flex-direction:column; align-items:center; justify-content:center;
    color:#fff; box-shadow:0 6px 18px rgba(0,0,0,.4); }
.bub b { font-size:1.05rem; } .bub small { font-size:.62rem; opacity:.9; }
.act { display:flex; justify-content:space-between; gap:10px; padding:11px 0; border-bottom:1px solid rgba(255,255,255,.06); font-size:.85rem; }
.act span { color:var(--muted); white-space:nowrap; }
.lt { width:100%; border-collapse:collapse; font-size:.88rem; }
.lt th { color:var(--teal); text-transform:uppercase; font-size:.72rem; letter-spacing:.08em; text-align:left; padding:8px; border-bottom:1px solid var(--line); }
.lt td { padding:10px 8px; border-bottom:1px solid rgba(255,255,255,.05); }
.lt .bar { width:140px; }
.tag { padding:2px 10px; border-radius:20px; font-size:.72rem; background:rgba(245,158,11,.15); color:#F59E0B; }
.tag.out { background:rgba(248,113,113,.15); color:#F87171; }
</style>
""", unsafe_allow_html=True)

s = Store()
COLORS = ["#14B8A6", "#6366F1", "#38BDF8", "#A78BFA", "#F59E0B", "#F472B6"]
LOGO = ('<div class="logo"><svg viewBox="0 0 40 40" width="34" height="34"><defs>'
        '<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2DD4BF"/>'
        '<stop offset="1" stop-color="#3B82F6"/></linearGradient></defs>'
        '<path d="M20 2 L36 11 V29 L20 38 L4 29 V11 Z" fill="url(#g)"/>'
        '<path d="M13 27 V13 L27 27 V13" fill="none" stroke="#0B1426" stroke-width="3.2" '
        'stroke-linecap="round" stroke-linejoin="round"/></svg><span>NEXA</span></div>')


# ---------------- small HTML helpers ----------------
def html(x):
    st.markdown(x, unsafe_allow_html=True)


def panel(title, body):
    return f'<div class="panel"><div class="ptitle">{title}</div>{body}</div>'


def stat(label, value, extra="", live=False):
    badge = '<div class="badge">● Live</div>' if live else ""
    return f'<div class="stat">{badge}<div class="lbl">{label}</div><div class="val">{value}</div>{extra}</div>'


def spark(vals):
    if len(vals) < 2:
        return ""
    lo, rng = min(vals), (max(vals) - min(vals)) or 1
    pts = " ".join(f"{i * 120 / (len(vals) - 1):.1f},{36 - (v - lo) / rng * 32:.1f}" for i, v in enumerate(vals))
    return f'<svg viewBox="0 0 120 40" class="spark" preserveAspectRatio="none"><polyline points="{pts}" fill="none" stroke="#14B8A6" stroke-width="2"/></svg>'


def donut(data):
    total = sum(data.values())
    if not total:
        return '<div class="empty">No sales yet</div>'
    C, off, arcs, legend = 251.33, 0, "", ""
    for k, (name, v) in enumerate(data.items()):
        c, L = COLORS[k % len(COLORS)], v / total * 251.33
        arcs += (f'<circle cx="50" cy="50" r="40" fill="none" stroke="{c}" stroke-width="12" '
                 f'stroke-dasharray="{L:.2f} {C - L:.2f}" stroke-dashoffset="{-off:.2f}"/>')
        off += L
        legend += f'<div class="leg"><span class="dot" style="background:{c}"></span>{esc(name)}<b>{v:,.0f}</b><i>{v / total:.1%}</i></div>'
    return (f'<div class="donutwrap"><svg viewBox="0 0 100 100" class="donut"><g transform="rotate(-90 50 50)">{arcs}</g>'
            f'<text x="50" y="49" text-anchor="middle" class="dtot">{total:,.0f}</text>'
            f'<text x="50" y="59" text-anchor="middle" class="dsub">Total Revenue</text></svg><div>{legend}</div></div>')


def bars(items):
    top = max([v for _, v in items] + [1])
    rows = "".join(f'<div class="brow"><span>{esc(str(n))}</span><div class="bar"><div style="width:{v / top * 100:.0f}%"></div></div><em>{v}</em></div>'
                   for n, v in items)
    return rows or '<div class="empty">No data yet</div>'


def bubbles(counts):
    total, top = sum(counts.values()), max(list(counts.values()) + [1])
    out = "".join(f'<div class="bub" style="width:{70 + 80 * v / top:.0f}px;height:{70 + 80 * v / top:.0f}px;background:{COLORS[k % len(COLORS)]}">'
                  f'<b>{v / total:.0%}</b><small>{esc(n)}</small></div>' for k, (n, v) in enumerate(counts.items()))
    return f'<div class="bubs">{out}</div>' if out else '<div class="empty">No orders yet</div>'


def activity(rows):
    out = "".join(f'<div class="act">{esc(t)}<span>{a}</span></div>' for t, a in rows)
    return out or '<div class="empty">No activity yet</div>'


def low_table(items):
    if not items:
        return '<div class="empty">All products are well stocked.</div>'
    rows = "".join(f'<tr><td>{esc(p["name"])}</td><td>{p["stock"]}</td>'
                   f'<td><div class="bar"><div style="width:{min(p["stock"] / (s.LOW_STOCK * 2), 1) * 100:.0f}%"></div></div></td>'
                   f'<td><span class="tag {"out" if p["stock"] == 0 else ""}">{"Out of stock" if p["stock"] == 0 else "Low"}</span></td></tr>'
                   for p in items)
    return f'<table class="lt"><tr><th>Product</th><th>Stock</th><th>Level</th><th>Status</th></tr>{rows}</table>'


def show(data):
    if data:
        st.table(data)
    else:
        st.info("No data yet.")


def done(msg):
    st.session_state.msg = msg
    st.rerun()


# ---------------- Admin Login ----------------
if "auth" not in st.session_state:
    st.session_state.auth = False

if not st.session_state.auth:
    _, mid, _ = st.columns([1, 1.2, 1])
    with mid:
        html(LOGO)
        st.title("Admin Login")
        user = st.text_input("Username")
        pwd = st.text_input("Password", type="password")
        if st.button("Login"):
            if s.login(user, pwd):
                st.session_state.auth = True
                st.rerun()
            else:
                st.error("Invalid username or password")
    st.stop()

products = s.load("products.json")
orders = s.load("orders.json")
pname = lambda x: products[x]["name"]
oname = lambda x: f"#{orders[x].get('id', x + 1)}  {orders[x]['customer']} - {orders[x]['product']} ({orders[x].get('status', 'Pending')})"

with st.sidebar:
    html(LOGO)
    page = st.radio("Menu", ["Dashboard", "Product Management", "Order Management", "Inventory Management"],
                    label_visibility="collapsed")
    if st.button("Logout"):
        st.session_state.auth = False
        st.rerun()

if "msg" in st.session_state:
    st.success(st.session_state.pop("msg"))

# ---------------- Dashboard ----------------
if page == "Dashboard":
    st.title("Dashboard")
    d = s.stats()
    cards = [stat("Total Revenue", f"{d['revenue']:,}", spark(s.daily_revenue()), live=True),
             stat("Total Orders", d["orders"]), stat("Products", d["products"]), stat("Low Stock", d["low_stock"])]
    for col, c in zip(st.columns(4), cards):
        col.markdown(c, unsafe_allow_html=True)
    st.write("")

    a, b = st.columns(2)
    a.markdown(panel("Revenue by Product", donut(s.sales_by_product())), unsafe_allow_html=True)
    f = s.funnel()
    b.markdown(panel("Order Funnel", bars([(f"{n} · {v / (f[0][1] or 1):.0%}", v) for n, v in f])), unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.markdown(panel("Top Products", bars(s.top_products())), unsafe_allow_html=True)
    c2.markdown(panel("Order Status", bubbles(s.status_counts())), unsafe_allow_html=True)
    c3.markdown(panel("Recent Activity", activity(s.recent_activity())), unsafe_allow_html=True)

    html(panel("Low Stock Alerts", low_table(s.low_stock())))

# ---------------- Product Management ----------------
elif page == "Product Management":
    st.title("Product Management")
    st.subheader("Add Product")
    c1, c2, c3 = st.columns(3)
    name = c1.text_input("Name")
    price = c2.number_input("Price", 0)
    stock = c3.number_input("Stock", 0)
    if st.button("Add Product"):
        s.add_product(name, price, stock)
        done("Product added.")

    st.subheader("All Products")
    show(products)

    st.subheader("Update / Delete Product")
    if products:
        j = st.selectbox("Select product", range(len(products)), format_func=pname)
        p = products[j]
        c1, c2, c3 = st.columns(3)
        n = c1.text_input("New name", p["name"], key=f"un{j}")
        pr = c2.number_input("New price", 0.0, value=float(p["price"]), key=f"up{j}")
        sk = c3.number_input("New stock", 0, value=int(p["stock"]), key=f"us{j}")
        b1, b2, _ = st.columns([1, 1, 4])
        if b1.button("Update Product"):
            s.update_product(j, n, pr, sk)
            done("Product updated.")
        if b2.button("Delete Product"):
            s.delete_product(j)
            done("Product deleted.")
    else:
        st.info("Add a product first.")

# ---------------- Order Management ----------------
elif page == "Order Management":
    st.title("Order Management")
    st.subheader("Place Order")
    c1, c2, c3 = st.columns(3)
    i = c1.selectbox("Product", range(len(products)), format_func=pname)
    customer = c2.text_input("Customer")
    quantity = c3.number_input("Quantity", 1)
    if products and st.button("Place Order"):
        if s.place_order(i, customer, quantity):
            done("Order placed. Stock updated.")
        else:
            st.error("Not enough stock!")

    st.subheader("All Orders")
    show(orders)

    st.subheader("Update Status / Cancel")
    if orders:
        k = st.selectbox("Select order", range(len(orders)), format_func=oname)
        status = st.selectbox("New status", ["Pending", "Shipped", "Delivered"])
        b1, b2, _ = st.columns([1, 1, 4])
        if b1.button("Update Status"):
            if s.update_status(k, status):
                done("Status updated.")
            st.error("Cancelled orders can't be changed.")
        if b2.button("Cancel Order"):
            if s.cancel_order(k):
                done("Order cancelled. Stock returned.")
            st.error("This order can't be cancelled.")
    else:
        st.info("No orders yet.")

# ---------------- Inventory Management ----------------
else:
    st.title("Inventory Management")
    show(s.inventory())
    for p in s.low_stock():
        st.warning(f"Low stock: {p['name']} ({p['stock']} left)")

    st.subheader("Restock")
    if products:
        c1, c2 = st.columns(2)
        r = c1.selectbox("Product", range(len(products)), format_func=pname)
        q = c2.number_input("Add quantity", 1)
        if st.button("Restock"):
            s.restock(r, q)
            done("Stock added.")
