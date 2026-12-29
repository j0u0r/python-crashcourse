"use strict";
const $ = (selector, root = document) => root.querySelector(selector);
const main = $("#main");
const mac = /Mac|iPhone|iPad/.test(navigator.platform);
const KIND = { code: "Code", mcq: "Question", read: "Lesson" };
const COURSE_FOR = {
  "Types and text": "introduction-to-python",
  "Data structures": "introduction-to-python-for-developers",
  "Control flow": "introduction-to-python-for-developers",
  "Functions": "introduction-to-python",
  "Classes and objects": "introduction-to-oop-in-python",
  "NumPy and pandas": "intermediate-python",
};
let state;            // everything from /api/state
let steps = {};       // exercise id -> { exercise, chapter, course, index }
let leave = () => {}; // clean-up for the current page
let justDone = null;  // exercise to highlight on the snake

/* ---------- Talking to the server ---------- */
async function api(name, body = {}) {
  let response;
  try {
    response = await fetch("/api/" + name, {
      method: "POST", keepalive: name === "draft",
      headers: { "Content-Type": "application/json", "X-Coil": "1" }, body: JSON.stringify(body),
    });
  } catch {
    throw new Error("Coil is not running. Start it again in the terminal with: python app.py");
  }
  const reply = await response.json();
  if (!response.ok) throw new Error(reply.error);
  if (state && reply.progress) { state.progress = reply.progress; showStats(); }
  return reply;
}

/* ---------- Small helpers ---------- */
const escapeHtml = (text) => String(text).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const inline = (text) => text.split(/(`[^`]+`)/).map((part) =>
  part.length > 2 && part[0] === "`" && part.endsWith("`")
    ? `<code>${escapeHtml(part.slice(1, -1))}</code>`
    : escapeHtml(part).replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>")).join("");

function highlight(code) {
  const mode = CodeMirror.getMode({ indentUnit: 4 }, "python");
  const memory = CodeMirror.startState(mode);
  return code.split("\n").map((line) => {
    const stream = new CodeMirror.StringStream(line, 4);
    let html = "";
    if (!line && mode.blankLine) mode.blankLine(memory);
    while (!stream.eol()) {
      const style = mode.token(stream, memory);
      const text = escapeHtml(stream.current());
      html += style ? `<span class="${style.split(" ").map((s) => "cm-" + s).join(" ")}">${text}</span>` : text;
      stream.start = stream.pos;
    }
    return html;
  }).join("\n");
}

function markdown(text) {
  return text.split(/(```[\s\S]*?```)/).map((part) => {
    if (part.startsWith("```")) return `<pre tabindex="0"><code>${highlight(part.slice(3, -3).trim())}</code></pre>`;
    return part.split(/\n{2,}/).filter((p) => p.trim()).map((block) => {
      const lines = block.trim().split("\n");
      if (lines.every((l) => l.startsWith("- "))) return `<ul>${lines.map((l) => `<li>${inline(l.slice(2))}</li>`).join("")}</ul>`;
      return `<p>${inline(lines.join(" "))}</p>`;
    }).join("");
  }).join("");
}

const isDone = (exercise) => exercise.id in state.progress.done;
const allSteps = (course) => course.chapters.flatMap((c) => c.exercises);
const nextStep = (course) => allSteps(course).find((e) => !isDone(e));
const link = (exercise) => "#/learn/" + exercise.id;
const count = (n, word) => `${n} ${word}${n === 1 ? "" : "s"}`;

function showStats() {
  const p = state.progress;
  $("#stats").innerHTML = `<b>${p.xp.toLocaleString("en")}</b> XP${p.streak ? ` &nbsp; <b>${p.streak}</b>-day streak` : ""}`;
}

/* ---------- The snake: one body segment per exercise ---------- */
function snake(host, items, colors, rows) {
  const W = 1000, gap = 46, r = gap / 2, left = 40, right = W - 40;
  let d = `M${left} 30`;
  for (let row = 0; row < rows; row++) {
    const y = 30 + row * gap, ltr = row % 2 === 0;
    d += `H${ltr ? right : left}`;
    if (row < rows - 1) d += `A${r} ${r} 0 0 ${ltr ? 1 : 0} ${ltr ? right : left} ${y + gap}`;
  }
  const H = 60 + (rows - 1) * gap;
  host.innerHTML = `<svg class="snake" viewBox="0 0 ${W} ${H}" aria-hidden="true"><path d="${d}" fill="none"/></svg>`;
  const svg = host.firstChild, guide = svg.firstChild, step = guide.getTotalLength() / items.length;
  const at = (length) => { const p = guide.getPointAtLength(length); return `${p.x.toFixed(1)} ${p.y.toFixed(1)}`; };
  const next = items.findIndex((i) => !i.done);
  let body = "";
  items.forEach((item, n) => {
    const from = n * step + 1.5, to = (n + 1) * step - 1.5, points = [];
    for (let k = 0; k <= 30; k++) points.push(at(from + (to - from) * k / 30));
    const color = item.done ? colors[item.kind === "code" ? 0 : 1] : "#c7d2d8";
    const edge = item.done ? `<path d="M${points.join("L")}" stroke="${colors[2]}" stroke-width="26" fill="none"/>` : "";
    const shape = edge + `<path d="M${points.join("L")}" stroke="${color}" stroke-width="${item.done ? 20 : 14}" fill="none"/>`;
    body += item.href
      ? `<a href="${item.href}" tabindex="-1" class="${item.fresh ? "new" : ""}"><title>${escapeHtml(item.title)}</title>${shape}</a>` : shape;
  });
  // The head sits where the learner is now.
  const spot = Math.min((next < 0 ? items.length : next) * step + 2, guide.getTotalLength() - .1);
  const a = guide.getPointAtLength(Math.max(0, spot - 2)), b = guide.getPointAtLength(spot);
  const angle = Math.atan2(b.y - a.y, b.x - a.x) * 180 / Math.PI;
  body += `<g transform="translate(${b.x} ${b.y}) rotate(${angle})">
    <path d="M30 0h12m0 0l7-5m-7 5l7 5" stroke="#b3362f" stroke-width="2.5" fill="none"/>
    <path d="M-6-13C10-20 32-13 32 0S10 20-6 13Z" fill="${colors[2]}"/>
    <circle cx="15" cy="-7.5" r="3.6" fill="${colors[1]}"/><circle cx="15" cy="7.5" r="3.6" fill="${colors[1]}"/></g>`;
  svg.innerHTML = body;
}
const segments = (course) => allSteps(course).map((e) => ({ done: isDone(e), kind: e.kind, title: e.title, href: link(e), fresh: e.id === justDone }));
const palette = (course) => course.colors.split(" ");

/* ---------- Home ---------- */
function home() {
  const started = state.courses.filter((c) => allSteps(c).some(isDone) && nextStep(c));
  const latest = Object.keys(state.progress.done).map((id) => steps[id]?.course).filter((c) => started.includes(c)).pop();
  const course = latest || state.courses.find(nextStep);
  const step = course && nextStep(course);
  const title = !step ? "Every course is finished" : latest ? step.title : "Learn Python by writing it";
  const lead = !step ? "Take the assessment to see where you stand, or repeat any exercise."
    : latest ? `Next up in ${course.title}, ${steps[step.id].chapter.title.toLowerCase()}.`
    : "Five courses and an assessment, all running on your own computer. Every exercise you finish adds a segment to the snake.";
  main.innerHTML = `<div class="page">
    <section class="hero"><h1>${escapeHtml(title)}</h1><p class="lead">${escapeHtml(lead)}</p>
      <a class="button primary" href="${step ? link(step) : "#/assessment"}">${!step ? "Go to the assessment" : latest ? "Continue" : "Start the first lesson"}</a>
      ${step ? '<div id="big"></div>' : ""}</section>
    <section><h2>Courses</h2><ul class="courses">${state.courses.map((c) => {
      const all = allSteps(c), done = all.filter(isDone).length;
      return `<li><div><h3><a href="#/course/${c.id}">${escapeHtml(c.title)}</a></h3><p>${escapeHtml(c.blurb)}</p></div>
        <div><div class="strip" data-id="${c.id}"></div><p class="small">${done} of ${all.length} exercises done. ${escapeHtml(c.level)} level.</p></div></li>`;
    }).join("")}
      <li><div><h3><a href="#/assessment">${escapeHtml(state.assessment.title)} assessment</a></h3><p>${escapeHtml(state.assessment.blurb)}</p></div>
        <p class="small">${lastScore()}</p></li></ul></section>
    <p class="foot small">Your progress is saved in progress.json, next to app.py. <button class="link" id="reset">Reset all progress</button></p></div>`;
  if (step) snake($("#big"), segments(course), palette(course), 3);
  main.querySelectorAll(".strip").forEach((el) => {
    const c = state.courses.find((x) => x.id === el.dataset.id);
    snake(el, segments(c).map((s) => ({ ...s, href: null })), palette(c), 1);
  });
  $("#reset").onclick = async () => {
    if (!confirm("Delete all XP, saved code and assessment results? This cannot be undone.")) return;
    await api("reset"); home();
  };
}
function lastScore() {
  const last = state.progress.results.at(-1);
  if (state.progress.attempt) return "You have an unfinished attempt.";
  return last ? `Last score: ${last.score} of 200, ${last.level.toLowerCase()}.` : "Not taken yet. About 10 to 15 minutes.";
}

/* ---------- Course ---------- */
function coursePage(id) {
  const course = state.courses.find((c) => c.id === id);
  if (!course) return missing();
  const step = nextStep(course), any = allSteps(course).some(isDone);
  document.title = course.title + " | Coil";
  main.innerHTML = `<div class="page"><section class="hero"><h1>${escapeHtml(course.title)}</h1><p class="lead">${escapeHtml(course.blurb)}</p>
    ${step ? `<a class="button primary" href="${link(step)}">${any ? "Continue" : "Start course"}</a>` : '<p class="lead"><strong>Course complete.</strong> Repeat any exercise from the list.</p>'}
    <div id="big"></div><p class="small">${escapeHtml(course.snake)} colours. Each segment is an exercise, and you can click it.</p></section>
    ${course.chapters.map((c) => `<section class="chapter"><h2>${escapeHtml(c.title)}</h2><p>${escapeHtml(c.blurb)}</p>
      <ul class="steps">${c.exercises.map((e) => `<li><a href="${link(e)}"><span class="mark ${isDone(e) ? "done" : ""}" role="img" aria-label="${isDone(e) ? "Done" : "Not done"}"></span>
        <span>${escapeHtml(e.title)}</span><span class="kind">${KIND[e.kind]}, ${isDone(e) ? `${state.progress.done[e.id]} XP earned` : `${e.xp} XP`}</span></a></li>`).join("")}</ul></section>`).join("")}</div>`;
  snake($("#big"), segments(course), palette(course), 3);
  justDone = null;
}

/* ---------- Editor, shell and plots ---------- */
function deskHtml(submitLabel) {
  return `<div class="desk"><div class="tabs"><span class="file">script.py</span><button class="right" id="restore">Reset code</button></div>
    <div class="editor" id="editor"></div>
    <div class="bar"><button class="plain" id="run" title="${mac ? "Cmd" : "Ctrl"} + Enter">Run code</button>
      ${submitLabel ? `<button class="primary" id="submit" title="${mac ? "Cmd" : "Ctrl"} + Shift + Enter">${submitLabel}</button>` : ""}</div>
    <div class="panel"><div class="tabs" role="tablist"><button role="tab" id="tab-shell" aria-controls="shell" aria-selected="true">Shell</button><button role="tab" id="tab-plots" aria-controls="plots" aria-selected="false">Plots</button></div>
      <div id="shell" role="tabpanel" aria-labelledby="tab-shell" class="panel"><div class="screen" id="screen" aria-live="polite" tabindex="0"><span class="dim">Output appears here. Type below to try things out.\n</span></div>
        <form class="prompt"><label for="line">&gt;&gt;&gt;</label><input id="line" autocomplete="off" autocapitalize="off" spellcheck="false" aria-label="Python shell"></form></div>
      <div id="plots" role="tabpanel" aria-labelledby="tab-plots" class="plots" hidden><p class="small" style="color:#93a6af">Plots appear here after plt.show().</p></div></div></div>`;
}

function desk(exercise, { onSubmit, save }) {
  const screen = $("#screen"), plots = $("#plots"), line = $("#line");
  let session = exercise.id + "#" + Date.now(), busy = false, timer = null, unsaved = false;
  const past = []; let where = 0;
  const saved = save ? state.progress.drafts[exercise.id] : undefined;

  const show = (name) => ["shell", "plots"].forEach((n) => {
    $("#" + n).hidden = n !== name; $("#tab-" + n).setAttribute("aria-selected", n === name);
  });
  $("#tab-shell").onclick = () => show("shell");
  $("#tab-plots").onclick = () => show("plots");

  const print = (text, kind) => {
    if (!text) return;
    const span = document.createElement("span");
    span.className = kind || ""; span.textContent = text.endsWith("\n") ? text : text + "\n";
    screen.append(span); screen.scrollTop = screen.scrollHeight;
  };
  const display = (reply) => {
    print(reply.output); print(reply.error, "bad");
    if (reply.missing) print("Stop the app and run:  python -m pip install -r requirements.txt", "dim");
    if (reply.images?.length) {
      plots.innerHTML = reply.images.map((i, n) => `<img alt="Plot ${n + 1}" src="data:image/png;base64,${i}">`).join("");
      show("plots");
    } else show("shell");
  };
  const buttons = () => ["#run", "#submit"].map((b) => $(b)).filter(Boolean);
  async function send(kind, code) {
    if (busy) return null;
    busy = true; buttons().forEach((b) => (b.disabled = true));
    if (kind !== "shell") { session = exercise.id + "#" + Date.now(); screen.textContent = ""; }
    try {
      const reply = await api("run", { id: exercise.id, kind, code, session });
      if (screen.isConnected) display(reply);
      return reply;
    } catch (problem) { print(problem.message, "bad"); return null; }
    finally { busy = false; buttons().forEach((b) => (b.disabled = false)); }
  }

  const flush = () => {
    clearTimeout(timer);
    if (!unsaved || !save) return;
    unsaved = false;
    const code = editor.getValue(), draft = code === exercise.start ? null : code;
    if (draft === null) delete state.progress.drafts[exercise.id]; else state.progress.drafts[exercise.id] = draft;
    api("draft", { id: exercise.id, code: draft }).catch(() => {});
  };
  const run = () => { flush(); return send("run", editor.getValue()); };
  const submit = () => { if (onSubmit && !busy) { flush(); onSubmit(); } };
  const editor = CodeMirror($("#editor"), {
    value: saved ?? exercise.start ?? "", mode: "python", lineNumbers: true, indentUnit: 4, matchBrackets: true,
    autoCloseBrackets: true, styleActiveLine: true, viewportMargin: 50,
    extraKeys: {
      "Ctrl-Enter": run, "Cmd-Enter": run, "Shift-Ctrl-Enter": submit, "Shift-Cmd-Enter": submit,
      "Ctrl-/": "toggleComment", "Cmd-/": "toggleComment",
      Tab: (cm) => cm.somethingSelected() ? cm.indentSelection("add") : cm.replaceSelection("    "),
      "Shift-Tab": (cm) => cm.indentSelection("subtract"),
      Esc: () => $("#run").focus(), // so keyboard users can leave the editor
    },
  });
  editor.getInputField().setAttribute("aria-label", "Code editor. Press Escape to leave it.");
  editor.on("change", () => { unsaved = true; clearTimeout(timer); timer = setTimeout(flush, 700); });
  $("#run").onclick = run;
  if (onSubmit) $("#submit").onclick = submit;
  $("#restore").onclick = () => editor.setValue(exercise.start || ""); // Ctrl+Z brings the code back
  $(".prompt").onsubmit = async (event) => {
    event.preventDefault();
    const code = line.value;
    if (!code.trim() || busy) return;
    past.push(code); where = past.length; line.value = "";
    print(">>> " + code, "typed");
    await send("shell", code);
    line.focus();
  };
  line.onkeydown = (event) => {
    const move = { ArrowUp: -1, ArrowDown: 1 }[event.key];
    if (!move) return;
    event.preventDefault();
    where = Math.max(0, Math.min(past.length, where + move)); line.value = past[where] ?? "";
  };
  window.addEventListener("pagehide", flush);
  leave = () => { flush(); window.removeEventListener("pagehide", flush); };
  return { editor, send, code: () => editor.getValue(), busy: (on) => { busy = on; buttons().forEach((b) => (b.disabled = on)); } };
}

/* ---------- One exercise ---------- */
function exercisePage(id) {
  const step = steps[id];
  if (!step) return missing();
  const { exercise, chapter, course, index } = step, list = allSteps(course);
  const before = list[index - 1], after = list[index + 1];
  const withDesk = exercise.kind !== "mcq";
  document.title = exercise.title + " | Coil";
  const jump = (target, label) => target ? `<a href="${link(target)}">${label}</a>` : `<span aria-disabled="true">${label}</span>`;
  main.innerHTML = `<div class="work ${withDesk ? "" : "single"}"><div class="brief">
    <nav class="crumbs" aria-label="Course"><a href="#/course/${course.id}">${escapeHtml(chapter.title)}</a>${jump(before, "Previous")}<span>${index + 1} of ${list.length}</span>${jump(after, "Next")}</nav>
    <div class="brief-body"><h1>${escapeHtml(exercise.title)}</h1><div class="prose">${markdown(exercise.text)}</div>
      ${exercise.do.length ? `<h2>Your task</h2><ul class="do">${exercise.do.map((d) => `<li>${inline(d)}</li>`).join("")}</ul>` : ""}
      ${exercise.kind === "mcq" ? optionsHtml(exercise) + '<div class="actions"><button class="primary" id="answer">Submit answer</button></div>' : ""}
      ${exercise.kind === "read" ? '<div class="actions"><button class="primary" id="read">Got it, continue</button></div>' : ""}
      ${exercise.kind === "code" ? `<div class="helps">${exercise.hasHint ? '<button class="link" id="hint">Take a hint</button>' : ""}<button class="link" id="solution">Show the solution</button></div><div id="help"></div>` : ""}
      <div id="verdict" role="status"></div></div></div>${withDesk ? deskHtml(exercise.kind === "code" ? "Submit answer" : "") : ""}</div>`;

  const advance = () => { location.hash = after ? link(after) : "#/course/" + course.id; };
  const verdict = (good, message, earned) => {
    const box = $("#verdict");
    box.innerHTML = `<div class="verdict ${good ? "good" : ""}"><p><strong>${good ? "Correct." : "Not yet."}</strong> ${inline(message || "")}
      ${good ? (earned ? `You earned ${earned} XP.` : "You already have the XP for this one.") : ""}</p>${good ? `<button class="primary" id="go">${after ? "Continue" : "Finish course"}</button>` : ""}</div>`;
    if (good) { justDone = exercise.id; $("#go").onclick = advance; $("#go").focus(); }
    box.scrollIntoView({ block: "nearest" });
  };
  const oops = (problem) => { $("#verdict").innerHTML = `<div class="verdict"><p>${escapeHtml(problem.message)}</p></div>`; };

  if (withDesk) {
    const table = desk(exercise, {
      save: true,
      onSubmit: exercise.kind === "code" ? async () => {
        const reply = await table.send("check", table.code());
        if (reply && $("#verdict")) verdict(reply.passed, reply.message, reply.earned);
      } : null,
    });
    if (exercise.kind === "read") $("#read").onclick = () => api("read", { id }).then(() => { justDone = id; advance(); }, oops);
    const help = (kind, title) => async () => {
      const used = state.progress.help[id] || [];
      if (kind === "solution" && !isDone(exercise) && !used.includes("solution") && !confirm("Show the solution? You will earn 70 XP less for this exercise.")) return;
      try {
        const reply = await api("help", { id, kind });
        (state.progress.help[id] ||= []).push(kind);
        $("#help").insertAdjacentHTML("beforeend", `<div class="note"><strong>${title}</strong>${kind === "hint" ? `<p>${inline(reply.text)}</p>` : `<pre><code>${highlight(reply.text)}</code></pre>`}
          ${isDone(exercise) ? "" : `<p class="small">This exercise is now worth ${reply.worth} XP.</p>`}</div>`);
        $("#" + kind).remove();
      } catch (problem) { oops(problem); }
    };
    if ($("#hint")) $("#hint").onclick = help("hint", "Hint");
    if ($("#solution")) $("#solution").onclick = help("solution", "One solution");
  } else {
    $("#answer").onclick = async () => {
      const picked = $("input[name=choice]:checked");
      if (!picked) return verdict(false, "Pick one of the answers first.");
      try {
        const reply = await api("answer", { id, choice: +picked.value });
        verdict(reply.passed, reply.message, reply.earned);
      } catch (problem) { oops(problem); }
    };
  }
}
const optionsHtml = (question) => `<fieldset class="options"><legend>Pick one</legend>${question.options.map((o, n) =>
  `<label><input type="radio" name="choice" value="${n}"><span>${inline(o)}</span></label>`).join("")}</fieldset>`;

/* ---------- Assessment ---------- */
function assessmentPage() {
  const about = state.assessment, results = state.progress.results;
  document.title = "Assessment | Coil";
  main.innerHTML = `<div class="page"><section><h1>${escapeHtml(about.title)} assessment</h1><p class="lead">${escapeHtml(about.blurb)}</p>
    <div class="prose" style="margin-top:1.2rem;max-width:62ch"><ul><li>${about.length} questions, chosen from ${about.bank}. Some ask for an answer, others for code.</li>
      <li>There are no hints, and you see the answers at the end.</li><li>You can stop at any time and carry on later.</li></ul></div>
    <button class="primary" id="begin" style="margin-top:1.4rem">${state.progress.attempt ? "Carry on" : results.length ? "Take it again" : "Start the assessment"}</button><p id="problem" role="status"></p></section>
    ${results.length ? `<section><h2>Your results</h2><table class="skills"><tr><th scope="col">Date</th><th scope="col">Score</th><th scope="col">Level</th><th scope="col">Report</th></tr>${results.map((r, n) =>
      `<tr><td>${r.date}</td><td>${r.score} of 200</td><td>${r.level}</td><td><a href="#/assessment/${n + 1}">Open report</a></td></tr>`).reverse().join("")}</table></section>` : ""}</div>`;
  $("#begin").onclick = async () => {
    try { question(await api("assess/start")); } catch (problem) { $("#problem").textContent = problem.message; }
  };
}

function question({ question: q, number, length }) {
  leave(); leave = () => {};
  state.progress.attempt = true;
  const coding = q.kind === "code";
  main.innerHTML = `<div class="work ${coding ? "" : "single"}"><div class="brief">
    <div class="crumbs"><div class="meter" role="img" aria-label="Question ${number} of ${length}">${Array.from({ length }, (_, n) => `<i class="${n < number - 1 ? "on" : ""}"></i>`).join("")}</div><span>Question ${number} of ${length}</span><a href="#/">Stop for now</a></div>
    <div class="brief-body"><h1>${escapeHtml(q.title)}</h1><div class="prose">${markdown(q.text)}</div>
      ${q.do.length ? `<h2>Your task</h2><ul class="do">${q.do.map((d) => `<li>${inline(d)}</li>`).join("")}</ul>` : ""}${coding ? "" : optionsHtml(q)}
      <div class="actions">${coding ? "" : '<button class="primary" id="answer">Submit answer</button>'}<button class="plain" id="skip">I do not know</button></div><p id="problem" role="status"></p></div></div>${coding ? deskHtml("Submit answer") : ""}</div>`;
  let table, sent = false;
  const send = async (body) => {
    if (sent) return;
    sent = true;
    main.querySelectorAll("#answer, #skip").forEach((b) => (b.disabled = true));
    table?.busy(true);
    try {
      const reply = await api("assess/answer", { id: q.id, ...body });
      if (!$("#skip")) return; // the learner left the page meanwhile
      if (reply.result) { leave(); leave = () => {}; location.hash = "#/assessment/" + state.progress.results.length; }
      else question(reply);
    } catch (problem) {
      sent = false; table?.busy(false);
      main.querySelectorAll("#answer, #skip").forEach((b) => (b.disabled = false));
      if ($("#problem")) $("#problem").textContent = problem.message;
    }
  };
  if (coding) table = desk(q, { save: false, onSubmit: () => send({ code: table.code() }) });
  else $("#answer").onclick = () => {
    const picked = $("input[name=choice]:checked");
    if (picked) send({ choice: +picked.value }); else $("#problem").textContent = "Pick one of the answers first.";
  };
  $("#skip").onclick = () => send({ skip: true });
  main.focus();
}

function reportPage(number) {
  const r = state.progress.results[number - 1];
  if (!r) return missing();
  document.title = "Assessment report | Coil";
  const rows = Object.entries(r.skills).sort((a, b) => a[1].right / a[1].total - b[1].right / b[1].total);
  const quiet = (text) => text ? `<p>${inline(text)}</p>` : "";
  main.innerHTML = `<div class="page"><section><h1>${escapeHtml(r.level)}</h1><p class="score" style="margin-top:1rem">${r.score}<span style="font-size:1.4rem;letter-spacing:0"> of 200</span></p>
    <div id="big" style="margin-top:1rem"></div><p class="lead">You answered ${r.right} of ${r.total} questions correctly. Harder questions count for more, so two people with the same number of correct answers can have different scores.</p></section>
    <section><h2>What to work on</h2><table class="skills"><tr><th scope="col">Skill</th><th scope="col">Correct</th><th scope="col">Next step</th></tr>${rows.map(([name, s]) => {
      const course = state.courses.find((c) => c.id === COURSE_FOR[name]);
      return `<tr><td>${escapeHtml(name)}</td><td>${s.right} of ${s.total}</td><td>${s.right === s.total ? "Nothing missed here." : course ? `<a href="#/course/${course.id}">${escapeHtml(course.title)}</a>` : ""}</td></tr>`;
    }).join("")}</table></section>
    <section><h2>Your answers</h2>${r.review.map((a) => `<details><summary>${escapeHtml(a.title)}: <span class="${a.right ? "good" : "bad"}">${a.right ? "correct" : a.given === "Skipped" ? "skipped" : "wrong"}</span></summary>
      <div class="prose">${markdown(a.text)}${a.do.map(quiet).join("")}</div>
      ${a.right || a.given === "Skipped" ? "" : a.kind === "mcq" ? `<p>You answered ${inline(a.given)}</p>` : `<p>Your code</p><pre><code>${highlight(a.given)}</code></pre>`}
      ${a.kind === "mcq" ? `<p><strong>Answer:</strong> ${inline(a.best)}</p>${quiet(a.why)}` : `<p><strong>One solution</strong></p><pre><code>${highlight(a.best)}</code></pre>`}</details>`).join("")}</section>
    <p class="foot"><a class="button plain" href="#/assessment">Back to the assessment</a></p></div>`;
  snake($("#big"), Array.from({ length: 20 }, (_, n) => ({ done: n < Math.round(r.score / 10), kind: n % 2 ? "read" : "code" })), ["#d6453d", "#f4c542", "#20313c"], 1);
}

const missing = () => { main.innerHTML = '<div class="page"><h1>There is nothing at this address</h1><a class="button primary" style="margin-top:1rem" href="#/">Go to courses</a></div>'; };

/* ---------- Start and navigation ---------- */
function route() {
  leave(); leave = () => {};
  document.title = "Coil";
  const [, page, ...rest] = location.hash.split("/");
  document.querySelectorAll("#top nav a").forEach((a) => {
    const here = (page === "assessment") === (a.getAttribute("href") === "#/assessment");
    if (here) a.setAttribute("aria-current", "true"); else a.removeAttribute("aria-current");
  });
  if (!page) home();
  else if (page === "course") coursePage(rest[0]);
  else if (page === "learn") exercisePage(rest.join("/"));
  else if (page === "assessment") rest[0] ? reportPage(+rest[0]) : assessmentPage();
  else missing();
  window.scrollTo(0, 0);
  main.focus({ preventScroll: true });
}

(async () => {
  try { state = await api("state"); }
  catch (problem) { main.innerHTML = `<p class="page">${escapeHtml(problem.message)}</p>`; return; }
  for (const course of state.courses) {
    let index = 0;
    for (const chapter of course.chapters) for (const exercise of chapter.exercises) steps[exercise.id] = { exercise, chapter, course, index: index++ };
  }
  showStats();
  window.addEventListener("hashchange", route);
  route();
})();
