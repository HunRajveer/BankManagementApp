import json
import random
import string
import streamlit as st
from pathlib import Path

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="NeoBank",
    page_icon="🏦",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Mono:wght@300;400;500&display=swap');

/* ── Reset & base ── */
*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background: #0a0a0f !important;
    color: #e8e4d9 !important;
    font-family: 'Syne', sans-serif !important;
}

[data-testid="stAppViewContainer"] {
    background: radial-gradient(ellipse 80% 60% at 50% -10%, #1a1040 0%, #0a0a0f 60%) !important;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }

/* ── Main container ── */
[data-testid="stMain"] .block-container {
    max-width: 680px !important;
    padding: 2rem 1.5rem 4rem !important;
}

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 3rem 0 2rem;
    position: relative;
}
.hero-badge {
    display: inline-block;
    background: rgba(124, 77, 255, 0.15);
    border: 1px solid rgba(124, 77, 255, 0.4);
    color: #b39dff;
    font-family: 'DM Mono', monospace;
    font-size: 0.65rem;
    letter-spacing: 0.2em;
    padding: 0.3rem 0.9rem;
    border-radius: 2rem;
    margin-bottom: 1.2rem;
    text-transform: uppercase;
}
.hero h1 {
    font-size: 3.2rem;
    font-weight: 800;
    letter-spacing: -0.03em;
    margin: 0 0 0.5rem;
    background: linear-gradient(135deg, #ffffff 30%, #b39dff 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    line-height: 1.05;
}
.hero p {
    color: #7a7591;
    font-size: 0.95rem;
    font-family: 'DM Mono', monospace;
    letter-spacing: 0.02em;
}

/* ── Cards ── */
.card {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 16px;
    padding: 1.8rem 2rem;
    margin: 1.2rem 0;
    backdrop-filter: blur(8px);
}
.card-title {
    font-size: 0.65rem;
    font-family: 'DM Mono', monospace;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #7c4dff;
    margin-bottom: 0.4rem;
}
.balance-num {
    font-size: 2.6rem;
    font-weight: 700;
    letter-spacing: -0.04em;
    color: #e8e4d9;
}
.balance-num span { font-size: 1.1rem; color: #7a7591; margin-right: 4px; }
.acc-chip {
    display: inline-block;
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 6px;
    padding: 0.2rem 0.7rem;
    font-family: 'DM Mono', monospace;
    font-size: 0.75rem;
    color: #b39dff;
    margin-top: 0.5rem;
    letter-spacing: 0.08em;
}
.info-row {
    display: flex;
    justify-content: space-between;
    padding: 0.6rem 0;
    border-bottom: 1px solid rgba(255,255,255,0.05);
    font-size: 0.9rem;
}
.info-row:last-child { border-bottom: none; }
.info-label { color: #7a7591; font-family: 'DM Mono', monospace; font-size: 0.78rem; }
.info-val { color: #e8e4d9; font-weight: 600; }

/* ── Tab nav ── */
.stTabs [data-baseweb="tab-list"] {
    background: rgba(255,255,255,0.03) !important;
    border: 1px solid rgba(255,255,255,0.07) !important;
    border-radius: 12px !important;
    padding: 4px !important;
    gap: 2px !important;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    color: #7a7591 !important;
    border-radius: 9px !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.78rem !important;
    letter-spacing: 0.05em !important;
    padding: 0.5rem 1rem !important;
    border: none !important;
    transition: all 0.2s !important;
}
.stTabs [aria-selected="true"] {
    background: rgba(124, 77, 255, 0.25) !important;
    color: #c9b8ff !important;
}
.stTabs [data-baseweb="tab-highlight"] { display: none !important; }
.stTabs [data-baseweb="tab-border"] { display: none !important; }

/* ── Inputs ── */
[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] input {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px !important;
    color: #e8e4d9 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.9rem !important;
    padding: 0.6rem 0.9rem !important;
    transition: border-color 0.2s !important;
}
[data-testid="stTextInput"] input:focus,
[data-testid="stNumberInput"] input:focus {
    border-color: rgba(124, 77, 255, 0.6) !important;
    box-shadow: 0 0 0 3px rgba(124, 77, 255, 0.1) !important;
}
[data-testid="stTextInput"] label,
[data-testid="stNumberInput"] label {
    color: #7a7591 !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 0.75rem !important;
    letter-spacing: 0.08em !important;
}

/* ── Buttons ── */
.stButton > button {
    background: linear-gradient(135deg, #7c4dff 0%, #5c35cc 100%) !important;
    color: #ffffff !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Syne', sans-serif !important;
    font-weight: 700 !important;
    font-size: 0.88rem !important;
    letter-spacing: 0.06em !important;
    padding: 0.65rem 1.6rem !important;
    width: 100% !important;
    transition: all 0.2s ease !important;
    box-shadow: 0 4px 20px rgba(124, 77, 255, 0.25) !important;
    text-transform: uppercase !important;
}
.stButton > button:hover {
    transform: translateY(-1px) !important;
    box-shadow: 0 6px 28px rgba(124, 77, 255, 0.4) !important;
    background: linear-gradient(135deg, #9060ff 0%, #7045e0 100%) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ── Alerts ── */
[data-testid="stSuccess"] {
    background: rgba(16, 185, 129, 0.1) !important;
    border: 1px solid rgba(16, 185, 129, 0.3) !important;
    border-radius: 10px !important;
    color: #6ee7b7 !important;
}
[data-testid="stError"] {
    background: rgba(239, 68, 68, 0.1) !important;
    border: 1px solid rgba(239, 68, 68, 0.3) !important;
    border-radius: 10px !important;
    color: #fca5a5 !important;
}
[data-testid="stWarning"] {
    background: rgba(245, 158, 11, 0.1) !important;
    border: 1px solid rgba(245, 158, 11, 0.3) !important;
    border-radius: 10px !important;
    color: #fcd34d !important;
}
[data-testid="stInfo"] {
    background: rgba(99, 102, 241, 0.1) !important;
    border: 1px solid rgba(99, 102, 241, 0.3) !important;
    border-radius: 10px !important;
    color: #a5b4fc !important;
}

/* ── Section divider ── */
.section-label {
    font-family: 'DM Mono', monospace;
    font-size: 0.62rem;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #4a4560;
    margin: 1.8rem 0 0.8rem;
    display: flex;
    align-items: center;
    gap: 0.8rem;
}
.section-label::after {
    content: '';
    flex: 1;
    height: 1px;
    background: rgba(255,255,255,0.05);
}

/* ── Danger button variant ── */
.danger-btn .stButton > button {
    background: linear-gradient(135deg, #ef4444 0%, #b91c1c 100%) !important;
    box-shadow: 0 4px 20px rgba(239, 68, 68, 0.2) !important;
}
.danger-btn .stButton > button:hover {
    background: linear-gradient(135deg, #f87171 0%, #dc2626 100%) !important;
    box-shadow: 0 6px 28px rgba(239, 68, 68, 0.35) !important;
}

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 4px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(124,77,255,0.3); border-radius: 4px; }
</style>
""", unsafe_allow_html=True)

# ── Bank Logic ────────────────────────────────────────────────────────────────
DATABASE = "database.json"

def load_data():
    if Path(DATABASE).exists():
        with open(DATABASE) as f:
            return json.loads(f.read())
    return []

def save_data(data):
    with open(DATABASE, "w") as f:
        f.write(json.dumps(data, indent=2))

def generate_account_number():
    alpha = random.choices(string.ascii_uppercase, k=6)
    num   = random.choices(string.digits, k=4)
    acc   = alpha + num
    random.shuffle(acc)
    return "".join(acc)

def find_user(data, accno, pin):
    matches = [i for i in data if i["Account Number"] == accno and i["pin"] == pin]
    return matches[0] if matches else None

# ── Session state ─────────────────────────────────────────────────────────────
if "bank_data" not in st.session_state:
    st.session_state.bank_data = load_data()

data = st.session_state.bank_data

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-badge">✦ Digital Banking</div>
    <h1>NeoBank</h1>
    <p>Secure · Modern · Instant</p>
</div>
""", unsafe_allow_html=True)

# ── Tabs ──────────────────────────────────────────────────────────────────────
tabs = st.tabs(["＋ Create", "⬆ Deposit", "⬇ Withdraw", "◎ Profile", "✎ Update", "✕ Delete"])

# ────────────────────────────────────────────────────────────────────────────
# TAB 1 — Create Account
# ────────────────────────────────────────────────────────────────────────────
with tabs[0]:
    st.markdown('<div class="section-label">New Account</div>', unsafe_allow_html=True)
    st.markdown('<div class="card">', unsafe_allow_html=True)

    name  = st.text_input("Full Name", placeholder="e.g. Rajveer Singh", key="c_name")
    age   = st.number_input("Age", min_value=1, max_value=120, value=18, key="c_age")
    email = st.text_input("Email Address", placeholder="you@example.com", key="c_email")
    pin   = st.text_input("4-digit PIN", placeholder="••••", max_chars=4,
                           type="password", key="c_pin")
    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("OPEN ACCOUNT", key="btn_create"):
        if not all([name, email, pin]):
            st.error("Please fill in all fields.")
        elif not pin.isdigit() or len(pin) != 4:
            st.error("PIN must be exactly 4 digits.")
        elif age < 12:
            st.error("Minimum age to open an account is 12.")
        else:
            accno = generate_account_number()
            new_user = {
                "name": name, "age": age, "email": email,
                "Account Number": accno, "balance": 0, "pin": int(pin)
            }
            data.append(new_user)
            save_data(data)
            st.success("Account created successfully!")
            st.markdown(f"""
            <div class="card" style="margin-top:1rem;">
                <div class="card-title">Your Account Number</div>
                <div class="acc-chip" style="font-size:1.1rem; padding:0.5rem 1.2rem;">{accno}</div>
                <p style="color:#7a7591; font-size:0.78rem; margin-top:0.8rem; font-family:'DM Mono',monospace;">
                    Save this — you'll need it to access all services.
                </p>
            </div>
            """, unsafe_allow_html=True)

# ────────────────────────────────────────────────────────────────────────────
# TAB 2 — Deposit
# ────────────────────────────────────────────────────────────────────────────
with tabs[1]:
    st.markdown('<div class="section-label">Deposit Funds</div>', unsafe_allow_html=True)
    st.markdown('<div class="card">', unsafe_allow_html=True)

    d_accno = st.text_input("Account Number", key="d_accno")
    d_pin   = st.text_input("PIN", type="password", max_chars=4, key="d_pin")
    d_amt   = st.number_input("Amount (₹)", min_value=1, value=500, step=100, key="d_amt")
    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("DEPOSIT", key="btn_deposit"):
        if not d_accno or not d_pin:
            st.error("Account number and PIN are required.")
        else:
            user = find_user(data, d_accno, int(d_pin) if d_pin.isdigit() else -1)
            if not user:
                st.error("Account not found. Check your credentials.")
            else:
                user["balance"] += d_amt
                save_data(data)
                st.success(f"₹{d_amt:,} deposited. New balance: ₹{user['balance']:,}")

# ────────────────────────────────────────────────────────────────────────────
# TAB 3 — Withdraw
# ────────────────────────────────────────────────────────────────────────────
with tabs[2]:
    st.markdown('<div class="section-label">Withdraw Funds</div>', unsafe_allow_html=True)
    st.markdown('<div class="card">', unsafe_allow_html=True)

    w_accno = st.text_input("Account Number", key="w_accno")
    w_pin   = st.text_input("PIN", type="password", max_chars=4, key="w_pin")
    w_amt   = st.number_input("Amount (₹)", min_value=1, value=200, step=100, key="w_amt")
    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("WITHDRAW", key="btn_withdraw"):
        if not w_accno or not w_pin:
            st.error("Account number and PIN are required.")
        else:
            user = find_user(data, w_accno, int(w_pin) if w_pin.isdigit() else -1)
            if not user:
                st.error("Account not found. Check your credentials.")
            elif w_amt > user["balance"]:
                st.warning(f"Insufficient balance. Available: ₹{user['balance']:,}")
            else:
                user["balance"] -= w_amt
                save_data(data)
                st.success(f"₹{w_amt:,} withdrawn. Remaining balance: ₹{user['balance']:,}")

# ────────────────────────────────────────────────────────────────────────────
# TAB 4 — Profile / Show Details
# ────────────────────────────────────────────────────────────────────────────
with tabs[3]:
    st.markdown('<div class="section-label">Account Details</div>', unsafe_allow_html=True)
    st.markdown('<div class="card">', unsafe_allow_html=True)

    s_accno = st.text_input("Account Number", key="s_accno")
    s_pin   = st.text_input("PIN", type="password", max_chars=4, key="s_pin")
    st.markdown("</div>", unsafe_allow_html=True)

    if st.button("VIEW DETAILS", key="btn_show"):
        if not s_accno or not s_pin:
            st.error("Account number and PIN are required.")
        else:
            user = find_user(data, s_accno, int(s_pin) if s_pin.isdigit() else -1)
            if not user:
                st.error("Account not found.")
            else:
                st.markdown(f"""
                <div class="card" style="margin-top:1rem;">
                    <div class="card-title">Balance</div>
                    <div class="balance-num"><span>₹</span>{user['balance']:,}</div>
                    <div class="acc-chip">{user['Account Number']}</div>
                </div>
                <div class="card">
                    <div class="info-row">
                        <span class="info-label">Name</span>
                        <span class="info-val">{user['name']}</span>
                    </div>
                    <div class="info-row">
                        <span class="info-label">Email</span>
                        <span class="info-val">{user['email']}</span>
                    </div>
                    <div class="info-row">
                        <span class="info-label">Age</span>
                        <span class="info-val">{user['age']} yrs</span>
                    </div>
                    <div class="info-row">
                        <span class="info-label">Account No.</span>
                        <span class="info-val" style="font-family:'DM Mono',monospace;">{user['Account Number']}</span>
                    </div>
                </div>
                """, unsafe_allow_html=True)

# ────────────────────────────────────────────────────────────────────────────
# TAB 5 — Update Details
# ────────────────────────────────────────────────────────────────────────────
with tabs[4]:
    st.markdown('<div class="section-label">Update Profile</div>', unsafe_allow_html=True)
    st.markdown('<div class="card">', unsafe_allow_html=True)

    u_accno = st.text_input("Account Number", key="u_accno")
    u_pin   = st.text_input("Current PIN", type="password", max_chars=4, key="u_pin")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="section-label">New Values (leave blank to keep current)</div>',
                unsafe_allow_html=True)
    st.markdown('<div class="card">', unsafe_allow_html=True)

    u_name  = st.text_input("New Name", placeholder="Leave blank to keep current", key="u_name")
    u_email = st.text_input("New Email", placeholder="Leave blank to keep current", key="u_email")
    u_newpin= st.text_input("New PIN", type="password", max_chars=4,
                             placeholder="Leave blank to keep current", key="u_newpin")
    st.markdown("</div>", unsafe_allow_html=True)
    st.caption("⚠️ Balance, Account Number, and Age cannot be changed.")

    if st.button("SAVE CHANGES", key="btn_update"):
        if not u_accno or not u_pin:
            st.error("Account number and current PIN are required.")
        else:
            user = find_user(data, u_accno, int(u_pin) if u_pin.isdigit() else -1)
            if not user:
                st.error("Account not found.")
            else:
                if u_newpin and (not u_newpin.isdigit() or len(u_newpin) != 4):
                    st.error("New PIN must be exactly 4 digits.")
                else:
                    if u_name:  user["name"]  = u_name
                    if u_email: user["email"] = u_email
                    if u_newpin: user["pin"]  = int(u_newpin)
                    save_data(data)
                    st.success("Profile updated successfully!")

# ────────────────────────────────────────────────────────────────────────────
# TAB 6 — Delete Account
# ────────────────────────────────────────────────────────────────────────────
with tabs[5]:
    st.markdown('<div class="section-label">Close Account</div>', unsafe_allow_html=True)
    st.markdown('<div class="card">', unsafe_allow_html=True)

    del_accno = st.text_input("Account Number", key="del_accno")
    del_pin   = st.text_input("PIN", type="password", max_chars=4, key="del_pin")
    confirm   = st.checkbox("I understand this action is permanent and cannot be undone.",
                             key="del_confirm")
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="danger-btn">', unsafe_allow_html=True)
    if st.button("DELETE ACCOUNT", key="btn_delete"):
        if not del_accno or not del_pin:
            st.error("Account number and PIN are required.")
        elif not confirm:
            st.warning("Please check the confirmation box to proceed.")
        else:
            user = find_user(data, del_accno, int(del_pin) if del_pin.isdigit() else -1)
            if not user:
                st.error("Account not found.")
            else:
                data.remove(user)
                save_data(data)
                st.success("Account has been permanently closed.")
    st.markdown("</div>", unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div style="text-align:center; margin-top:4rem; padding-top:2rem;
            border-top:1px solid rgba(255,255,255,0.05);">
    <p style="font-family:'DM Mono',monospace; font-size:0.65rem;
              color:#3a3555; letter-spacing:0.15em; text-transform:uppercase;">
        NeoBank · Secure Local Storage · Built with Streamlit
    </p>
</div>
""", unsafe_allow_html=True)