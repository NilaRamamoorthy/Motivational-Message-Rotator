from flask import Flask
import itertools
import random

app = Flask(__name__)

# ---------------------------
# Messages (edit/add your own)
# ---------------------------
MESSAGES = [
    "Believe you can and you're halfway there.",
    "Small steps every day lead to big results.",
    "Your only limit is your mind.",
    "Stay consistent; results will follow.",
    "Dream big. Start small. Act now.",
    "You are stronger than you think.",
    "Make progress, not excuses.",
    "Discipline beats motivation."
]

# Shuffle once per (re)start so dev server reload shows different orders
_shuffled = MESSAGES[:]
random.shuffle(_shuffled)

# A simple rotator that returns the next message each time /message is called
_rotator = itertools.cycle(_shuffled)

# A light color palette to keep things fun
COLORS = [
    "#0ea5e9", "#22c55e", "#f59e0b", "#ef4444",
    "#a855f7", "#14b8a6", "#eab308", "#3b82f6"
]


def render_card(title: str, message: str, accent: str):
    """Return a colorful HTML card with inline CSS."""
    return f"""
    <!doctype html>
    <html lang="en">
    <head>
      <meta charset="utf-8">
      <title>Motivational Message</title>
      <style>
        :root {{
          --accent: {accent};
          --bg: #0b1220;
          --card: #111a2d;
          --text: #e9eefb;
          --muted: #a9b3c6;
        }}
        body {{
          margin: 0; font-family: system-ui, -apple-system, Segoe UI, Roboto, Arial, sans-serif;
          background: var(--bg); color: var(--text);
          display:flex; align-items:center; justify-content:center; min-height:100vh;
        }}
        .card {{
          width:min(760px, 92vw);
          background: var(--card);
          border: 1px solid rgba(255,255,255,0.08);
          border-left: 8px solid var(--accent);
          border-radius: 18px;
          padding: 28px 28px;
          box-shadow: 0 12px 36px rgba(0,0,0,.35);
        }}
        h1, h2 {{ margin: 0 0 .4rem }}
        .muted {{ color: var(--muted); margin-bottom: 1rem; }}
        .quote {{
          font-size: clamp(22px, 3.2vw, 30px);
          line-height: 1.5;
          padding: 14px 0 6px;
        }}
        a {{
          color: var(--accent); text-decoration: none; border-bottom: 1px dashed currentColor;
        }}
        a:hover {{ opacity: .9 }}
        .links {{ margin-top: 14px; display:flex; gap:14px; flex-wrap:wrap }}
        .pill {{
          padding: 8px 12px; border-radius: 999px; background: rgba(255,255,255,0.05);
          border: 1px solid rgba(255,255,255,0.08);
        }}
      </style>
    </head>
    <body>
      <main class="card">
        <h2 class="muted">{title}</h2>
        <div class="quote">“<b>{message}</b>”</div>
        <div class="links">
          <span class="pill"><a href="/message">Next message</a></span>
          <span class="pill"><a href="/message/0">Message #0</a></span>
          <span class="pill"><a href="/message/3">Message #3</a></span>
          <span class="pill"><a href="/message/7">Message #7</a></span>
        </div>
      </main>
    </body>
    </html>
    """


# ---------------------------
# Routes
# ---------------------------

@app.route("/message")
def message_rotate():
    """Returns a different quote each time by advancing the cycle."""
    msg = next(_rotator)
    # Pick a color based on the message (stable across calls for same msg)
    accent = COLORS[hash(msg) % len(COLORS)]
    return render_card("Motivational Message", msg, accent)


@app.route("/message/<int:index>")
def message_by_index(index: int):
    """Select message by zero-based index (supports wrap-around)."""
    if not MESSAGES:
        return render_card("Motivational Message", "No messages defined.", COLORS[0])
    idx = index % len(MESSAGES)
    msg = MESSAGES[idx]
    accent = COLORS[idx % len(COLORS)]
    return render_card(f"Message #{idx}", msg, accent)


# Optional: a simple landing page
@app.route("/")
def home():
    accent = COLORS[0]
    return render_card(
        "Welcome",
        "Use /message for the next motivational quote, or /message/<index> to pick one.",
        accent
    )


# ---------------------------
# Entrypoint (dev server)
# ---------------------------
if __name__ == "__main__":
    # debug=True: auto-reload on code change + detailed error pages
    app.run(debug=False)
