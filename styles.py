"""Styling constants for the digital twin Gradio app."""

LAVENDER = "#8976c7"
BLUE = "#5677d8"
PURPLE = "#927bc9"

EXAMPLES = [
    "Tell me about your background and experience.",
    "What are your strongest technical skills?",
    "How can I get in touch with you?",
]

CSS = """
:root {
  color-scheme: light;
  --twin-bg: #f5f7ff;
  --twin-surface: rgba(255, 255, 255, 0.88);
  --twin-surface-solid: #ffffff;
  --twin-surface-soft: #eef2ff;
  --twin-border: #e0e6f5;
  --twin-border-strong: #cbd5ed;
  --twin-text: #28334f;
  --twin-muted: #727d9b;
  --twin-blue: #5677d8;
  --twin-blue-deep: #3e5db8;
  --twin-lavender: #8976c7;
  --twin-focus: rgba(86, 119, 216, 0.24);
  --twin-shadow: 0 24px 70px rgba(66, 82, 137, 0.12);
}

body.dark {
  color-scheme: dark;
  --twin-bg: #11182a;
  --twin-surface: rgba(27, 37, 61, 0.9);
  --twin-surface-solid: #1b253d;
  --twin-surface-soft: #222f4d;
  --twin-border: #344363;
  --twin-border-strong: #4a5d84;
  --twin-text: #edf1ff;
  --twin-muted: #a7b2d0;
  --twin-blue: #8ca8ff;
  --twin-blue-deep: #6d8bed;
  --twin-lavender: #c1a8f4;
  --twin-focus: rgba(140, 168, 255, 0.28);
  --twin-shadow: 0 24px 70px rgba(0, 0, 0, 0.28);
}

html, body, gradio-app {
  background: var(--twin-bg) !important;
}

footer, .built-with, .show-api, .api-docs {
  display: none !important;
}

.gradio-container {
  position: relative;
  isolation: isolate;
  width: 100% !important;
  max-width: 1040px !important;
  min-width: 0 !important;
  margin: 0 auto !important;
  padding: 40px 24px 56px !important;
  color: var(--twin-text) !important;
  font-family: 'Inter', 'Avenir Next', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif !important;
  background-color: var(--twin-bg) !important;
  background-image:
    radial-gradient(ellipse at 2% 5%, rgba(128, 154, 235, 0.15), transparent 34%),
    radial-gradient(ellipse at 98% 90%, rgba(171, 146, 221, 0.14), transparent 36%),
    url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 96 96'%3E%3Cg fill='none' stroke='%237d91c4' stroke-opacity='.035' stroke-width='1'%3E%3Cpath d='M48 4 59 37 92 48 59 59 48 92 37 59 4 48 37 37Z'/%3E%3Cpath d='M0 0 48 48 96 0M0 96 48 48 96 96M48 0V48H0M96 48H48V96'/%3E%3C/g%3E%3C/svg%3E");
  background-repeat: no-repeat, no-repeat, repeat;
  background-position: top left, bottom right, 0 0;
  background-size: 560px 560px, 640px 640px, 210px 210px;
}

.gradio-container .main,
.gradio-container .contain,
.gradio-container .wrap {
  width: 100% !important;
  max-width: 100% !important;
  min-width: 0 !important;
}

.gradio-container .main {
  padding: 16px 0 !important;
}

.gradio-container * {
  min-width: 0;
}

.gradio-container h1 {
  margin: 8px 0 10px !important;
  color: var(--twin-text) !important;
  font-size: clamp(30px, 4vw, 42px) !important;
  font-weight: 650 !important;
  letter-spacing: -0.045em !important;
  line-height: 1.12 !important;
  text-align: center !important;
}

.gradio-container h1::before {
  display: block;
  width: 12px;
  height: 12px;
  margin: 0 auto 16px;
  border: 2px solid var(--twin-lavender);
  border-radius: 4px 4px 4px 1px;
  background: var(--twin-blue);
  content: "";
  transform: rotate(45deg);
}

.gradio-container h1 + p,
.gradio-container h1 + .prose,
.gradio-container .description {
  max-width: 620px !important;
  margin: 0 auto 28px !important;
  color: var(--twin-muted) !important;
  font-size: 15px !important;
  line-height: 1.7 !important;
  text-align: center !important;
}

.gradio-container [data-testid="markdown-wrapper"] p {
  max-width: 620px !important;
  margin: 0 auto 28px !important;
  color: var(--twin-muted) !important;
  font-size: 15px !important;
  line-height: 1.7 !important;
  text-align: center !important;
}

.block, .form {
  background: transparent !important;
  box-shadow: none !important;
}

.chatbot.block > .block-label,
.chatbot.block > label,
.chatbot.block .label-wrap,
.chatbot.block .block-label,
.chatbot.block > .label-container {
  display: none !important;
}

.chatbot.block,
[role="log"][aria-label="chatbot conversation"] {
  box-sizing: border-box !important;
  height: 500px !important;
  min-height: 500px !important;
  overflow-x: hidden !important;
  overflow-y: auto !important;
  border: 1px solid var(--twin-border) !important;
  border-radius: 28px !important;
  background: var(--twin-surface) !important;
  box-shadow: var(--twin-shadow) !important;
  backdrop-filter: blur(18px);
}

.gradio-container .block.flex.auto-margin:has(> .wrapper > [role="log"][aria-label="chatbot conversation"]) {
  height: 500px !important;
  min-height: 500px !important;
  overflow: visible !important;
}

.gradio-container .wrapper:has(> [role="log"][aria-label="chatbot conversation"]) {
  height: 500px !important;
  min-height: 500px !important;
}

.chatbot.block { padding: 20px !important; }

[role="log"] .placeholder,
[role="log"] .placeholder * {
  color: var(--twin-muted) !important;
}

.message-row,
.message-row > div,
.message-row .role,
.message-wrap,
.bubble-wrap {
  border: 0 !important;
  background: transparent !important;
  box-shadow: none !important;
}

.message-row > .role > .message,
.message-row > .message-bubble,
.message-row > .bubble {
  box-sizing: border-box !important;
  max-width: min(78%, 680px) !important;
  padding: 13px 17px !important;
  border: 1px solid var(--twin-border) !important;
  border-radius: 22px 22px 22px 7px !important;
  background: var(--twin-surface-soft) !important;
  color: var(--twin-text) !important;
  box-shadow: 0 5px 16px rgba(50, 67, 117, 0.06) !important;
  font-size: 15px !important;
  line-height: 1.65 !important;
}

.message-row > .role > .message > .message {
  box-sizing: border-box !important;
  width: 100% !important;
  max-width: 100% !important;
  padding: 0 !important;
  border: 0 !important;
  border-radius: 0 !important;
  background: transparent !important;
  box-shadow: none !important;
}

.message-row.user-row > .role > .message,
.message-row.user-row > .message-bubble,
.message-row.user-row > .bubble,
.message-row[data-role="user"] > .message {
  border-color: transparent !important;
  border-radius: 22px 22px 7px 22px !important;
  background: linear-gradient(135deg, var(--twin-blue), var(--twin-blue-deep)) !important;
  color: #ffffff !important;
}

.message-row .prose {
  color: inherit !important;
  font-size: 15px !important;
  line-height: 1.65 !important;
}

.message-row .message p,
.message-row .message-bubble p,
.message-row .bubble p,
.message-row .prose p {
  margin: 0 0 9px !important;
  color: inherit !important;
  font-size: inherit !important;
  line-height: inherit !important;
}

.message-row .message p:last-child,
.message-row .message-bubble p:last-child,
.message-row .bubble p:last-child,
.message-row .prose p:last-child {
  margin-bottom: 0 !important;
}

.message-row .message a,
.message-row .message-bubble a,
.message-row .bubble a {
  color: var(--twin-blue-deep) !important;
  text-decoration: underline;
  text-underline-offset: 3px;
}

body.dark .message-row .message a,
body.dark .message-row .message-bubble a,
body.dark .message-row .bubble a {
  color: var(--twin-lavender) !important;
}

.input-row,
.gr-input-row,
.chat-input-row,
form[class*="input"] {
  align-items: stretch !important;
}

.gradio-container .styler:has(textarea) {
  background: transparent !important;
}

.gradio-container .row:has(textarea) {
  gap: 10px !important;
  padding: 8px !important;
  border: 1px solid var(--twin-border) !important;
  border-radius: 22px !important;
  background: var(--twin-surface) !important;
  box-shadow: 0 10px 28px rgba(50, 67, 117, 0.08) !important;
}

.gradio-container .row:has(textarea) textarea {
  border-color: transparent !important;
  background: transparent !important;
  box-shadow: none !important;
}

.gr-group:has(textarea) {
  border-color: transparent !important;
  background: transparent !important;
}

.gr-group:has(textarea) .block.padded {
  padding: 0 !important;
  background: transparent !important;
}

.input-container {
  align-items: center !important;
  gap: 8px !important;
}

.input-container textarea {
  min-width: 0 !important;
  flex: 1 1 0% !important;
  border-color: transparent !important;
  border-radius: 12px !important;
  background: transparent !important;
  box-shadow: none !important;
}

.input-container textarea:focus {
  border-color: var(--twin-blue) !important;
  box-shadow: inset 0 0 0 1px var(--twin-blue) !important;
}

.input-container:focus-within textarea {
  border-color: var(--twin-blue) !important;
  box-shadow: inset 0 0 0 1px var(--twin-blue) !important;
}

.input-container .submit-button {
  flex: 0 0 auto !important;
  margin: 0 !important;
}

textarea, input[type="text"] {
  min-height: 54px !important;
  padding: 14px 18px !important;
  border: 1px solid var(--twin-border) !important;
  border-radius: 17px !important;
  outline: none !important;
  background: var(--twin-surface-solid) !important;
  color: var(--twin-text) !important;
  font-family: inherit !important;
  font-size: 15px !important;
  line-height: 1.5 !important;
  box-shadow: 0 5px 18px rgba(50, 67, 117, 0.06) !important;
  transition: border-color 160ms ease, box-shadow 160ms ease;
}

textarea:focus, input[type="text"]:focus {
  border-color: var(--twin-blue) !important;
  box-shadow: 0 0 0 4px var(--twin-focus) !important;
}

textarea::placeholder, input::placeholder {
  color: var(--twin-muted) !important;
}

button {
  min-height: 52px !important;
  align-self: stretch !important;
  justify-content: center !important;
  padding: 0 20px !important;
  border: 1px solid var(--twin-border) !important;
  border-radius: 16px !important;
  background: var(--twin-surface-solid) !important;
  color: var(--twin-text) !important;
  font-family: inherit !important;
  font-size: 14px !important;
  font-weight: 600 !important;
  letter-spacing: 0 !important;
  text-transform: none !important;
  cursor: pointer;
  transition: transform 160ms ease, border-color 160ms ease, box-shadow 160ms ease, background 160ms ease;
}

button:hover {
  transform: translateY(-1px);
  border-color: var(--twin-blue) !important;
  box-shadow: 0 8px 20px rgba(70, 95, 170, 0.12);
}

button.primary,
button[variant="primary"],
button.submit,
button.submit-button,
.submit-button,
button.lg.primary {
  border-color: var(--twin-blue) !important;
  background: var(--twin-blue) !important;
  color: #ffffff !important;
  font-weight: 650 !important;
}

button.primary:hover,
button.submit:hover,
button.submit-button:hover,
.submit-button:hover,
button.lg.primary:hover {
  border-color: var(--twin-blue-deep) !important;
  background: var(--twin-blue-deep) !important;
}

button.submit svg,
button.submit-button svg,
.submit-button svg,
button.primary svg,
button[variant="primary"] svg {
  width: 18px !important;
  height: 18px !important;
  margin: 0 auto !important;
  color: currentColor !important;
  fill: currentColor !important;
  stroke: currentColor !important;
}

.examples, .examples-holder, [data-testid="examples"] {
  display: grid !important;
  grid-template-columns: repeat(auto-fit, minmax(min(100%, 250px), 1fr));
  gap: 14px !important;
  margin: auto 0 !important;
  padding: 0 !important;
  background: transparent !important;
}

.examples table, .examples-table {
  border: 0 !important;
  background: transparent !important;
}

.examples button,
.example,
.examples td button,
[data-testid="examples"] button {
  min-height: 44px !important;
  align-self: auto !important;
  padding: 10px 15px !important;
  border: 1px solid var(--twin-border) !important;
  border-radius: 15px !important;
  background: var(--twin-surface) !important;
  color: var(--twin-muted) !important;
  font-family: inherit !important;
  font-size: 13px !important;
  font-weight: 500 !important;
  letter-spacing: 0 !important;
  text-align: left !important;
  text-transform: none !important;
  box-shadow: none !important;
}

.examples button:hover,
.example:hover,
[data-testid="examples"] button:hover {
  border-color: var(--twin-lavender) !important;
  background: var(--twin-surface-solid) !important;
  color: var(--twin-blue-deep) !important;
}

.icon-button, .chatbot.block .icon-button {
  min-height: 0 !important;
  align-self: auto !important;
  padding: 5px !important;
  border: 0 !important;
  background: transparent !important;
  color: var(--twin-muted) !important;
  box-shadow: none !important;
}

.icon-button:hover, .chatbot.block .icon-button:hover {
  color: var(--twin-blue) !important;
  box-shadow: none !important;
  transform: none;
}

::-webkit-scrollbar { width: 10px; height: 10px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb {
  border: 3px solid transparent;
  border-radius: 99px;
  background: var(--twin-border-strong);
  background-clip: padding-box;
}
::-webkit-scrollbar-thumb:hover { background-color: var(--twin-lavender); }

::selection {
  background: rgba(137, 118, 199, 0.25);
  color: var(--twin-text);
}

@media (max-width: 640px) {
  .gradio-container { padding: 30px 14px 42px !important; }
  .gradio-container h1 { font-size: 30px !important; }
  .gradio-container h1 + p,
  .gradio-container h1 + .prose,
  .gradio-container .description { font-size: 14px !important; }
  .chatbot.block,
  [role="log"][aria-label="chatbot conversation"] {
    height: 440px !important;
    min-height: 440px !important;
    border-radius: 22px !important;
  }
  .block.flex.auto-margin:has(> .wrapper > [role="log"][aria-label="chatbot conversation"]),
  .wrapper:has(> [role="log"][aria-label="chatbot conversation"]) {
    height: 440px !important;
    min-height: 440px !important;
  }
  .message-row > .role > .message,
  .message-row > .message-bubble,
  .message-row > .bubble { max-width: 90% !important; padding: 11px 14px !important; }
  button { padding: 0 15px !important; }
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    scroll-behavior: auto !important;
    transition-duration: 0.01ms !important;
  }
}
"""

JS = """
() => {
  document.title = "Shrouk's Digital Twin";

  const focusInput = () => {
    const areas = document.querySelectorAll('textarea');
    if (areas.length) areas[areas.length - 1].focus({ preventScroll: true });
  };
  setTimeout(focusInput, 300);

  const watchTextarea = (area) => {
    if (area.dataset.twinWatched) return;
    area.dataset.twinWatched = '1';
    let wasDisabled = area.disabled || area.readOnly;
    new MutationObserver(() => {
      const isDisabled = area.disabled || area.readOnly;
      if (wasDisabled && !isDisabled) area.focus({ preventScroll: true });
      wasDisabled = isDisabled;
    }).observe(area, { attributes: true, attributeFilter: ['disabled', 'readonly'] });
  };

  const scan = () => document.querySelectorAll('textarea').forEach(watchTextarea);
  setTimeout(scan, 500);
  new MutationObserver(scan).observe(document.body, { childList: true, subtree: true });
}
"""
