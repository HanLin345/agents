"""Styling constants for the digital twin Gradio app."""

GOLD = "#ecad0a"
BLUE = "#209dd7"
PURPLE = "#753991"

EXAMPLES = [
    "Tell me about your background and experience.",
    "What kinds of projects are you working on now?",
    "What are your strongest technical skills?",
    "How can I get in touch with you?",
]

# Short labels shown on the example buttons (the full question above is what gets sent).
EXAMPLE_LABELS = [
    "🎓 Background & experience",
    "🚀 What I'm building now",
    "⚡ Strongest skills",
    "📬 Get in touch",
]

CSS = """
/* Neon arcade theme: always dark, lit by pink / blue / purple "tubes". */
:root {
  --twin-gold: #ecad0a;
  --twin-blue: #209dd7;
  --twin-purple: #753991;
  --twin-pink: #ec4899;
  --twin-bg: #07060c;
  --twin-surface: #0e0c16;
  --twin-glass: rgba(18, 15, 28, 0.78);
  --twin-border: #2a2540;
  --twin-border-strong: #3d3560;
  --twin-text: #ececef;
  --twin-muted: #8f8aa3;
  --twin-glow-pink: 0 0 6px rgba(236, 72, 153, 0.9), 0 0 18px rgba(236, 72, 153, 0.45);
  --twin-glow-blue: 0 0 6px rgba(32, 157, 215, 0.9), 0 0 18px rgba(32, 157, 215, 0.45);
}

footer, .built-with, .show-api, .api-docs { display: none !important; }

html, body, gradio-app {
  background: radial-gradient(ellipse at top, #1b0f2e 0%, var(--twin-bg) 60%) fixed !important;
  background-color: var(--twin-bg) !important;
}

/* ---------- Stable layout ---------- */
.gradio-container {
  background: transparent !important;
  color: var(--twin-text) !important;
  font-family: 'Outfit', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
  width: 100% !important;
  max-width: 880px !important;
  min-width: 0 !important;
  margin: 0 auto !important;
  padding: 32px 24px 48px !important;
  text-align: center;
}
.gradio-container .main, .gradio-container .contain, .gradio-container .wrap {
  width: 100% !important;
  max-width: 100% !important;
  min-width: 0 !important;
  text-align: left;
}
.gradio-container * { min-width: 0; }

/* ---------- Title: neon sign ---------- */
.gradio-container h1 {
  font-family: 'Righteous', 'Outfit', sans-serif !important;
  font-size: 34px !important;
  font-weight: 400 !important;
  letter-spacing: 0.25em !important;
  text-transform: uppercase !important;
  text-align: center !important;
  display: inline-block !important;
  margin: 8px 0 10px !important;
  padding: 10px 22px 10px 28px !important;
  /* Near-white tube with layered pink glow, on a dark board */
  color: #fff0f7 !important;
  -webkit-text-fill-color: #fff0f7 !important;
  background: #0d0d10 !important;
  border: 2px solid var(--twin-pink) !important;
  border-radius: 12px !important;
  text-shadow:
    0 0 4px #fff,
    0 0 10px var(--twin-pink),
    0 0 20px var(--twin-pink),
    0 0 40px var(--twin-pink);
  box-shadow:
    0 0 8px var(--twin-pink),
    inset 0 0 8px var(--twin-pink);
  animation: twin-neon-flicker 5s infinite;
}
.gradio-container h1::before,
.gradio-container h1::after {
  content: '✦';
  color: var(--twin-pink);
  font-size: 0.6em;
  vertical-align: middle;
}
.gradio-container h1::before { margin-right: 0.5em; }
.gradio-container h1::after { margin-left: 0.25em; }
/* Mostly steady, with a quick stutter now and then like a real tube */
@keyframes twin-neon-flicker {
  0%, 18%, 22%, 25%, 53%, 57%, 100% { opacity: 1; }
  20%, 24%, 55% { opacity: 0.45; }
}

/* ---------- Subtitle: smaller blue neon line ---------- */
.gradio-container .twin-subtitle {
  font-family: 'JetBrains Mono', 'SF Mono', Menlo, monospace !important;
  font-size: 13px !important;
  letter-spacing: 0.18em !important;
  text-transform: uppercase !important;
  text-align: center !important;
  color: #d6f1ff !important;
  text-shadow: 0 0 4px var(--twin-blue), 0 0 12px var(--twin-blue);
  margin: 0 0 18px !important;
}

/* ---------- Rounded corners on structural pieces ---------- */
.chatbot, .block, .form,
button, input, textarea {
  border-radius: 14px !important;
}

/* ---------- Block surfaces ---------- */
.block, .form { background: transparent !important; box-shadow: none !important; border-color: transparent !important; }

/* ---------- Hide the Chatbot label / header strip ---------- */
.chatbot > .block-label,
.chatbot > label,
.chatbot .label-wrap,
.chatbot .block-label,
.chatbot > .label-container {
  display: none !important;
}

/* ---------- Chatbot frame: blue neon screen over a synthwave grid ---------- */
.chatbot, .chatbot.block {
  border: 1px solid var(--twin-blue) !important;
  box-shadow: var(--twin-glow-blue), inset 0 0 24px rgba(32, 157, 215, 0.15) !important;
  min-height: 460px !important;
  background-color: var(--twin-surface) !important;
  /* Top layer fades the grid out toward the top, so it reads as a floor */
  background-image:
    linear-gradient(to bottom, var(--twin-surface) 0%, rgba(14, 12, 22, 0.85) 40%, rgba(14, 12, 22, 0) 100%),
    linear-gradient(rgba(117, 57, 145, 0.45) 1px, transparent 1px),
    linear-gradient(90deg, rgba(117, 57, 145, 0.45) 1px, transparent 1px) !important;
  background-size: 100% 100%, 36px 36px, 36px 36px !important;
  background-position: 0 0, 0 100%, 50% 0 !important;
}
.chatbot .placeholder, .chatbot .placeholder * { color: var(--twin-muted) !important; }

/* ---------- Message rows: strip parent backgrounds ---------- */
.message-row,
.message-row > div,
.message-row .role,
.message-wrap, .bubble-wrap {
  background: transparent !important;
  border: 0 !important;
  box-shadow: none !important;
}

/* ---------- Reset borders on every bubble variant first ---------- */
.message-row .message,
.message-row .message-bubble,
.message-row .bubble {
  border: 0 !important;
  box-shadow: none !important;
  padding: 6px 10px !important;
}

/* ---------- Neon glass bubbles ----------
   Dark frosted glass with a glowing outline (blue = you, pink = Han2.0) and one
   squared-off "tail" corner. Applied to every common bubble class, then
   suppressed on any *nested* instance below so only the outermost one glows. */
.message-row.user-row .message,
.message-row.user-row .message-bubble,
.message-row[data-role="user"] .message,
.message-row[data-role="user"] .message-bubble {
  background: var(--twin-glass) !important;
  color: var(--twin-text) !important;
  border: 1px solid var(--twin-blue) !important;
  border-radius: 16px 16px 4px 16px !important;
  box-shadow: var(--twin-glow-blue) !important;
  padding: 8px 14px 10px !important;
  backdrop-filter: blur(6px);
}
.message-row.bot-row .message,
.message-row.bot-row .message-bubble,
.message-row[data-role="assistant"] .message,
.message-row[data-role="assistant"] .message-bubble {
  background: var(--twin-glass) !important;
  color: var(--twin-text) !important;
  border: 1px solid var(--twin-pink) !important;
  border-radius: 16px 16px 16px 4px !important;
  box-shadow: var(--twin-glow-pink) !important;
  padding: 8px 14px 10px !important;
  backdrop-filter: blur(6px);
}

/* ---------- Name tags above each message ---------- */
.message-row.user-row .message::before,
.message-row[data-role="user"] .message::before,
.message-row.bot-row .message::before,
.message-row[data-role="assistant"] .message::before {
  display: block;
  font-family: 'JetBrains Mono', 'SF Mono', Menlo, monospace;
  font-size: 10px;
  font-weight: 700;
  letter-spacing: 0.2em;
  margin-bottom: 4px;
}
.message-row.user-row .message::before,
.message-row[data-role="user"] .message::before {
  content: 'YOU';
  color: #bfe9ff;
  text-shadow: 0 0 6px var(--twin-blue);
}
.message-row.bot-row .message::before,
.message-row[data-role="assistant"] .message::before {
  content: 'HAN2.0';
  color: #ffd1e8;
  text-shadow: 0 0 6px var(--twin-pink);
}

/* ---------- Messages pop in ---------- */
.message-row { animation: twin-pop 0.35s cubic-bezier(0.34, 1.56, 0.64, 1) both; }
.message-row.user-row { transform-origin: bottom right; }
.message-row.bot-row { transform-origin: bottom left; }
@keyframes twin-pop {
  from { opacity: 0; transform: scale(0.6) translateY(12px); }
  to { opacity: 1; transform: none; }
}

.message-row.user-row .message .message,
.message-row.user-row .message .message-bubble,
.message-row.user-row .message-bubble .message,
.message-row.user-row .message-bubble .message-bubble,
.message-row.bot-row .message .message,
.message-row.bot-row .message .bubble,
.message-row.bot-row .message .message-bubble,
.message-row.bot-row .bubble .message,
.message-row.bot-row .bubble .bubble,
.message-row.bot-row .bubble .message-bubble,
.message-row.bot-row .message-bubble .message,
.message-row.bot-row .message-bubble .bubble,
.message-row.bot-row .message-bubble .message-bubble,
.message-row[data-role="assistant"] .message .message,
.message-row[data-role="assistant"] .message .bubble,
.message-row[data-role="assistant"] .message .message-bubble,
.message-row[data-role="assistant"] .bubble .message,
.message-row[data-role="assistant"] .bubble .bubble,
.message-row[data-role="assistant"] .bubble .message-bubble,
.message-row[data-role="assistant"] .message-bubble .message,
.message-row[data-role="assistant"] .message-bubble .bubble,
.message-row[data-role="assistant"] .message-bubble .message-bubble {
  border: 0 !important;
  box-shadow: none !important;
  background: transparent !important;
}
.message-row .message .message::before { content: none !important; }

/* ---------- Uniform font size in bubbles ----------
   The "first paragraph different size" was caused by a leaky `.prose p:first-of-type`
   selector. Force every paragraph in a bubble to the same size. */
.message-row .message,
.message-row .message-bubble,
.message-row .bubble {
  font-size: 14px !important;
  line-height: 1.55 !important;
}
.message-row .message p,
.message-row .message-bubble p,
.message-row .bubble p,
.message-row .prose p {
  font-size: 14px !important;
  line-height: 1.55 !important;
  margin: 0 0 8px !important;
  color: inherit !important;
}
.message-row .message p:last-child,
.message-row .message-bubble p:last-child,
.message-row .bubble p:last-child,
.message-row .prose p:last-child { margin-bottom: 0 !important; }

/* Strip stray internal borders/backgrounds from anything inside a bubble */
.message-row .message *,
.message-row .message-bubble *,
.message-row .bubble * {
  background: transparent !important;
  border-color: transparent !important;
  box-shadow: none !important;
  color: inherit !important;
}
.message-row .message a,
.message-row .message-bubble a {
  color: #ffd1e8 !important;
  text-decoration: underline;
  text-shadow: 0 0 6px var(--twin-pink);
}

/* ---------- Typing indicator: three pulsing pink dots ---------- */
.message-row .message .dots .dot,
.message-row .dots .dot {
  width: 8px !important;
  height: 8px !important;
  border-radius: 50% !important;
  background: var(--twin-pink) !important;
  box-shadow: var(--twin-glow-pink) !important;
  animation: twin-dot-pulse 1s ease-in-out infinite !important;
}
.message-row .dots .dot:nth-child(2) { animation-delay: 0.15s !important; }
.message-row .dots .dot:nth-child(3) { animation-delay: 0.3s !important; }
@keyframes twin-dot-pulse {
  0%, 100% { opacity: 0.25; transform: scale(0.7); }
  50% { opacity: 1; transform: scale(1.15); }
}

/* ---------- Input row alignment ---------- */
.input-row,
.gr-input-row,
.chat-input-row,
form[class*="input"] { align-items: stretch !important; }

/* ---------- Input: dim tube that lights up pink when focused ---------- */
textarea, input[type="text"] {
  background: var(--twin-surface) !important;
  border: 1px solid var(--twin-border-strong) !important;
  color: var(--twin-text) !important;
  font-family: 'Outfit', -apple-system, BlinkMacSystemFont, sans-serif !important;
  font-size: 14px !important;
  padding: 12px 14px !important;
  line-height: 1.4 !important;
  min-height: 48px !important;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}
textarea:focus, input[type="text"]:focus {
  border-color: var(--twin-pink) !important;
  outline: none !important;
  box-shadow: var(--twin-glow-pink) !important;
}
textarea::placeholder, input::placeholder { color: var(--twin-muted) !important; }

/* ---------- Buttons ---------- */
button {
  font-family: 'JetBrains Mono', 'SF Mono', Menlo, monospace !important;
  letter-spacing: 0.12em !important;
  text-transform: uppercase !important;
  font-size: 11px !important;
  font-weight: 600 !important;
  border: 1px solid var(--twin-border-strong) !important;
  background: transparent !important;
  color: var(--twin-text) !important;
  padding: 0 16px !important;
  min-height: 48px !important;
  align-self: stretch !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  cursor: pointer;
  transition: background 0.12s ease, color 0.12s ease, border-color 0.12s ease, box-shadow 0.12s ease;
}
button:hover { border-color: var(--twin-pink) !important; color: #ffd1e8 !important; }

/* ---------- Submit button: glowing pink ---------- */
button.primary,
button[variant="primary"],
button.submit,
button.submit-button,
.submit-button,
button.lg.primary {
  background: var(--twin-pink) !important;
  border: 1px solid var(--twin-pink) !important;
  color: #111111 !important;
  box-shadow: var(--twin-glow-pink) !important;
  min-height: 48px !important;
  align-self: stretch !important;
  padding: 0 14px !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  transition: transform 0.1s ease, background 0.12s ease, box-shadow 0.12s ease !important;
}
button.primary:hover,
button.submit:hover,
.submit-button:hover,
button.lg.primary:hover {
  background: #f472b6 !important;
  border-color: #f472b6 !important;
  color: #111111 !important;
  box-shadow: 0 0 8px #f472b6, 0 0 28px rgba(236, 72, 153, 0.7) !important;
  animation: twin-wiggle 0.4s ease-in-out;
}
/* Squish on press */
button.primary:active,
button.submit:active,
.submit-button:active,
button.lg.primary:active {
  transform: scale(0.88, 0.78) !important;
}
@keyframes twin-wiggle {
  0%, 100% { transform: rotate(0); }
  25% { transform: rotate(-8deg); }
  75% { transform: rotate(8deg); }
}

/* ---------- Submit-button icon: center vertically and size correctly ---------- */
button.submit svg,
button.submit-button svg,
.submit-button svg,
button.primary svg,
button[variant="primary"] svg {
  width: 18px !important;
  height: 18px !important;
  margin: 0 auto !important;
  display: block !important;
  align-self: center !important;
  color: #111111 !important;
  fill: currentColor !important;
  stroke: currentColor !important;
}

/* ---------- Examples: 2x2 grid of neon pills that switch on when hovered ---------- */
.examples, .examples-holder, [data-testid="examples"] {
  background: transparent !important;
  display: grid !important;
  grid-template-columns: repeat(2, minmax(0, 1fr)) !important;
  gap: 14px !important;
  max-width: 620px !important;
  margin: 24px auto 0 !important;
  padding: 0 16px !important;
}
.examples .example, .examples button, [data-testid="examples"] button {
  background: rgba(14, 12, 22, 0.85) !important;
  border: 1px solid rgba(236, 72, 153, 0.35) !important;
  border-radius: 999px !important;
  color: var(--twin-muted) !important;
  text-transform: none !important;
  letter-spacing: 0.02em !important;
  font-family: 'Outfit', -apple-system, BlinkMacSystemFont, sans-serif !important;
  font-size: 14px !important;
  font-weight: 500 !important;
  padding: 12px 20px !important;
  min-height: 0 !important;
  width: 100% !important;
  align-self: auto !important;
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  text-align: center !important;
  box-shadow: none !important;
  transition: border-color 0.15s ease, color 0.15s ease, box-shadow 0.15s ease, transform 0.15s ease !important;
}
.examples .example *, .examples button * { color: inherit !important; text-align: center !important; }
.examples .example:hover, .examples button:hover, [data-testid="examples"] button:hover {
  border-color: var(--twin-pink) !important;
  color: #fff0f7 !important;
  text-shadow: 0 0 6px var(--twin-pink);
  box-shadow: var(--twin-glow-pink), inset 0 0 10px rgba(236, 72, 153, 0.25) !important;
  transform: translateY(-2px) !important;
}

/* ---------- Icon buttons (clear, retry, copy) ---------- */
.icon-button, .chatbot .icon-button {
  color: var(--twin-muted) !important;
  background: transparent !important;
  border: 0 !important;
  min-height: 0 !important;
  align-self: auto !important;
  padding: 4px !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  box-shadow: none !important;
}
.icon-button:hover, .chatbot .icon-button:hover { color: var(--twin-pink) !important; }

/* ---------- Scrollbar ---------- */
::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: var(--twin-bg); }
::-webkit-scrollbar-thumb { background: var(--twin-border-strong); }
::-webkit-scrollbar-thumb:hover { background: var(--twin-purple); }

/* ---------- Selection ---------- */
::selection { background: var(--twin-pink); color: #111111; }

/* ---------- Mobile ---------- */
@media (max-width: 640px) {
  .gradio-container { padding: 22px 14px 36px !important; }
  .gradio-container h1 { font-size: 24px !important; letter-spacing: 0.15em !important; }
  .examples, .examples-holder, [data-testid="examples"] { grid-template-columns: 1fr !important; }
}

/* ---------- Calm everything down for people who prefer less motion ---------- */
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after { animation: none !important; transition: none !important; }
}
"""

# Loads the fonts: Righteous (neon title), Outfit (body), JetBrains Mono (tags & buttons).
HEAD = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Righteous&family=Outfit:wght@400;500;700&family=JetBrains+Mono:wght@400;700&display=swap" rel="stylesheet">
"""

SUBTITLE = "<p class='twin-subtitle'>Talk to my AI twin about my career</p>"

PLACEHOLDER = "Ask me anything… I promise I'm mostly not a robot 🤖"

JS = """
() => {
  document.title = 'Han2.0';

  const focusInput = () => {
    const areas = document.querySelectorAll('textarea');
    if (areas.length) areas[areas.length - 1].focus();
  };
  setTimeout(focusInput, 300);

  // Re-focus the message field whenever Gradio re-enables it
  // (i.e. after the assistant finishes responding).
  const watchTextarea = (area) => {
    if (area.dataset.twinWatched) return;
    area.dataset.twinWatched = '1';
    let wasDisabled = area.disabled || area.readOnly;
    new MutationObserver(() => {
      const isDisabled = area.disabled || area.readOnly;
      if (wasDisabled && !isDisabled) area.focus();
      wasDisabled = isDisabled;
    }).observe(area, { attributes: true, attributeFilter: ['disabled', 'readonly'] });
  };

  const scan = () => document.querySelectorAll('textarea').forEach(watchTextarea);
  setTimeout(scan, 500);
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
}
"""
