/**
 * GetUHired — Frontend Application Logic
 * Handles: tab navigation, drag-drop upload, resume generation, live preview,
 *           template switching, HTML download, and showcase template selection.
 *
 * No PDF tools — pure resume portfolio generation.
 */

/* ══════════════════════════════════════════════════════════════════════════
   SAMPLE RESUME TEXT
══════════════════════════════════════════════════════════════════════════ */
const SAMPLE_RESUME = `Jane Doe
Full-Stack Developer & AI Enthusiast
jane.doe@email.com | +1 (555) 123-4567 | San Francisco, CA
github.com/janedoe | linkedin.com/in/janedoe | janedoe.dev

PROFESSIONAL SUMMARY
Passionate full-stack developer with 4+ years of experience building scalable web applications and AI-powered tools. Skilled in Python, React, and cloud infrastructure. Committed to writing clean, maintainable code and delivering impactful user experiences.

SKILLS
Python, JavaScript, TypeScript, React, Next.js, FastAPI, Node.js, PostgreSQL, MongoDB, Docker, AWS, Git, REST APIs, GraphQL, Machine Learning, Prompt Engineering

WORK EXPERIENCE
Senior Software Engineer | TechCorp Inc. | Jan 2022 – Present
- Led development of a customer analytics dashboard serving 50,000+ daily active users
- Reduced API response time by 40% through query optimization and Redis caching
- Mentored 3 junior developers and conducted weekly code reviews

Software Developer | StartupXYZ | Jun 2020 – Dec 2021
- Built core product features from scratch using React and FastAPI
- Integrated Stripe payment processing and reduced checkout drop-off by 22%
- Collaborated with product and design teams in agile sprints

PROJECTS
AI Resume Portfolio Generator
Python web application using Gemini API to convert resume text into professional HTML portfolios. Features multiple CSS themes, drag-and-drop upload, and live preview.
Tech: Python, FastAPI, Jinja2, Google Gemini API, HTML/CSS
Link: github.com/janedoe/resume-gen

Personal Finance Tracker
Full-stack finance app with real-time budget tracking, chart visualizations, and CSV export.
Tech: React, Node.js, PostgreSQL, Chart.js

EDUCATION
Bachelor of Science in Computer Science
University of California, Berkeley | 2016 – 2020
Dean's List, GPA: 3.8/4.0

ACHIEVEMENTS
- AWS Certified Solutions Architect – Associate (2023)
- Google Cloud Professional Data Engineer (2022)
- 1st Place – HackSF Hackathon 2021 (AI Track)
- Open Source contributor: 200+ GitHub stars on personal projects`;

/* ══════════════════════════════════════════════════════════════════════════
   STATE
══════════════════════════════════════════════════════════════════════════ */
let currentHtml = "";   // last generated portfolio HTML
let currentData = null; // last parsed JSON data

/* ══════════════════════════════════════════════════════════════════════════
   DOM REFS
══════════════════════════════════════════════════════════════════════════ */
const $ = id => document.getElementById(id);

const tabBtns            = document.querySelectorAll(".tab-btn");
const tabPanels          = document.querySelectorAll(".tab-panel");
const dropZone           = $("resume-drop-zone");
const fileInput          = $("resume-file-input");
const textInput          = $("resume-text-input");
const btnGenerate        = $("btn-generate-ai");
const btnClear           = $("btn-clear-text");
const btnLoadSample      = $("btn-load-sample");
const statusEl           = $("builder-status");
const templateSelect     = $("template-select");
const btnFullscreen     = $("btn-fullscreen");
const btnDownload        = $("btn-download-html");
const previewFrame       = $("portfolio-preview-frame");
const previewPlaceholder = $("preview-placeholder");
const themeToggleBtn     = $("theme-toggle-btn");
const themeIcon          = $("theme-icon");

/* ══════════════════════════════════════════════════════════════════════════
   LIGHT / DARK MODE TOGGLE
══════════════════════════════════════════════════════════════════════════ */
const themeCheckbox = document.getElementById("theme-checkbox");

function applyTheme(theme) {
  if (theme === "light") {
    document.body.setAttribute("data-theme", "light");
    if (themeCheckbox) themeCheckbox.checked = false;
  } else {
    document.body.removeAttribute("data-theme");
    if (themeCheckbox) themeCheckbox.checked = true;
  }
  localStorage.setItem("getuhired-theme", theme);
}

// Apply saved preference on load
applyTheme(localStorage.getItem("getuhired-theme") || "dark");

// Checkbox drives the toggle — label click toggles it automatically
if (themeCheckbox) {
  themeCheckbox.addEventListener("change", () => {
    applyTheme(themeCheckbox.checked ? "dark" : "light");
  });
}

/* ══════════════════════════════════════════════════════════════════════════
   TAB NAVIGATION
══════════════════════════════════════════════════════════════════════════ */
tabBtns.forEach(btn => {
  btn.addEventListener("click", () => {
    const target = btn.dataset.tab;

    tabBtns.forEach(b => { b.classList.remove("active"); b.setAttribute("aria-selected", "false"); });
    tabPanels.forEach(p => p.classList.remove("active"));

    btn.classList.add("active");
    btn.setAttribute("aria-selected", "true");
    document.getElementById(target)?.classList.add("active");
  });
});

/* ══════════════════════════════════════════════════════════════════════════
   DRAG & DROP UPLOAD
══════════════════════════════════════════════════════════════════════════ */
dropZone.addEventListener("click", () => fileInput.click());
dropZone.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") fileInput.click(); });

dropZone.addEventListener("dragover", e => {
  e.preventDefault();
  dropZone.classList.add("dragover");
});
dropZone.addEventListener("dragleave", () => dropZone.classList.remove("dragover"));
dropZone.addEventListener("drop", e => {
  e.preventDefault();
  dropZone.classList.remove("dragover");
  const file = e.dataTransfer.files[0];
  if (file) handleFileUpload(file);
});

fileInput.addEventListener("change", () => {
  if (fileInput.files[0]) handleFileUpload(fileInput.files[0]);
});

async function handleFileUpload(file) {
  const allowed = [".txt", ".docx"];
  const ext = "." + file.name.split(".").pop().toLowerCase();
  if (!allowed.includes(ext)) {
    showStatus(`Only TXT and DOCX files are supported. You uploaded: ${file.name}`, "error");
    return;
  }

  showStatus(`<span class="spinner"></span> Reading ${file.name}…`, "loading");

  try {
    const formData = new FormData();
    formData.append("file", file);

    const res = await fetch("/api/upload-resume", { method: "POST", body: formData });
    const json = await res.json();

    if (!res.ok) throw new Error(json.detail || "Upload failed.");

    // Populate textarea with extracted text
    textInput.value = json.extracted_text || "";

    // Immediately render the portfolio
    currentData = json.data;
    currentHtml = json.html;
    renderPreview(currentHtml);
    showStatus(`✅ "${file.name}" loaded and portfolio generated!`, "success");
  } catch (err) {
    showStatus(`❌ ${err.message}`, "error");
  }
}

/* ══════════════════════════════════════════════════════════════════════════
   SAMPLE RESUME
══════════════════════════════════════════════════════════════════════════ */
btnLoadSample.addEventListener("click", () => {
  textInput.value = SAMPLE_RESUME;
  showStatus("Sample resume loaded. Click Generate Portfolio to preview.", "loading");
});

/* ══════════════════════════════════════════════════════════════════════════
   CLEAR TEXT
══════════════════════════════════════════════════════════════════════════ */
btnClear.addEventListener("click", () => {
  textInput.value = "";
  hideStatus();
  resetPreview();
  currentHtml = "";
  currentData = null;
  btnDownload.disabled = true;
  fileInput.value = "";
});

/* ══════════════════════════════════════════════════════════════════════════
   GENERATE PORTFOLIO
══════════════════════════════════════════════════════════════════════════ */
btnGenerate.addEventListener("click", generatePortfolio);

async function generatePortfolio() {
  const text = textInput.value.trim();
  if (!text) {
    showStatus("⚠️ Please paste your resume text or upload a file first.", "error");
    return;
  }
  if (text.length < 50) {
    showStatus("⚠️ Resume text is too short. Please add more content.", "error");
    return;
  }

  const template = templateSelect.value;
  btnGenerate.disabled = true;
  btnGenerate.innerHTML = `<span class="spinner"></span> Generating…`;
  showStatus("Sending to Gemini AI — this may take a few seconds…", "loading");

  try {
    const res = await fetch("/api/generate-resume", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ resume_text: text, template_style: template })
    });

    const json = await res.json();
    if (!res.ok) throw new Error(json.detail || "Generation failed.");

    currentData = json.data;
    currentHtml = json.html;

    renderPreview(currentHtml);
    btnDownload.disabled = false;
    showStatus(`✅ Portfolio generated for <strong>${json.data?.name || "your profile"}</strong>! Use the template dropdown to switch themes.`, "success");

  } catch (err) {
    showStatus(`❌ Error: ${err.message}`, "error");
  } finally {
    btnGenerate.disabled = false;
    btnGenerate.innerHTML = `<i class="fas fa-bolt"></i> Generate Portfolio`;
  }
}

/* ══════════════════════════════════════════════════════════════════════════
   TEMPLATE SWITCHING
══════════════════════════════════════════════════════════════════════════ */
templateSelect.addEventListener("change", async () => {
  if (!currentData) return;

  const template = templateSelect.value;
  showStatus("Applying template…", "loading");

  try {
    const res = await fetch("/api/generate-resume", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ resume_text: textInput.value.trim(), template_style: template })
    });
    const json = await res.json();
    if (!res.ok) throw new Error(json.detail || "Template switch failed.");

    currentHtml = json.html;
    renderPreview(currentHtml);
    showStatus(`✅ Switched to <strong>${templateSelect.options[templateSelect.selectedIndex].text}</strong> theme.`, "success");
  } catch (err) {
    showStatus(`❌ ${err.message}`, "error");
  }
});

/* ══════════════════════════════════════════════════════════════════════════
   SHOWCASE — Use This Template buttons
══════════════════════════════════════════════════════════════════════════ */
document.querySelectorAll(".showcase-use-btn").forEach(btn => {
  btn.addEventListener("click", () => {
    const theme = btn.dataset.theme;

    // Switch to Builder tab
    document.getElementById("tab-btn-builder")?.click();

    // Set the dropdown
    templateSelect.value = theme;

    // If we already have data, re-render
    if (currentData) {
      templateSelect.dispatchEvent(new Event("change"));
    } else {
      showStatus(`Template set to "${templateSelect.options[templateSelect.selectedIndex].text}". Now generate your portfolio.`, "loading");
    }
  });
});

/* ══════════════════════════════════════════════════════════════════════════
   RENDER PREVIEW
══════════════════════════════════════════════════════════════════════════ */
function renderPreview(html) {
  previewPlaceholder.style.display = "none";
  previewFrame.style.display = "block";

  // Write HTML into the iframe
  previewFrame.srcdoc = html;
  btnDownload.disabled = false;
  btnFullscreen.disabled = false;
}

function resetPreview() {
  previewPlaceholder.style.display = "flex";
  previewFrame.style.display = "none";
  previewFrame.srcdoc = "";
  btnDownload.disabled = true;
  btnFullscreen.disabled = true;
}

/* ══════════════════════════════════════════════════════════════════════════
   FULL SCREEN PREVIEW
══════════════════════════════════════════════════════════════════════════ */
btnFullscreen.addEventListener("click", () => {
  if (!currentHtml) return;

  if (document.fullscreenElement || document.webkitFullscreenElement) {
    if (document.exitFullscreen) {
      document.exitFullscreen();
    } else if (document.webkitExitFullscreen) {
      document.webkitExitFullscreen();
    }
  } else {
    if (previewFrame.requestFullscreen) {
      previewFrame.requestFullscreen();
    } else if (previewFrame.webkitRequestFullscreen) {
      previewFrame.webkitRequestFullscreen();
    } else if (previewFrame.msRequestFullscreen) {
      previewFrame.msRequestFullscreen();
    }
  }
});

// Update button UI on fullscreen toggle
document.addEventListener("fullscreenchange", updateFullscreenBtn);
document.addEventListener("webkitfullscreenchange", updateFullscreenBtn);

function updateFullscreenBtn() {
  const isFull = !!(document.fullscreenElement || document.webkitFullscreenElement);
  if (isFull) {
    btnFullscreen.innerHTML = `<i class="fas fa-compress"></i> Exit Full`;
    btnFullscreen.title = "Exit Full Screen Preview";
  } else {
    btnFullscreen.innerHTML = `<i class="fas fa-expand"></i> Full Screen`;
    btnFullscreen.title = "Toggle Full Screen Preview";
  }
}

/* ══════════════════════════════════════════════════════════════════════════
   DOWNLOAD HTML
══════════════════════════════════════════════════════════════════════════ */
btnDownload.addEventListener("click", () => {
  if (!currentHtml) return;

  const name = currentData?.name?.replace(/\s+/g, "_") || "portfolio";
  const blob = new Blob([currentHtml], { type: "text/html;charset=utf-8" });
  const url = URL.createObjectURL(blob);

  const a = document.createElement("a");
  a.href = url;
  a.download = `${name}_portfolio.html`;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  URL.revokeObjectURL(url);
});

/* ══════════════════════════════════════════════════════════════════════════
   STATUS HELPERS
══════════════════════════════════════════════════════════════════════════ */
function showStatus(msg, type = "loading") {
  statusEl.innerHTML = msg;
  statusEl.className = `status-msg show ${type}`;
}

function hideStatus() {
  statusEl.className = "status-msg";
  statusEl.innerHTML = "";
}
