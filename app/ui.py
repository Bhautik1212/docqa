PAGE = """<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>DocQA</title>
  <style>
    :root {
      --ink: #17212b;
      --muted: #687680;
      --line: #dde5e8;
      --paper: #f7f9f8;
      --white: #ffffff;
      --green: #1d6b50;
      --green-dark: #15543f;
      --mint: #e7f2ed;
      --gold: #dcae56;
    }
    * { box-sizing: border-box; }
    body {
      margin: 0;
      min-height: 100vh;
      color: var(--ink);
      background:
        radial-gradient(circle at 86% 8%, rgba(220, 174, 86, .12), transparent 22rem),
        linear-gradient(135deg, #fbfcfb 0%, #edf3ef 100%);
      font-family: Georgia, 'Times New Roman', serif;
    }
    button, input, textarea { font: inherit; }
    .shell { min-height: 100vh; display: grid; grid-template-columns: 300px minmax(0, 1fr); }
    aside {
      display: flex; flex-direction: column;
      border-right: 1px solid var(--line);
      background: rgba(255,255,255,.72);
      backdrop-filter: blur(10px);
    }
    .brand { height: 82px; display: flex; align-items: center; gap: 12px; padding: 0 28px; border-bottom: 1px solid var(--line); }
    .mark { width: 38px; height: 38px; display: grid; place-items: center; border-radius: 8px; color: white; background: var(--green); font-size: 21px; }
    .brand-name { font-size: 21px; font-weight: 700; }
    .brand-sub { color: var(--muted); font-family: system-ui, sans-serif; font-size: 11px; margin-top: 2px; text-transform: uppercase; letter-spacing: .12em; }
    .side-content { padding: 24px 20px; }
    .section-label { color: var(--muted); font-family: system-ui, sans-serif; font-size: 11px; text-transform: uppercase; letter-spacing: .14em; margin: 0 8px 10px; }
    .suggestion { width: 100%; margin: 6px 0; padding: 12px 14px; text-align: left; border: 1px solid transparent; border-radius: 7px; background: transparent; color: var(--ink); cursor: pointer; line-height: 1.35; }
    .suggestion:hover { border-color: var(--line); background: var(--white); }
    .side-footer { margin-top: auto; padding: 18px 28px 24px; border-top: 1px solid var(--line); color: var(--muted); font-family: system-ui, sans-serif; font-size: 12px; }
    main { min-width: 0; display: grid; grid-template-rows: 82px minmax(0, 1fr) auto; }
    .topbar { display: flex; align-items: center; justify-content: space-between; padding: 0 42px; border-bottom: 1px solid var(--line); background: rgba(247,249,248,.78); }
    .topbar h1 { margin: 0; font-size: 16px; }
    .status { display: flex; align-items: center; gap: 8px; color: var(--muted); font-family: system-ui, sans-serif; font-size: 12px; }
    .status-dot { width: 8px; height: 8px; border-radius: 50%; background: #48a477; box-shadow: 0 0 0 3px rgba(72,164,119,.12); }
    .conversation { overflow-y: auto; padding: 36px max(42px, 8vw); }
    .welcome { max-width: 760px; margin: 8vh auto 0; }
    .eyebrow { color: var(--green); font-family: system-ui, sans-serif; font-size: 12px; text-transform: uppercase; letter-spacing: .14em; }
    .welcome h2 { max-width: 620px; margin: 12px 0 16px; font-size: clamp(34px, 4vw, 56px); line-height: 1.04; font-weight: 600; }
    .welcome p { max-width: 570px; margin: 0; color: var(--muted); font-size: 18px; line-height: 1.6; }
    .turn { max-width: 760px; margin: 0 auto 28px; }
    .question { display: flex; justify-content: flex-end; }
    .question span { max-width: 78%; padding: 12px 16px; border-radius: 8px 8px 2px 8px; background: var(--ink); color: white; line-family: system-ui, sans-serif; }
    .answer { display: grid; grid-template-columns: 34px minmax(0, 1fr); gap: 12px; margin-top: 20px; }
    .answer-mark { width: 34px; height: 34px; display: grid; place-items: center; border-radius: 50%; background: var(--mint); color: var(--green); font-size: 14px; font-weight: 700; }
    .answer-body { line-height: 1.7; }
    .answer-body p { margin: 0 0 14px; }
    .sources { display: flex; flex-wrap: wrap; gap: 8px; }
    .source { display: inline-flex; gap: 7px; align-items: center; padding: 7px 9px; border: 1px solid var(--line); border-radius: 6px; background: white; color: var(--muted); font-family: system-ui, sans-serif; font-size: 12px; }
    .source strong { color: var(--ink); font-weight: 600; }
    .composer-wrap { padding: 14px max(42px, 8vw) 24px; }
    .composer { max-width: 760px; margin: 0 auto; display: grid; grid-template-columns: minmax(0,1fr) 44px; gap: 8px; align-items: end; padding: 8px; border: 1px solid var(--line); border-radius: 9px; background: white; box-shadow: 0 12px 35px rgba(23,33,43,.08); }
    textarea { min-height: 44px; max-height: 150px; resize: none; border: 0; outline: 0; padding: 11px 12px; background: transparent; color: var(--ink); line-height: 1.4; }
    textarea::placeholder { color: #929d9e; }
    .send { width: 44px; height: 44px; border: 0; border-radius: 7px; background: var(--green); color: white; cursor: pointer; font-size: 18px; }
    .send:hover { background: var(--green-dark); }
    .send:disabled { opacity: .55; cursor: wait; }
    .error { color: #9f3e32; }
    @media (max-width: 780px) {
      .shell { grid-template-columns: 1fr; }
      aside { display: none; }
      main { grid-template-rows: 68px minmax(0,1fr) auto; }
      .topbar { height: 68px; padding: 0 20px; }
      .conversation { padding: 24px 20px; }
      .welcome { margin-top: 6vh; }
      .welcome h2 { font-size: 38px; }
      .composer-wrap { padding: 10px 12px 14px; }
      .question span { max-width: 88%; }
    }
  </style>
</head>
<body>
  <div class="shell">
    <aside>
      <div class="brand"><div class="mark">D</div><div><div class="brand-name">DocQA</div><div class="brand-sub">Document assistant</div></div></div>
      <div class="side-content">
        <p class="section-label">Try a question</p>
        <button class="suggestion" data-question="How long does standard shipping take?">Shipping timelines</button>
        <button class="suggestion" data-question="Is international shipping offered?">International delivery</button>
        <button class="suggestion" data-question="Can I get a refund after purchase?">Refund eligibility</button>
        <button class="suggestion" data-question="How long do refund payments take?">Refund processing</button>
      </div>
      <div class="side-footer">Answers are grounded in the connected documents</div>
    </aside>
    <main>
      <header class="topbar"><h1>Document question</h1><div class="status"><span class="status-dot"></span><span>Index ready</span></div></header>
      <section class="conversation" id="conversation">
        <div class="welcome" id="welcome">
          <div class="eyebrow">Document intelligence</div>
          <h2>What would you like to know?</h2>
          <p>Ask about policies, shipping, and returns. Every answer includes the document passage it came from.</p>
        </div>
      </section>
      <div class="composer-wrap">
        <form class="composer" id="form">
          <textarea id="question" rows="1" maxlength="500" placeholder="Ask a question about the documents..." aria-label="Question"></textarea>
          <button class="send" id="send" type="submit" aria-label="Send question">&#8593;</button>
        </form>
      </div>
    </main>
  </div>
  <script>
    const form = document.getElementById('form');
    const question = document.getElementById('question');
    const send = document.getElementById('send');
    const conversation = document.getElementById('conversation');

    question.addEventListener('input', () => {
      question.style.height = 'auto';
      question.style.height = Math.min(question.scrollHeight, 150) + 'px';
    });
    question.addEventListener('keydown', event => {
      if (event.key === 'Enter' && !event.shiftKey) { event.preventDefault(); form.requestSubmit(); }
    });
    document.querySelectorAll('[data-question]').forEach(button => {
      button.addEventListener('click', () => { question.value = button.dataset.question; question.focus(); form.requestSubmit(); });
    });

    function escapeHtml(value) {
      const div = document.createElement('div'); div.textContent = value; return div.innerHTML;
    }

    form.addEventListener('submit', async event => {
      event.preventDefault();
      const text = question.value.trim();
      if (text.length < 3) { question.focus(); return; }
      document.getElementById('welcome')?.remove();
      send.disabled = true;
      const turn = document.createElement('article');
      turn.className = 'turn';
      turn.innerHTML = '<div class="question"><span>' + escapeHtml(text) + '</span></div><div class="answer"><div class="answer-mark">D</div><div class="answer-body">Searching documents...</div></div>';
      conversation.appendChild(turn);
      conversation.scrollTop = conversation.scrollHeight;
      question.value = ''; question.style.height = 'auto';

      try {
        const response = await fetch('/ask', {method: 'POST', headers: {'Content-Type': 'application/json'}, body: JSON.stringify({question: text})});
        const data = await response.json();
        if (!response.ok) throw new Error(data.detail || 'Unable to answer this question');
        const sources = (data.sources || []).map(source =>
          '<span class="source"><strong>' + escapeHtml(source.source) + '</strong><span>' + Math.round(source.score * 100) + '% match</span></span>'
        ).join('');
        const formattedAnswer = escapeHtml(data.answer).split(String.fromCharCode(10)).join('<br>');
        turn.querySelector('.answer-body').innerHTML = '<p>' + formattedAnswer + '</p>' + (sources ? '<div class="sources">' + sources + '</div>' : '');
      } catch (error) {
        turn.querySelector('.answer-body').innerHTML = '<p class="error">' + escapeHtml(error.message) + '</p>';
      } finally {
        send.disabled = false; question.focus(); conversation.scrollTop = conversation.scrollHeight;
      }
    });
  </script>
</body>
</html>"""
