import html
import random
import re
import streamlit as st
from data import BAB, TEORI_BAB, EXP, BAHAN, KUIS, BANK_SOAL, KUIS_ARSIP

st.set_page_config(page_title="ChemBio Guide", page_icon="🧪", layout="wide")


# ==============================================================================
# CUSTOM CSS DESIGN SYSTEM (ChemBio Guide — #123c5a & #1c7c78)
# ==============================================================================

CUSTOM_CSS = """
<style>
:root {
  --cb-navy: #123c5a;
  --cb-navy-dark: #0d2b42;
  --cb-teal: #1c7c78;
  --cb-teal-hover: #156360;
  --cb-teal-soft: #e8f5f4;
  --cb-teal-border: #bfe0dd;
  --cb-bg: #f4f7fa;
  --cb-surface: #ffffff;
  --cb-surface-alt: #f8fafc;
  --cb-border: #dbe4ec;
  --cb-text: #162635;
  --cb-muted: #53687a;
  --cb-ok: #157f54;
  --cb-ok-bg: #eaf7f1;
  --cb-ok-border: #b6e3cd;
  --cb-warn: #a65f08;
  --cb-warn-bg: #fff7e8;
  --cb-warn-border: #f3d299;
  --cb-err: #bf342b;
  --cb-err-bg: #fef0ef;
  --cb-err-border: #f4c2be;
  --cb-radius: 14px;
  --cb-radius-sm: 10px;
  --cb-shadow: 0 2px 12px rgba(18, 60, 90, 0.06);
  --cb-shadow-md: 0 6px 22px rgba(18, 60, 90, 0.10);
}

/* Base app canvas & typography */
html, body, [data-testid="stAppViewContainer"] {
  background-color: var(--cb-bg);
  color: var(--cb-text);
  font-family: "Inter", "Segoe UI", system-ui, -apple-system, sans-serif;
}
[data-testid="stHeader"] {
  background: rgba(244, 247, 250, 0.85);
  backdrop-filter: blur(8px);
}
[data-testid="stMainBlockContainer"] {
  max-width: 1180px;
  padding-top: 1.4rem;
  padding-bottom: 3rem;
}

/* Custom Sidebar */
section[data-testid="stSidebar"] {
  background: linear-gradient(180deg, var(--cb-navy-dark) 0%, var(--cb-navy) 100%);
  border-right: 1px solid rgba(255, 255, 255, 0.08);
}
section[data-testid="stSidebar"] * {
  color: #e9f2f7;
}
section[data-testid="stSidebar"] .stButton > button {
  justify-content: flex-start;
  text-align: left;
  border-radius: 10px;
  padding: 0.56rem 0.9rem;
  font-weight: 500;
  font-size: 0.92rem;
  transition: all 0.18s ease;
}
section[data-testid="stSidebar"] .stButton > button[kind="secondary"] {
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.10);
  color: #e6f0f6;
}
section[data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {
  background: rgba(255, 255, 255, 0.14);
  border-color: rgba(255, 255, 255, 0.24);
  color: #ffffff;
  transform: translateX(2px);
}
section[data-testid="stSidebar"] .stButton > button[kind="primary"] {
  background: var(--cb-teal);
  border: 1px solid #2aa19c;
  color: #ffffff;
  font-weight: 600;
  box-shadow: 0 3px 10px rgba(0, 0, 0, 0.18);
}
section[data-testid="stSidebar"] .stButton > button[kind="primary"]:hover {
  background: #22928d;
}

.cb-brand {
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.14);
  border-radius: 14px;
  padding: 1rem 1rem 0.9rem;
  margin-bottom: 1rem;
}
.cb-brand-title {
  font-size: 1.2rem;
  font-weight: 700;
  color: #ffffff !important;
  letter-spacing: -0.01em;
  margin: 0;
}
.cb-brand-sub {
  font-size: 0.78rem;
  color: #b7d5e2 !important;
  margin-top: 0.22rem;
  line-height: 1.35;
}
.cb-side-label {
  font-size: 0.72rem;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  color: #96bacb !important;
  font-weight: 700;
  margin: 0.7rem 0 0.45rem 0.2rem;
}
.cb-side-stat {
  margin-top: 1.1rem;
  background: rgba(255, 255, 255, 0.07);
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 12px;
  padding: 0.85rem 0.95rem;
  font-size: 0.82rem;
  line-height: 1.65;
}
.cb-side-stat-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 0.15rem 0;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}
.cb-side-stat-row:last-child { border-bottom: none; }
.cb-side-stat strong { color: #ffffff !important; }

/* Main area buttons & interactive widgets */
[data-testid="stMainBlockContainer"] .stButton > button,
[data-testid="stMainBlockContainer"] .stDownloadButton > button {
  border-radius: 10px;
  font-weight: 600;
  font-size: 0.88rem;
  padding: 0.48rem 0.95rem;
  transition: all 0.16s ease;
}
[data-testid="stMainBlockContainer"] .stButton > button[kind="primary"] {
  background: linear-gradient(135deg, var(--cb-navy), var(--cb-teal));
  border: 1px solid var(--cb-teal);
  color: #ffffff;
  box-shadow: 0 2px 8px rgba(28, 124, 120, 0.22);
}
[data-testid="stMainBlockContainer"] .stButton > button[kind="primary"]:hover {
  filter: brightness(1.06);
  transform: translateY(-1px);
}
[data-testid="stMainBlockContainer"] .stButton > button[kind="secondary"],
[data-testid="stMainBlockContainer"] .stDownloadButton > button {
  background: var(--cb-surface);
  border: 1px solid var(--cb-border);
  color: var(--cb-navy);
}
[data-testid="stMainBlockContainer"] .stButton > button[kind="secondary"]:hover,
[data-testid="stMainBlockContainer"] .stDownloadButton > button:hover {
  border-color: var(--cb-teal);
  background: var(--cb-teal-soft);
  color: var(--cb-navy-dark);
}
.stRadio > div[role="radiogroup"] {
  gap: 0.45rem;
}
.stRadio > div[role="radiogroup"] > label {
  background: var(--cb-surface);
  border: 1px solid var(--cb-border);
  border-radius: 10px;
  padding: 0.65rem 0.9rem;
  transition: border-color 0.15s ease, background-color 0.15s ease;
  width: 100%;
}
.stRadio > div[role="radiogroup"] > label:hover {
  border-color: var(--cb-teal);
  background: var(--cb-teal-soft);
}

/* Hero & Page Header */
.cb-hero {
  background: linear-gradient(125deg, var(--cb-navy) 0%, #175c6e 55%, var(--cb-teal) 100%);
  color: #ffffff;
  border-radius: 18px;
  padding: 2rem 2.2rem;
  margin-bottom: 1.25rem;
  box-shadow: var(--cb-shadow-md);
}
.cb-hero h1 {
  margin: 0.35rem 0 0.45rem;
  font-size: 2rem;
  font-weight: 800;
  letter-spacing: -0.02em;
  color: #ffffff;
}
.cb-hero p {
  margin: 0;
  color: rgba(255, 255, 255, 0.9);
  font-size: 0.98rem;
  line-height: 1.55;
  max-width: 720px;
}
.cb-eyebrow {
  display: inline-block;
  font-size: 0.74rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.08em;
  padding: 0.25rem 0.65rem;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.16);
  color: #ffffff;
}

.cb-page-head {
  background: var(--cb-surface);
  border: 1px solid var(--cb-border);
  border-left: 5px solid var(--cb-teal);
  border-radius: var(--cb-radius);
  padding: 1.15rem 1.4rem;
  margin-bottom: 1.1rem;
  box-shadow: var(--cb-shadow);
}
.cb-page-head h2 {
  margin: 0;
  font-size: 1.45rem;
  font-weight: 800;
  color: var(--cb-navy);
  letter-spacing: -0.015em;
}
.cb-page-head p {
  margin: 0.25rem 0 0;
  font-size: 0.9rem;
  color: var(--cb-muted);
  line-height: 1.5;
}

/* Grids (Responsive Desktop -> Tablet -> Mobile) */
.cb-grid-2 {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 1rem;
  margin-bottom: 1rem;
  align-items: stretch;
}
.cb-grid-3 {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1rem;
  margin-bottom: 1rem;
  align-items: stretch;
}
.cb-grid-4 {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 0.9rem;
  margin-bottom: 1rem;
  align-items: stretch;
}
.cb-grid-2 > .cb-card, .cb-grid-3 > .cb-card {
  margin-bottom: 0;
  height: 100%;
  display: flex;
  flex-direction: column;
}
@media (max-width: 960px) {
  .cb-grid-4 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .cb-grid-3 { grid-template-columns: repeat(2, minmax(0, 1fr)); }
}
@media (max-width: 640px) {
  .cb-grid-4, .cb-grid-3, .cb-grid-2 { grid-template-columns: 1fr; }
  .cb-hero { padding: 1.4rem 1.3rem; }
  .cb-hero h1 { font-size: 1.55rem; }
}

/* Cards & Stats */
.cb-card {
  background: var(--cb-surface);
  border: 1px solid var(--cb-border);
  border-radius: var(--cb-radius);
  padding: 1.2rem 1.35rem;
  margin-bottom: 1rem;
  box-shadow: var(--cb-shadow);
  transition: border-color 0.18s ease, box-shadow 0.18s ease;
}
.cb-card-interactive:hover {
  border-color: var(--cb-teal-border);
  box-shadow: var(--cb-shadow-md);
}
.cb-card-title {
  margin: 0 0 0.55rem;
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--cb-navy);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
}
.cb-card p {
  margin: 0 0 0.55rem;
  font-size: 0.94rem;
  line-height: 1.65;
  color: var(--cb-text);
}
.cb-card p:last-child { margin-bottom: 0; }
.cb-muted { color: var(--cb-muted); font-size: 0.87rem; }

.cb-stat {
  background: var(--cb-surface);
  border: 1px solid var(--cb-border);
  border-top: 3px solid var(--cb-teal);
  border-radius: var(--cb-radius);
  padding: 1rem 1.15rem;
  box-shadow: var(--cb-shadow);
}
.cb-stat-label {
  font-size: 0.78rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.04em;
  color: var(--cb-muted);
}
.cb-stat-val {
  font-size: 1.75rem;
  font-weight: 800;
  color: var(--cb-navy);
  line-height: 1.2;
  margin: 0.25rem 0 0.15rem;
}
.cb-stat-sub {
  font-size: 0.8rem;
  color: var(--cb-muted);
}

/* Badges & Pills */
.cb-badge {
  display: inline-block;
  font-size: 0.74rem;
  font-weight: 700;
  padding: 0.2rem 0.6rem;
  border-radius: 999px;
  line-height: 1.3;
  vertical-align: middle;
  white-space: nowrap;
  flex-shrink: 0;
}
.cb-badge-teal { background: var(--cb-teal-soft); color: var(--cb-teal); border: 1px solid var(--cb-teal-border); }
.cb-badge-navy { background: #e8eff5; color: var(--cb-navy); border: 1px solid #c5d5e3; }
.cb-badge-ok { background: var(--cb-ok-bg); color: var(--cb-ok); border: 1px solid var(--cb-ok-border); }
.cb-badge-warn { background: var(--cb-warn-bg); color: var(--cb-warn); border: 1px solid var(--cb-warn-border); }
.cb-badge-err { background: var(--cb-err-bg); color: var(--cb-err); border: 1px solid var(--cb-err-border); }

/* Banners & Alerts */
.cb-exp-banner {
  background: linear-gradient(90deg, #edf6f6 0%, #ffffff 100%);
  border: 1px solid var(--cb-teal-border);
  border-radius: var(--cb-radius);
  padding: 0.95rem 1.25rem;
  margin: 0.6rem 0 1rem;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 0.6rem;
}
.cb-exp-banner h3 {
  margin: 0;
  font-size: 1.15rem;
  font-weight: 800;
  color: var(--cb-navy);
}
.cb-alert {
  border-radius: var(--cb-radius-sm);
  padding: 0.85rem 1.05rem;
  margin: 0.55rem 0 0.95rem;
  font-size: 0.9rem;
  line-height: 1.55;
  border: 1px solid transparent;
}
.cb-alert-info { background: #edf5fb; border-color: #c2dcf0; color: #164466; }
.cb-alert-warn { background: var(--cb-warn-bg); border-color: var(--cb-warn-border); color: #7c4706; }
.cb-alert-ok { background: var(--cb-ok-bg); border-color: var(--cb-ok-border); color: #0f5f3e; }
.cb-alert-err { background: var(--cb-err-bg); border-color: var(--cb-err-border); color: #91231c; }

/* Progress Bar */
.cb-progress-wrap {
  margin: auto 0 0.2rem;
  padding-top: 0.45rem;
}
.cb-progress-meta {
  display: flex;
  justify-content: space-between;
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--cb-muted);
  margin-bottom: 0.3rem;
}
.cb-progress {
  width: 100%;
  height: 9px;
  background: #e4edf2;
  border-radius: 999px;
  overflow: hidden;
}
.cb-progress-bar {
  height: 100%;
  background: linear-gradient(90deg, var(--cb-navy), var(--cb-teal));
  border-radius: 999px;
  transition: width 0.25s ease;
}

/* Lists, Procedures & Reactions */
.cb-bullet-list {
  margin: 0.3rem 0 0;
  padding-left: 1.2rem;
  font-size: 0.92rem;
  line-height: 1.65;
  color: var(--cb-text);
}
.cb-bullet-list li { margin-bottom: 0.25rem; }

.cb-step-list {
  list-style: none;
  margin: 0.4rem 0 0;
  padding: 0;
  counter-reset: cbstep;
}
.cb-step-list li {
  counter-increment: cbstep;
  position: relative;
  padding: 0.65rem 0.85rem 0.65rem 2.8rem;
  margin-bottom: 0.55rem;
  background: var(--cb-surface-alt);
  border: 1px solid var(--cb-border);
  border-radius: 10px;
  font-size: 0.93rem;
  line-height: 1.6;
}
.cb-step-list li::before {
  content: counter(cbstep);
  position: absolute;
  left: 0.75rem;
  top: 0.62rem;
  width: 1.55rem;
  height: 1.55rem;
  border-radius: 50%;
  background: var(--cb-navy);
  color: #ffffff;
  font-size: 0.78rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
}

.cb-rxn-box {
  background: #f1f6f9;
  border: 1px solid #cbdbe6;
  border-left: 4px solid var(--cb-navy);
  border-radius: 10px;
  padding: 0.95rem 1.15rem;
  font-family: "JetBrains Mono", "Cascadia Code", Consolas, monospace;
  font-size: 0.88rem;
  line-height: 1.75;
  color: var(--cb-navy-dark);
  white-space: pre-wrap;
  overflow-x: auto;
}

/* Custom Tables */
.cb-table-wrap {
  width: 100%;
  overflow-x: auto;
  border: 1px solid var(--cb-border);
  border-radius: 10px;
  margin: 0.5rem 0 0.2rem;
}
.cb-table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.88rem;
  background: var(--cb-surface);
}
.cb-table th {
  background: var(--cb-navy);
  color: #ffffff;
  font-weight: 700;
  text-align: left;
  padding: 0.68rem 0.85rem;
  border-bottom: 2px solid var(--cb-teal);
  white-space: nowrap;
}
.cb-table td {
  padding: 0.62rem 0.85rem;
  border-bottom: 1px solid var(--cb-border);
  border-right: 1px solid #edf2f6;
  color: var(--cb-text);
  vertical-align: top;
  min-width: 92px;
}
.cb-table td:last-child { border-right: none; }
.cb-table tr:nth-child(even) td { background: var(--cb-surface-alt); }
.cb-table tr:last-child td { border-bottom: none; }
.cb-cell-empty {
  color: #a9bac7;
  font-style: italic;
  font-size: 0.8rem;
}

/* Custom Accordion (<details>) */
details.cb-acc {
  background: var(--cb-surface);
  border: 1px solid var(--cb-border);
  border-radius: 12px;
  margin-bottom: 0.65rem;
  box-shadow: 0 1px 4px rgba(18, 60, 90, 0.04);
  overflow: hidden;
}
details.cb-acc > summary {
  cursor: pointer;
  list-style: none;
  padding: 0.85rem 1.1rem;
  font-weight: 700;
  font-size: 0.93rem;
  color: var(--cb-navy);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.6rem;
  background: var(--cb-surface);
  transition: background 0.15s ease;
}
details.cb-acc > summary::-webkit-details-marker { display: none; }
details.cb-acc > summary:hover { background: var(--cb-surface-alt); }
details.cb-acc > summary::after {
  content: "▾";
  font-size: 0.9rem;
  color: var(--cb-teal);
  transition: transform 0.2s ease;
}
details.cb-acc[open] > summary {
  border-bottom: 1px solid var(--cb-border);
  background: var(--cb-teal-soft);
}
details.cb-acc[open] > summary::after {
  transform: rotate(180deg);
}
.cb-acc-body {
  padding: 0.95rem 1.15rem;
  font-size: 0.91rem;
  line-height: 1.65;
  color: var(--cb-text);
}

/* External link pill */
.cb-ext-link {
  display: inline-block;
  margin-top: 0.55rem;
  padding: 0.38rem 0.85rem;
  border-radius: 8px;
  background: var(--cb-teal-soft);
  border: 1px solid var(--cb-teal-border);
  color: var(--cb-navy) !important;
  text-decoration: none !important;
  font-size: 0.84rem;
  font-weight: 700;
}
.cb-ext-link:hover {
  background: var(--cb-teal);
  color: #ffffff !important;
}

/* Bank Soal — Focused Question & Exam Sheet */
.cb-q-card {
  background: var(--cb-surface);
  border: 1px solid var(--cb-border);
  border-top: 4px solid var(--cb-navy);
  border-radius: var(--cb-radius);
  padding: 1.45rem 1.6rem;
  margin: 0.75rem 0 0.9rem;
  box-shadow: var(--cb-shadow-md);
}
.cb-q-meta {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 0.45rem;
  margin-bottom: 0.85rem;
}
.cb-q-text {
  font-size: 1.08rem;
  font-weight: 600;
  line-height: 1.68;
  color: var(--cb-text);
  margin: 0;
}
.cb-q-legend {
  display: flex;
  flex-wrap: wrap;
  gap: 0.9rem;
  font-size: 0.8rem;
  color: var(--cb-muted);
  margin-bottom: 0.55rem;
}
.cb-review-card {
  background: var(--cb-surface);
  border: 1px solid var(--cb-border);
  border-left: 5px solid var(--cb-border);
  border-radius: 12px;
  padding: 1.1rem 1.3rem;
  margin-bottom: 0.85rem;
  box-shadow: var(--cb-shadow);
}
.cb-review-ok { border-left-color: var(--cb-ok); }
.cb-review-err { border-left-color: var(--cb-err); }
.cb-review-ans {
  background: var(--cb-surface-alt);
  border: 1px solid var(--cb-border);
  border-radius: 8px;
  padding: 0.65rem 0.9rem;
  margin: 0.6rem 0;
  font-size: 0.88rem;
  line-height: 1.6;
}

/* Formal Politeknik AKA Bogor Exam Sheet (Sesuai Gambar Referensi Kuis I & II) */
.cb-exam-sheet {
  background: #ffffff;
  border: 1px solid #cbd6df;
  border-top: 4px solid var(--cb-navy);
  border-radius: var(--cb-radius);
  padding: 2rem 2.3rem;
  margin: 0.85rem 0 1.25rem;
  box-shadow: var(--cb-shadow-md);
}
.cb-exam-head {
  text-align: center;
  border-bottom: 2.5px solid var(--cb-navy);
  padding-bottom: 0.85rem;
  margin-bottom: 1.1rem;
}
.cb-exam-inst {
  font-size: 0.94rem;
  font-weight: 700;
  letter-spacing: 0.06em;
  color: var(--cb-navy);
}
.cb-exam-title {
  font-size: 1.22rem;
  font-weight: 800;
  color: var(--cb-navy-dark);
  margin: 0.2rem 0;
  letter-spacing: 0.02em;
}
.cb-exam-sub {
  font-size: 0.92rem;
  color: var(--cb-navy);
  font-weight: 700;
  letter-spacing: 0.03em;
}
.cb-exam-warn {
  text-align: center;
  font-size: 0.92rem;
  font-weight: 800;
  letter-spacing: 0.04em;
  color: var(--cb-navy-dark);
  margin: 0.25rem 0 1.35rem;
}
.cb-exam-block {
  margin-bottom: 1.15rem;
}
.cb-exam-block:last-child { margin-bottom: 0; }
.cb-exam-block-title {
  font-size: 0.98rem;
  font-weight: 700;
  color: var(--cb-navy-dark);
  margin: 0 0 0.38rem;
}
.cb-exam-para {
  margin: 0.2rem 0 0.35rem;
  font-size: 0.96rem;
  line-height: 1.68;
  color: var(--cb-text);
}
.cb-exam-row {
  display: grid;
  grid-template-columns: 1.8rem 1fr;
  gap: 0.35rem;
  margin-bottom: 0.85rem;
  font-size: 0.96rem;
  line-height: 1.68;
  color: var(--cb-text);
}
.cb-exam-row:last-child { margin-bottom: 0; }
.cb-exam-num {
  font-weight: 700;
  color: var(--cb-navy-dark);
}
.cb-exam-sublist {
  margin-top: 0.3rem;
}
.cb-exam-subrow {
  display: grid;
  grid-template-columns: 1.55rem 1fr;
  gap: 0.35rem;
  margin-bottom: 0.32rem;
  padding-left: 0.9rem;
  font-size: 0.95rem;
  line-height: 1.65;
  color: var(--cb-text);
}
.cb-exam-subrow-plain {
  padding-left: 0;
}
.cb-exam-sublabel {
  font-weight: 600;
  color: var(--cb-navy);
}
.cb-opt-list {
  list-style: none;
  margin: 0.4rem 0 0.2rem;
  padding: 0;
}
.cb-opt-list li {
  display: grid;
  grid-template-columns: 1.7rem 1fr;
  gap: 0.3rem;
  padding: 0.22rem 0;
  font-size: 0.94rem;
  line-height: 1.58;
  color: var(--cb-text);
}
.cb-opt-letter {
  font-weight: 700;
  color: var(--cb-navy);
}
@media (max-width: 640px) {
  .cb-exam-sheet { padding: 1.3rem 1.15rem; }
  .cb-exam-subrow { padding-left: 0.35rem; }
}

/* Chat & Assistant Card */
.cb-chat-box {
  display: flex;
  align-items: flex-start;
  gap: 0.85rem;
  background: var(--cb-surface);
  border: 1px solid var(--cb-teal-border);
  border-radius: var(--cb-radius);
  padding: 1.05rem 1.2rem;
  margin: 0.6rem 0 1rem;
  box-shadow: var(--cb-shadow);
}
.cb-chat-avatar {
  width: 2.4rem;
  height: 2.4rem;
  border-radius: 50%;
  background: var(--cb-teal-soft);
  border: 1px solid var(--cb-teal-border);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
  flex-shrink: 0;
}
.cb-md p { margin: 0 0 0.6rem; line-height: 1.68; font-size: 0.94rem; }
.cb-md ul, .cb-md ol { margin: 0.3rem 0 0.7rem; padding-left: 1.35rem; line-height: 1.65; font-size: 0.93rem; }
.cb-md li { margin-bottom: 0.25rem; }
.cb-md code {
  background: #edf4f7;
  color: var(--cb-navy-dark);
  padding: 0.1rem 0.35rem;
  border-radius: 5px;
  font-size: 0.86em;
  font-family: "JetBrains Mono", Consolas, monospace;
}
.cb-section-label {
  font-size: 0.78rem;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.06em;
  color: var(--cb-muted);
  margin: 0.9rem 0 0.4rem;
}
</style>
"""


# ==============================================================================
# HTML RENDERING HELPERS
# ==============================================================================

def esc(text):
    return html.escape(str(text))


def html_block(markup):
    cleaned = "\n".join(line.lstrip() for line in markup.strip().splitlines())
    st.markdown(cleaned, unsafe_allow_html=True)


def _inline_md(line):
    out = esc(line)
    out = re.sub(r"`([^`]+)`", r"<code>\1</code>", out)
    out = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", out)
    out = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", out)
    return out


def md_to_html(text):
    """Konversi markdown ringkas (paragraf, list, tabel, bold/italic/code) ke HTML bersih."""
    if not text:
        return "<p>Tidak tercantum dalam materi</p>"
    lines = text.strip().splitlines()
    parts = []
    i = 0
    while i < len(lines):
        raw = lines[i].rstrip()
        stripped = raw.strip()
        if not stripped:
            i += 1
            continue
        # Markdown table
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:\-|]+\|$", lines[i + 1].strip()):
            headers = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            th = "".join(f"<th>{_inline_md(h)}</th>" for h in headers)
            tb = "".join("<tr>" + "".join(f"<td>{_inline_md(c)}</td>" for c in r) + "</tr>" for r in rows)
            parts.append(f'<div class="cb-table-wrap"><table class="cb-table"><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>')
            continue
        # Bullet list
        if re.match(r"^[-•]\s+", stripped):
            items = []
            while i < len(lines) and re.match(r"^\s*[-•]\s+", lines[i]):
                item = re.sub(r"^\s*[-•]\s+", "", lines[i]).strip()
                items.append(f"<li>{_inline_md(item)}</li>")
                i += 1
            parts.append("<ul>" + "".join(items) + "</ul>")
            continue
        # Ordered list (with nested bullet support)
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < len(lines):
                cur = lines[i].strip()
                if re.match(r"^\d+\.\s+", cur):
                    item = re.sub(r"^\d+\.\s+", "", cur)
                    sub = []
                    i += 1
                    while i < len(lines) and re.match(r"^\s+[-•]\s+", lines[i]):
                        sub.append(f"<li>{_inline_md(re.sub(r'^\s+[-•]\s+', '', lines[i]).strip())}</li>")
                        i += 1
                    sub_html = f"<ul>{''.join(sub)}</ul>" if sub else ""
                    items.append(f"<li>{_inline_md(item)}{sub_html}</li>")
                else:
                    break
            parts.append("<ol>" + "".join(items) + "</ol>")
            continue
        # Paragraph
        para = [stripped]
        i += 1
        while i < len(lines):
            nxt = lines[i].strip()
            if not nxt or nxt.startswith("|") or re.match(r"^[-•]\s+", nxt) or re.match(r"^\d+\.\s+", nxt):
                break
            para.append(nxt)
            i += 1
        parts.append(f"<p>{_inline_md(' '.join(para))}</p>")
    return f'<div class="cb-md">{"".join(parts)}</div>'


def html_table(rows, empty_placeholder="—"):
    if not rows:
        return "<p>Tidak tercantum dalam materi</p>"
    headers = list(rows[0].keys())
    th = "".join(f"<th>{esc(h)}</th>" for h in headers)
    body = []
    for r in rows:
        tds = []
        for h in headers:
            val = r.get(h, "")
            if val == "":
                tds.append(f'<td><span class="cb-cell-empty">{esc(empty_placeholder)}</span></td>')
            else:
                tds.append(f"<td>{esc(val)}</td>")
        body.append("<tr>" + "".join(tds) + "</tr>")
    return f'<div class="cb-table-wrap"><table class="cb-table"><thead><tr>{th}</tr></thead><tbody>{"".join(body)}</tbody></table></div>'


def render_page_head(title, subtitle):
    html_block(f"""
    <div class="cb-page-head">
      <h2>{esc(title)}</h2>
      <p>{esc(subtitle)}</p>
    </div>
    """)


def render_progress(label, done, total):
    pct = (done / total * 100) if total else 0
    return f"""
    <div class="cb-progress-wrap">
      <div class="cb-progress-meta"><span>{esc(label)}</span><span>{done}/{total} ({pct:.0f}%)</span></div>
      <div class="cb-progress"><div class="cb-progress-bar" style="width:{pct:.1f}%"></div></div>
    </div>
    """


def diff_badge(level):
    cls = {"Mudah": "cb-badge-ok", "Sedang": "cb-badge-warn", "Sulit": "cb-badge-err"}.get(level, "cb-badge-navy")
    return f'<span class="cb-badge {cls}">{esc(level)}</span>'


# ==============================================================================
# SESSION STATE & NAVIGATION
# ==============================================================================

s = st.session_state
s.setdefault("page", "Dashboard")
s.setdefault("aktivitas", set())
s.setdefault("learn_tab", "konsep")
s.setdefault("fun_tab", "ChemBuddy")
s.setdefault("bs_tab", "KUIS-1")  # "KUIS-1" | "KUIS-2" | "PG"

catat = s.aktivitas.add


def go_to(page_name):
    s.page = page_name
    st.rerun()


def render_static_mcq_items(soal_list):
    """Render kumpulan soal pilihan ganda secara statis untuk dibaca (tanpa input, skor, kunci, atau pembahasan)."""
    blocks = []
    for nomor, (pertanyaan, pilihan) in enumerate(soal_list, 1):
        opts_html = "".join(
            f'<li><span class="cb-opt-letter">{chr(65 + idx)}.</span><span>{esc(opt)}</span></li>'
            for idx, opt in enumerate(pilihan)
        )
        blocks.append(f"""
        <div class="cb-exam-row">
          <div class="cb-exam-num">{nomor}.</div>
          <div>
            <p class="cb-exam-para" style="margin-top:0;">{esc(pertanyaan)}</p>
            <ul class="cb-opt-list">{opts_html}</ul>
          </div>
        </div>
        """)
    return "".join(blocks)


def pilih(key):
    with st.container(horizontal=True):
        bab = st.selectbox("Bab Praktikum", list(BAB), key=key + "b")
        n = st.selectbox(
            "Percobaan",
            list(BAB[bab]),
            key=key + "n",
            format_func=lambda i: f"{i}. {EXP[i]['judul']}",
        )
    if not EXP[n]["prinsip"]:
        html_block('<div class="cb-alert cb-alert-info">Materi belum tersedia.</div>')
    return n, EXP[n]


# ==============================================================================
# PAGES
# ==============================================================================

def home():
    html_block("""
    <div class="cb-hero">
      <span class="cb-eyebrow">Politeknik AKA Bogor • Kimia Bioorganik</span>
      <h1>🧪 ChemBio Guide</h1>
      <p>Media pembelajaran pendamping praktikum Kimia Bioorganik — memuat teori berdasarkan diktat &amp; laprak, panduan kerja laboratorium, kalkulator otomatis, keselamatan kerja, serta Bank Soal praktikum.</p>
    </div>
    """)

    html_block(f"""
    <div class="cb-grid-4">
      <div class="cb-stat">
        <div class="cb-stat-label">Total Percobaan</div>
        <div class="cb-stat-val">{len(EXP)}</div>
        <div class="cb-stat-sub">6 Bab Praktikum Lengkap</div>
      </div>
      <div class="cb-stat">
        <div class="cb-stat-label">Bank Soal</div>
        <div class="cb-stat-val">{len(KUIS_ARSIP)} Kuis</div>
        <div class="cb-stat-sub">Kuis I, Kuis II &amp; {len(BANK_SOAL)} soal PG</div>
      </div>
      <div class="cb-stat">
        <div class="cb-stat-label">Tes Formatif Learn</div>
        <div class="cb-stat-val">{len(KUIS)}</div>
        <div class="cb-stat-sub">5 soal pada setiap bab</div>
      </div>
      <div class="cb-stat">
        <div class="cb-stat-label">Aktivitas Sesi</div>
        <div class="cb-stat-val">{len(s.aktivitas)}</div>
        <div class="cb-stat-sub">Modul telah dijelajahi</div>
      </div>
    </div>
    """)

    html_block("""
    <div class="cb-card">
      <div class="cb-card-title">Alur Belajar Praktikum</div>
      <p>Pelajari konsep, prosedur, reaksi, dan tes formatif di <strong>Learn</strong>, siapkan alat &amp; bahan di <strong>Practice</strong>, hitung hasil analisis di <strong>Calculate</strong>, periksa bahan berbahaya di <strong>Safety</strong>, lalu pelajari kumpulan soal ujian pada <strong>Bank Soal</strong>.</p>
    </div>

    <div class="cb-grid-3">
      <div class="cb-card cb-card-interactive">
        <div class="cb-card-title">📘 Learn <span class="cb-badge cb-badge-teal">6 Bab</span></div>
        <p class="cb-muted">Tujuan, prinsip, dasar teori diktat, alat &amp; bahan, cara kerja, reaksi kimia, tabel pengamatan, dan tes formatif per bab.</p>
      </div>
      <div class="cb-card cb-card-interactive">
        <div class="cb-card-title">🥼 Practice <span class="cb-badge cb-badge-navy">30 Modul</span></div>
        <p class="cb-muted">Checklist persiapan peralatan &amp; bahan, peringatan keselamatan kerja, serta urutan langkah praktikum.</p>
      </div>
      <div class="cb-card cb-card-interactive">
        <div class="cb-card-title">🧮 Calculate <span class="cb-badge cb-badge-teal">6 Kalkulator</span></div>
        <p class="cb-muted">Perhitungan otomatis Bilangan Asam/FFA, Bilangan Peroksida, Serat Kasar, pI, Kurva Biuret, dan Vitamin C.</p>
      </div>
      <div class="cb-card cb-card-interactive">
        <div class="cb-card-title">⚠️ Safety <span class="cb-badge cb-badge-warn">21 Bahan</span></div>
        <p class="cb-muted">Panduan APD wajib, pertolongan pertama, pengelolaan limbah, simbol GHS, dan pencarian SDS PubChem.</p>
      </div>
      <div class="cb-card cb-card-interactive">
        <div class="cb-card-title">🗂️ Bank Soal <span class="cb-badge cb-badge-ok">Kuis I &amp; II</span></div>
        <p class="cb-muted">Kumpulan lembar soal Kuis 1 &amp; Kuis II Praktik Bioorganik serta soal latihan pilihan ganda per bab untuk dipelajari.</p>
      </div>
      <div class="cb-card cb-card-interactive">
        <div class="cb-card-title">🎮 Fun Lab Zone <span class="cb-badge cb-badge-navy">6 Aktivitas</span></div>
        <p class="cb-muted">ChemBuddy, Horror Story, Molecule Talks, lencana pencapaian sesi, Chemistry Fortune, dan Mystery Lab.</p>
      </div>
    </div>
    """)

    html_block('<div class="cb-section-label">Akses Cepat Menu</div>')
    with st.container(horizontal=True, wrap=True):
        if st.button("📘 Mulai Belajar (Learn)", type="primary", key="dash_learn"):
            go_to("Learn")
        if st.button("🗂️ Buka Bank Soal", type="primary", key="dash_bs"):
            go_to("Bank Soal")
        if st.button("🥼 Checklist Practice", key="dash_practice"):
            go_to("Practice")
        if st.button("🧮 Buka Kalkulator", key="dash_calc"):
            go_to("Calculate")
        if st.button("⚠️ Cek Safety", key="dash_safety"):
            go_to("Safety")


def learn():
    render_page_head(
        "📘 Learn — Materi Pembelajaran",
        "Materi praktikum lengkap berdasarkan Diktat Penuntun Praktik Bioorganik & Laprak, dilengkapi Tes Formatif di akhir setiap bab.",
    )

    q = st.text_input("Cari materi, percobaan, atau istilah kimia", placeholder="Contoh: kolesterol, zwitterion, laktase, vitamin C, serat kasar...").strip().lower()
    if q:
        hasil_cari = [f"<li><strong>Percobaan {i}:</strong> {esc(e['judul'])}</li>" for i, e in EXP.items() if q in str(e).lower()]
        hasil_cari += [f"<li><strong>Dasar Teori {esc(b)}</strong></li>" for b, t in TEORI_BAB.items() if q in t.lower()]
        isi_cari = f'<ul class="cb-bullet-list">{"".join(hasil_cari)}</ul>' if hasil_cari else "<p>Tidak ditemukan. Coba kata kunci lain.</p>"
        html_block(f"""
        <details class="cb-acc" open>
          <summary>Hasil Pencarian ({len(hasil_cari)} ditemukan)</summary>
          <div class="cb-acc-body">{isi_cari}</div>
        </details>
        """)

    n, e = pilih("l")
    bab = s["lb"]
    catat("belajar")

    html_block(f"""
    <div class="cb-exp-banner">
      <h3>Percobaan {n}. {esc(e['judul'])}</h3>
      <div>
        <span class="cb-badge cb-badge-navy">{esc(bab)}</span>
        <span class="cb-badge cb-badge-teal">8 Bagian Lengkap</span>
      </div>
    </div>
    """)

    tabs_meta = [
        ("konsep", "📖 Konsep & Teori"),
        ("prosedur", "🧪 Alat, Bahan & Cara Kerja"),
        ("pengamatan", "📊 Data Pengamatan"),
        ("tes", "📝 Tes Formatif Bab"),
    ]
    with st.container(horizontal=True, wrap=True):
        for tab_id, label in tabs_meta:
            btn_type = "primary" if s.learn_tab == tab_id else "secondary"
            if st.button(label, key=f"ltab_{tab_id}", type=btn_type):
                s.learn_tab = tab_id
                st.rerun()

    if s.learn_tab == "konsep":
        tujuan = esc(e["tujuan"] or "Tidak tercantum dalam materi")
        prinsip = esc(e["prinsip"] or "Tidak tercantum dalam materi")
        reaksi_html = f'<div class="cb-rxn-box">{esc(e["reaksi"])}</div>' if e["reaksi"] else "<p>Tidak tercantum dalam materi</p>"
        teori_html = md_to_html(TEORI_BAB.get(bab, ""))
        html_block(f"""
        <div class="cb-grid-2">
          <div class="cb-card">
            <div class="cb-card-title">1. Tujuan Praktikum</div>
            <p>{tujuan}</p>
          </div>
          <div class="cb-card">
            <div class="cb-card-title">2. Prinsip Praktikum</div>
            <p>{prinsip}</p>
          </div>
        </div>
        <div class="cb-card">
          <div class="cb-card-title">3. Dasar Teori <span class="cb-badge cb-badge-navy">{esc(bab)}</span></div>
          {teori_html}
        </div>
        <div class="cb-card">
          <div class="cb-card-title">6. Reaksi Kimia</div>
          {reaksi_html}
        </div>
        """)

    elif s.learn_tab == "prosedur":
        alat = e.get("alat", [])
        bahan = e.get("bahan", [])
        alat_html = '<ul class="cb-bullet-list">' + "".join(f"<li>{esc(x)}</li>" for x in alat) + "</ul>" if alat else "<p>Tidak tercantum dalam materi</p>"
        bahan_html = '<ul class="cb-bullet-list">' + "".join(f"<li>{esc(x)}</li>" for x in bahan) + "</ul>" if bahan else "<p>Tidak tercantum dalam materi</p>"
        langkah_html = '<ol class="cb-step-list">' + "".join(f"<li>{esc(x)}</li>" for x in e["langkah"]) + "</ol>" if e["langkah"] else "<p>Tidak tercantum dalam materi</p>"
        ref_html = ""
        if e.get("tabel_ref"):
            ref_html = f"""
            <div class="cb-card">
              <div class="cb-card-title">Tabel Referensi Diktat</div>
              {html_table(e["tabel_ref"])}
            </div>
            """
        cat_html = f'<div class="cb-alert cb-alert-warn"><strong>Catatan Praktikum:</strong> {esc(e["catatan"])}</div>' if e.get("catatan") else ""
        html_block(f"""
        {cat_html}
        <div class="cb-grid-2">
          <div class="cb-card">
            <div class="cb-card-title">4a. Peralatan <span class="cb-badge cb-badge-navy">{len(alat)} item</span></div>
            {alat_html}
          </div>
          <div class="cb-card">
            <div class="cb-card-title">4b. Bahan <span class="cb-badge cb-badge-teal">{len(bahan)} item</span></div>
            {bahan_html}
          </div>
        </div>
        <div class="cb-card">
          <div class="cb-card-title">5. Cara Kerja</div>
          {langkah_html}
        </div>
        {ref_html}
        """)

    elif s.learn_tab == "pengamatan":
        tbl_html = html_table(e.get("pengamatan", []), empty_placeholder="Diisi saat praktikum")
        html_block(f"""
        <div class="cb-card">
          <div class="cb-card-title">7. Data Pengamatan <span class="cb-badge cb-badge-teal">Format Kosong</span></div>
          <p class="cb-muted">Kolom dan baris pengamatan disusun mengikuti Diktat &amp; Laprak tanpa data pengamatan fiktif.</p>
          {tbl_html}
        </div>
        """)

    else:
        soal = [(t, op) for t, op, b in KUIS if b == bab]
        if not soal:
            html_block('<div class="cb-alert cb-alert-info">Belum ada soal untuk bab ini.</div>')
        else:
            html_block(f"""
            <div class="cb-exam-sheet">
              <div class="cb-exam-head">
                <div class="cb-exam-inst">POLITEKNIK AKA BOGOR</div>
                <div class="cb-exam-title">TES FORMATIF — {esc(bab.upper())}</div>
                <div class="cb-exam-sub">Kumpulan Soal Latihan Mandiri ({len(soal)} Soal)</div>
              </div>
              {render_static_mcq_items(soal)}
            </div>
            """)

    html_block("""
    <details class="cb-acc" style="margin-top:0.8rem;">
      <summary>📚 Glosarium Istilah Kimia Bioorganik</summary>
      <div class="cb-acc-body">
        <ul class="cb-bullet-list">
          <li><strong>Titik isoelektrik (pI)</strong>: pH saat muatan bersih asam amino atau protein bernilai nol.</li>
          <li><strong>Denaturasi</strong>: perubahan struktur tri-matra protein tanpa memutus ikatan peptida struktur primer.</li>
          <li><strong>Gula pereduksi</strong>: gula yang memiliki gugus aldehida/keton bebas sehingga mampu mereduksi ion Cu²⁺.</li>
          <li><strong>Bilangan asam</strong>: miligram KOH yang dibutuhkan untuk menetralkan asam lemak bebas dalam 1 g minyak/lemak.</li>
          <li><strong>Bilangan peroksida</strong>: ukuran tingkat oksidasi awal lemak/minyak (meq O₂ aktif per kg sampel).</li>
          <li><strong>Zwitterion</strong>: bentuk ion dipolar asam amino yang bersifat amfoter dengan muatan bersih nol.</li>
          <li><strong>Holoenzim</strong>: enzim aktif lengkap yang tersusun atas apoenzim (protein) dan kofaktor/koenzim.</li>
          <li><strong>Fitoestrogen</strong>: senyawa bersifat estrogenik asal tumbuhan (seperti isoflavon genistein &amp; daidzein).</li>
        </ul>
      </div>
    </details>
    """)


def practice():
    render_page_head(
        "🥼 Practice — Panduan Praktikum",
        "Checklist persiapan peralatan & bahan, catatan keselamatan kerja, serta langkah prosedur praktikum.",
    )
    n, e = pilih("p")
    bab = s["pb"]
    catat("praktik")

    html_block(f"""
    <div class="cb-exp-banner">
      <h3>Percobaan {n}. {esc(e['judul'])}</h3>
      <span class="cb-badge cb-badge-navy">{esc(bab)}</span>
    </div>
    """)

    if e["catatan"]:
        html_block(f'<div class="cb-alert cb-alert-warn"><strong>⚠️ Perhatian &amp; Catatan K3:</strong> {esc(e["catatan"])}</div>')

    alat = e.get("alat", [])
    bahan = [x for x in e.get("bahan", []) if x not in alat]
    total_items = len(alat) + len(bahan)

    html_block(f"""
    <div class="cb-card" style="padding-bottom:0.75rem;">
      <div class="cb-card-title">Checklist Persiapan Alat &amp; Bahan <span class="cb-badge cb-badge-teal">{total_items} item</span></div>
      <p class="cb-muted">Centang peralatan dan bahan yang sudah disiapkan di meja praktikum Anda.</p>
    </div>
    """)

    ok = []
    if alat:
        html_block('<div class="cb-section-label">Peralatan</div>')
        with st.container(horizontal=True, wrap=True):
            for idx, x in enumerate(alat):
                ok.append(st.checkbox(x.strip(), key=f"c{n}_a_{idx}"))
    if bahan:
        html_block('<div class="cb-section-label">Bahan</div>')
        with st.container(horizontal=True, wrap=True):
            for idx, x in enumerate(bahan):
                ok.append(st.checkbox(x.strip(), key=f"c{n}_b_{idx}"))

    if ok:
        html_block(f'<div class="cb-card">{render_progress("Progres Kesiapan Praktikum", sum(ok), len(ok))}</div>')
    else:
        html_block('<div class="cb-alert cb-alert-info">Tidak tercantum dalam materi</div>')

    langkah_html = '<ol class="cb-step-list">' + "".join(f"<li>{esc(x)}</li>" for x in e["langkah"]) + "</ol>" if e["langkah"] else "<p>Tidak tercantum dalam materi</p>"
    html_block(f"""
    <div class="cb-card">
      <div class="cb-card-title">Prosedur Kerja Berurutan</div>
      {langkah_html}
    </div>
    """)

    if e.get("pengamatan"):
        html_block(f"""
        <details class="cb-acc">
          <summary>📊 Lihat Format Tabel Data Pengamatan</summary>
          <div class="cb-acc-body">{html_table(e["pengamatan"], empty_placeholder="Diisi saat praktikum")}</div>
        </details>
        """)


def angka(label, nilai, fmt="%.4f"):
    return st.number_input(label, value=float(nilai), min_value=0.0, format=fmt)


def render_calc_result(rumus, items, download_text):
    cards = "".join(
        f"""
        <div class="cb-stat">
          <div class="cb-stat-label">{esc(lbl)}</div>
          <div class="cb-stat-val">{esc(val)}</div>
          <div class="cb-stat-sub">{esc(sub)}</div>
        </div>
        """
        for lbl, val, sub in items
    )
    grid_cls = "cb-grid-2" if len(items) >= 2 else "cb-grid-2"
    html_block(f'<div class="{grid_cls}">{cards}</div>')
    st.latex(rumus)
    st.download_button("⬇️ Unduh Hasil (.txt)", download_text, "hasil_perhitungan.txt")
    catat("hitung")


def calculate():
    render_page_head(
        "🧮 Calculate — Kalkulator Praktikum",
        "Hitung parameter praktikum secara otomatis lengkap dengan rumus, grafik kalibrasi Biuret, dan ekspor hasil.",
    )
    jenis = st.selectbox(
        "Pilih Kalkulator Praktikum",
        [
            "Bilangan asam dan FFA",
            "Bilangan peroksida",
            "Serat kasar",
            "Titik isoelektrik",
            "Kadar protein (kurva Biuret)",
            "Vitamin C",
        ],
    )

    html_block(f'<div class="cb-section-label">Input Parameter — {esc(jenis)}</div>')

    if jenis == "Bilangan asam dan FFA":
        with st.container(horizontal=True, wrap=True):
            V = angka("Volume KOH (mL)", 4.90)
            N = angka("Normalitas KOH (N)", 0.0745)
        with st.container(horizontal=True, wrap=True):
            m = angka("Bobot sampel (g)", 3.012)
            M = angka("BM asam lemak (oleat 282, palmitat 256)", 282, "%.1f")
        if m:
            ba = V * N * 56.1 / m
            ffa = V * N * M / (m * 1000) * 100
            render_calc_result(
                r"BA=\frac{V\,N\,56{,}1}{m} \quad ; \quad \%FFA=\frac{V\,N\,BM}{m\times 1000}\times 100\%",
                [
                    ("Bilangan Asam", f"{ba:.2f} mg KOH/g", "Berdasarkan BM KOH 56,1 g/mol"),
                    ("Asam Lemak Bebas (FFA)", f"{ffa:.2f} %", f"Menggunakan BM asam lemak {M:.1f}"),
                ],
                f"Bilangan asam: {ba:.4f} mg KOH/g\nFFA: {ffa:.4f} %",
            )

    elif jenis == "Bilangan peroksida":
        with st.container(horizontal=True, wrap=True):
            Vs = angka("Volume tiosulfat sampel (mL)", 1.80)
            Vb = angka("Volume blanko (mL)", 0.37)
        with st.container(horizontal=True, wrap=True):
            N = angka("Normalitas tiosulfat (N)", 0.105)
            m = angka("Bobot sampel (g)", 5.0025)
        if m:
            bp = (Vs - Vb) * N * 1000 / m
            render_calc_result(
                r"BP=\frac{(V_s-V_b)\,N\,1000}{m}",
                [("Bilangan Peroksida", f"{bp:.2f} meq O₂/kg", "Titrasi iodometri Na₂S₂O₃")],
                f"Bilangan peroksida: {bp:.4f} meq O2/kg",
            )

    elif jenis == "Serat kasar":
        with st.container(horizontal=True, wrap=True):
            a = angka("a: cawan + kertas sebelum oven (g)", 40.2361)
            b = angka("b: cawan + kertas + residu sesudah oven (g)", 40.6623)
            x = angka("x: bobot sampel (g)", 1.0005)
        if x:
            sk = (b - a) / x * 100
            render_calc_result(
                r"\%\,\text{Serat Kasar}=\frac{b-a}{x}\times 100\%",
                [
                    ("Kadar Serat Kasar", f"{sk:.2f} %", f"Bobot residu serat: {b - a:.4f} g"),
                ],
                f"Bobot serat: {b - a:.4f} g\nKadar serat kasar: {sk:.4f} %",
            )

    elif jenis == "Titik isoelektrik":
        tipe = st.radio("Jenis rantai samping (Gugus R)", ["Netral", "Asam", "Basa"], horizontal=True)
        with st.container(horizontal=True, wrap=True):
            k1 = angka("pKa1 (–COOH)", 2.34, "%.2f")
            k2 = angka("pKa2 (–NH3+)", 9.60, "%.2f")
            kr = angka("pKa R (Gugus R)", 3.86, "%.2f") if tipe != "Netral" else 0.0
        x, y = {"Netral": (k1, k2), "Asam": (k1, kr), "Basa": (k2, kr)}[tipe]
        pi = (x + y) / 2
        html_block('<div class="cb-alert cb-alert-info">Sistein dan tirosin mengikuti pola <strong>Asam</strong> (pKa1 dan pKa R).</div>')
        render_calc_result(
            r"pI=\frac{pK_a+pK_b}{2}",
            [("Titik Isoelektrik (pI)", f"{pi:.2f}", f"Pola gugus R: {tipe} (½ × ({x:.2f} + {y:.2f}))")],
            f"Titik isoelektrik (pI): {pi:.4f}",
        )

    elif jenis == "Kadar protein (kurva Biuret)":
        c = st.text_input("Konsentrasi standar (ppm, pisahkan spasi)", "0 20 40 60 80 100")
        a = st.text_input("Absorbans standar (spasi, desimal titik)", "")
        with st.container(horizontal=True, wrap=True):
            As = angka("Absorbans sampel", 0.0)
            fp = angka("Faktor pengenceran (FP)", 1.0, "%.0f")
        try:
            X, Y = [float(v) for v in c.split()], [float(v) for v in a.split()]
            if len(X) == len(Y) > 2:
                mx, my = sum(X) / len(X), sum(Y) / len(Y)
                sxy = sum((i - mx) * (j - my) for i, j in zip(X, Y))
                sx, sy = sum((i - mx) ** 2 for i in X), sum((j - my) ** 2 for j in Y)
                slope = sxy / sx
                intercept = my - slope * mx
                r = sxy / (sx * sy) ** 0.5
                kadar = (As - intercept) / slope * fp
                if r < 0.99:
                    html_block(f'<div class="cb-alert cb-alert-warn">Linearitas rendah (r = {r:.4f} &lt; 0,99). Periksa deret standar dan ukur ulang.</div>')
                st.line_chart({"ppm": X, "Absorbansi": Y}, x="ppm", y="Absorbansi")
                render_calc_result(
                    r"C=\frac{A-b}{m}\times FP",
                    [
                        ("Persamaan Kurva Standar", f"r = {r:.4f}", f"y = {slope:.5f}x + {intercept:.4f}"),
                        ("Kadar Protein Sampel", f"{kadar:.2f} ppm", f"Faktor pengenceran: {fp:.0f}×"),
                    ],
                    f"Persamaan: y = {slope:.5f}x + {intercept:.4f} (r = {r:.4f})\nKadar protein: {kadar:.4f} ppm",
                )
            else:
                html_block('<div class="cb-alert cb-alert-info">Isi minimal 3 pasang data konsentrasi dan absorbans dengan jumlah yang sama.</div>')
        except (ValueError, ZeroDivisionError):
            html_block('<div class="cb-alert cb-alert-err">Data tidak bisa dihitung. Pastikan berupa angka yang valid dan bervariasi.</div>')

    else:
        with st.container(horizontal=True, wrap=True):
            std = angka("Asam askorbat standar (mg)", 20.4)
            Vs = angka("Volume dye standar terkoreksi blanko (mL)", 5.05)
            V = angka("Volume dye sampel terkoreksi blanko (mL)", 20.6)
        with st.container(horizontal=True, wrap=True):
            W = angka("Bobot sampel ditimbang, Wc (mg)", 51.3)
            Wr = angka("Bobot rata-rata tablet, Wr (mg)", 351.3)
            et = angka("Klaim etiket (mg)", 250.0)
        if Vs and W and et:
            A = V * std / (20 * Vs) * 10 * Wr / W
            pct_et = A / et * 100
            render_calc_result(
                r"A=\frac{(V_c-V_b)\,a\,FP\,W_r}{W_c}",
                [
                    ("Vitamin C per Tablet", f"{A:.2f} mg", "Metode titrasi DCPIP"),
                    ("Kadar Terhadap Etiket", f"{pct_et:.2f} %", "Rentang tablet umumnya 90–110% (cek farmakope)"),
                ],
                f"Vitamin C per tablet: {A:.4f} mg\nTerhadap etiket: {pct_et:.2f} %",
            )


def safety():
    render_page_head(
        "⚠️ Safety — Keselamatan Laboratorium",
        "Panduan APD wajib, pertolongan pertama, pengelolaan limbah, serta informasi bahaya GHS & tautan SDS bahan kimia.",
    )
    html_block("""
    <div class="cb-alert cb-alert-info">
      <strong>🛡️ APD Wajib Laboratorium:</strong> Jas lab lengan panjang, kacamata pelindung (goggles), sarung tangan nitril/lateks, dan sepatu tertutup.
    </div>
    <div class="cb-grid-2">
      <div class="cb-card">
        <div class="cb-card-title">🚑 Pertolongan Pertama (P3K)</div>
        <p>Kulit atau mata terkena bahan kimia: bilas dengan air mengalir minimal <strong>15 menit</strong>. Bila terhirup, segera pindah ke udara segar. Bila tertelan, <strong>jangan paksa muntah</strong>. Segera lapor dosen atau laboran.</p>
      </div>
      <div class="cb-card">
        <div class="cb-card-title">♻️ Pengelolaan Limbah</div>
        <p>Pisahkan limbah kimia sesuai kategori: <strong>pelarut terhalogenasi</strong> (seperti kloroform), <strong>logam berat</strong> (HgO, Pb asetat, SbCl₃), <strong>asam</strong>, dan <strong>basa</strong> ke jerigen limbah berlabel.</p>
      </div>
    </div>
    """)

    q = st.text_input("Cari bahan kimia (nama atau kode GHS)", placeholder="Contoh: kloroform, H2SO4, HgO, GHS06...").strip().lower()
    cocok = [
        (nama, info)
        for nama, info in BAHAN.items()
        if q in nama.lower() or q in info[0].lower() or q in info[1].lower()
    ]
    html_block(f'<div class="cb-section-label">Daftar Bahan Kimia ({len(cocok)} dari {len(BAHAN)} bahan)</div>')

    if not cocok:
        html_block('<div class="cb-alert cb-alert-info">Bahan tidak ditemukan. Coba kata kunci lain.</div>')
    else:
        acc_list = []
        for nama, (ghs, bahaya, aman) in cocok:
            query = nama.split(" /")[0].replace(" ", "%20")
            url = f"https://pubchem.ncbi.nlm.nih.gov/#query={query}"
            badges = " ".join(f'<span class="cb-badge cb-badge-warn">{esc(g.strip())}</span>' for g in ghs.split(","))
            acc_list.append(f"""
            <details class="cb-acc">
              <summary><span>{esc(nama)}</span><span>{badges}</span></summary>
              <div class="cb-acc-body">
                <p><strong>Bahaya:</strong> {esc(bahaya)}.</p>
                <p><strong>Penanganan:</strong> {esc(aman)}.</p>
                <a class="cb-ext-link" href="{url}" target="_blank" rel="noopener noreferrer">🔗 Cari SDS di PubChem ↗</a>
              </div>
            </details>
            """)
        html_block("".join(acc_list))
    catat("safety")


# ==============================================================================
# BANK SOAL — KUMPULAN SOAL STATIS SESUAI GAMBAR REFERENSI (KUIS I, KUIS II & PER BAB)
# ==============================================================================

def _render_lembar_kuis(kuis):
    """Menampilkan lembar soal Kuis I / Kuis II sesuai format gambar referensi (statis untuk dibaca)."""
    sub_html = f'<div class="cb-exam-sub">{esc(kuis["subjudul"])}</div>' if kuis.get("subjudul") else ""
    body_parts = []
    if kuis.get("format_nomor") == "blok":
        # Format Foto 1 (Kuis 1): "Soal Nomor 1", "Soal Nomor 2", dst. + sub-butir a., b., c.
        for item in kuis["daftar_soal"]:
            pengantar_html = f'<p class="cb-exam-para">{esc(item["pengantar"])}</p>' if item.get("pengantar") else ""
            sub_rows = "".join(
                f'<div class="cb-exam-subrow"><span class="cb-exam-sublabel">{esc(lbl)}</span><span>{esc(txt)}</span></div>'
                for lbl, txt in item.get("butir", [])
            )
            sub_wrap = f'<div class="cb-exam-sublist">{sub_rows}</div>' if sub_rows else ""
            body_parts.append(f"""
            <div class="cb-exam-block">
              <div class="cb-exam-block-title">{esc(item["nomor"])}</div>
              {pengantar_html}
              {sub_wrap}
            </div>
            """)
    else:
        # Format Foto 2 (Kuis II): "1.", "2. Jelaskan :", sub-butir a., b., "3.", "4. Tuliskan :"
        for item in kuis["daftar_soal"]:
            sub_rows = "".join(
                f'<div class="cb-exam-subrow cb-exam-subrow-plain"><span class="cb-exam-sublabel">{esc(lbl)}</span><span>{esc(txt)}</span></div>'
                for lbl, txt in item.get("butir", [])
            )
            sub_wrap = f'<div class="cb-exam-sublist">{sub_rows}</div>' if sub_rows else ""
            body_parts.append(f"""
            <div class="cb-exam-row">
              <div class="cb-exam-num">{esc(item["nomor"])}</div>
              <div>
                <p class="cb-exam-para" style="margin-top:0;">{esc(item["pengantar"])}</p>
                {sub_wrap}
              </div>
            </div>
            """)

    html_block(f"""
    <div class="cb-exam-sheet">
      <div class="cb-exam-head">
        <div class="cb-exam-inst">{esc(kuis["institusi"])}</div>
        <div class="cb-exam-title">{esc(kuis["judul"])}</div>
        {sub_html}
      </div>
      <div class="cb-exam-warn">{esc(kuis["catatan_header"])}</div>
      {"".join(body_parts)}
    </div>
    """)


def _render_bank_soal_pg():
    """Menampilkan kumpulan soal pilihan ganda secara statis per bab atau percobaan (tanpa input jawaban/kunci/skor)."""
    bab_pilihan = st.selectbox("Pilih Bab Praktikum", ["Semua Bab"] + list(BAB), key="bs_pg_bab")
    babs_tampil = list(BAB) if bab_pilihan == "Semua Bab" else [bab_pilihan]

    for bab_nama in babs_tampil:
        qs = [(q["pertanyaan"], q["pilihan"]) for q in BANK_SOAL if q["bab"] == bab_nama]
        if not qs:
            continue
        html_block(f"""
        <div class="cb-exam-sheet">
          <div class="cb-exam-head">
            <div class="cb-exam-inst">POLITEKNIK AKA BOGOR</div>
            <div class="cb-exam-title">BANK SOAL PRAKTIK BIOORGANIK — {esc(bab_nama.upper())}</div>
            <div class="cb-exam-sub">Kumpulan Soal Pilihan Ganda ({len(qs)} Soal)</div>
          </div>
          {render_static_mcq_items(qs)}
        </div>
        """)


def bank_soal():
    catat("bank_soal")
    render_page_head(
        "🗂️ Bank Soal Praktik Bioorganik",
        "Kumpulan soal Kuis 1, Kuis II, dan soal pilihan ganda per bab berdasarkan Diktat & Laprak Kimia Bioorganik Politeknik AKA Bogor.",
    )

    tabs_bs = [
        ("KUIS-1", "📄 Kuis 1 Praktik Bioorganik (Bab I–II)"),
        ("KUIS-2", "📄 Kuis II Praktik Bioorganik (Bab III–Vitamin)"),
        ("PG", "📚 Soal Pilihan Ganda per Bab"),
    ]
    with st.container(horizontal=True, wrap=True):
        for tab_id, label in tabs_bs:
            if st.button(label, key=f"bs_tab_{tab_id}", type="primary" if s.bs_tab == tab_id else "secondary"):
                s.bs_tab = tab_id
                st.rerun()

    if s.bs_tab == "PG":
        _render_bank_soal_pg()
    else:
        aktif = next((k for k in KUIS_ARSIP if k["kode"] == s.bs_tab), KUIS_ARSIP[0])
        _render_lembar_kuis(aktif)


# ==============================================================================
# FUN LAB ZONE & ABOUT (EXISTING FEATURES PRESERVED WITH CUSTOM UI)
# ==============================================================================

def fun():
    render_page_head(
        "🎮 Fun Lab Zone",
        "Aktivitas ringan untuk memperkuat konsep Kimia Bioorganik dan memantau lencana pencapaian sesi.",
    )
    fun_tabs = ["ChemBuddy", "Horror Story", "Molecule Talks", "Achievement", "Fortune", "Mystery Lab"]
    with st.container(horizontal=True, wrap=True):
        for tab_name in fun_tabs:
            if st.button(tab_name, key=f"fun_tab_{tab_name}", type="primary" if s.fun_tab == tab_name else "secondary"):
                s.fun_tab = tab_name
                st.rerun()

    if s.fun_tab == "ChemBuddy":
        msg = (
            "Halo, aku ChemBuddy! Coba mulai dari menu Learn untuk mempelajari materi praktikum."
            if not s.aktivitas
            else "Keren! Lanjutkan belajarmu di menu Learn, siapkan alat di Practice, atau pelajari soal pada menu Bank Soal."
        )
        html_block(f"""
        <div class="cb-chat-box">
          <div class="cb-chat-avatar">🧪</div>
          <div><strong>ChemBuddy</strong><p style="margin:0.25rem 0 0;">{esc(msg)}</p></div>
        </div>
        """)

    elif s.fun_tab == "Horror Story":
        html_block('<div class="cb-card"><div class="cb-card-title">Skenario Kesalahan di Laboratorium</div><p>Budi memanaskan dietil eter secara langsung menggunakan api bunsen di meja praktikum. Apa risiko utamanya?</p></div>')
        j = st.radio("Pilih risiko:", ["Larutan membeku", "Kebakaran", "Tidak ada risiko"], index=None, key="fun_horror")
        if j:
            html_block('<div class="cb-alert cb-alert-warn"><strong>Penyebab:</strong> uap dietil eter sangat mudah terbakar. <strong>Dampak:</strong> kebakaran mendadak. <strong>Pencegahan:</strong> jangan gunakan api terbuka, kerjakan di lemari asam.</div>')

    elif s.fun_tab == "Molecule Talks":
        tokoh = {
            "Lipid": "Aku menyimpan energi tinggi (±9 kkal/g) dan tidak akur dengan air, tetapi mudah larut dalam kloroform dan eter.",
            "Amilosa": "Aku rantai lurus glukosa berikatan α-1,4 yang melingkar seperti heliks dan bisa membentuk kompleks dengan butanol.",
            "Amilopektin": "Aku polimer glukosa bercabang lewat ikatan α-1,6 yang menyusun 70–90% pati tumbuhan.",
            "Protein": "Aku tersusun dari asam amino berikatan peptida yang memberi warna ungu pada Uji Biuret.",
            "Enzim": "Aku biokatalis protein yang mempercepat reaksi dengan menurunkan energi aktivasi.",
            "Hormon": "Aku pembawa pesan kimia dari kelenjar endokrin menuju sel target lewat aliran darah.",
            "Vitamin": "Meski dibutuhkan dalam miligram atau mikrogram, peranku sebagai katalisator organik tak tergantikan.",
        }
        k = st.selectbox("Pilih karakter biomolekul", list(tokoh), key="fun_mol")
        html_block(f"""
        <div class="cb-chat-box">
          <div class="cb-chat-avatar">🧬</div>
          <div><strong>{esc(k)}</strong><p style="margin:0.25rem 0 0;">{esc(tokoh[k])}</p></div>
        </div>
        """)

    elif s.fun_tab == "Achievement":
        lencana = [
            ("First Explorer", "belajar" in s.aktivitas, "Membuka dan mempelajari materi di menu Learn"),
            ("Safety Guardian", "safety" in s.aktivitas, "Memeriksa panduan K3 & GHS di menu Safety"),
            ("Calculation Expert", "hitung" in s.aktivitas, "Menggunakan kalkulator praktikum di menu Calculate"),
            ("Bank Soal Reader", "bank_soal" in s.aktivitas, "Membuka kumpulan soal di menu Bank Soal"),
        ]
        cards = []
        for nama, ok, desc in lencana:
            badge = '<span class="cb-badge cb-badge-ok">Tercapai</span>' if ok else '<span class="cb-badge cb-badge-navy">Terkunci</span>'
            cards.append(f"""
            <div class="cb-card" style="margin-bottom:0;">
              <div class="cb-card-title">{'🏅' if ok else '🔒'} {esc(nama)} {badge}</div>
              <p class="cb-muted">{esc(desc)}</p>
            </div>
            """)
        html_block(f'<div class="cb-grid-2">{"".join(cards)}</div>')
        if {"belajar", "safety", "hitung", "bank_soal"}.issubset(s.aktivitas):
            html_block('<div class="cb-alert cb-alert-ok"><strong>🏆 Lab Champion!</strong> Seluruh lencana utama praktikum telah terbuka pada sesi ini.</div>')

    elif s.fun_tab == "Fortune":
        if st.button("🔮 Buka Chemistry Fortune", type="primary", key="fun_fortune_btn"):
            s.fun_fortune_msg = random.choice([
                "Data jujur lebih berharga daripada data cantik.",
                "Kenapa atom sulit dipercaya? Karena mereka menyusun segalanya.",
                "Kasein paling mudah mengendap di sekitar pH titik isoelektriknya (4,6).",
                "Gagal sekali di lab berarti satu variabel lagi yang berhasil kamu pahami.",
            ])
        if s.get("fun_fortune_msg"):
            html_block(f'<div class="cb-alert cb-alert-info">✨ {esc(s.fun_fortune_msg)}</div>')

    else:
        teka = [
            ("Larutan sampel protein berubah menjadi warna ungu setelah ditambah NaOH 40% dan CuSO₄ 0,5%. Uji apakah itu?", ["Biuret", "Fehling", "Akrolein"], 0, "Ion Cu²⁺ dalam suasana basa membentuk kompleks ungu dengan ikatan peptida."),
            ("Muncul bau menyengat khas setelah sampel lipid dipanaskan bersama KHSO₄. Uji apakah itu?", ["Salkowski", "Akrolein", "Ninhidrin"], 1, "KHSO₄ mendehidrasi gliserol menjadi akrolein berbau menyengat."),
        ]
        for idx, (t_, op, b, al) in enumerate(teka):
            html_block(f'<div class="cb-card" style="padding:0.95rem 1.15rem;margin-bottom:0.4rem;"><strong>Misteri {idx + 1}:</strong> {esc(t_)}</div>')
            j = st.radio(f"Jawaban Misteri {idx + 1}", op, index=None, key=f"misteri_{idx}", label_visibility="collapsed")
            if j:
                ok = j == op[b]
                cls = "cb-alert-ok" if ok else "cb-alert-err"
                html_block(f'<div class="cb-alert {cls}"><strong>{"✅ Benar!" if ok else "❌ Belum tepat."}</strong> {esc(al)}</div>')


def about():
    render_page_head(
        "ℹ️ About — Tentang ChemBio Guide",
        "Informasi identitas aplikasi, sumber pustaka resmi, dan ruang lingkup penggunaan.",
    )
    html_block("""
    <div class="cb-grid-2">
      <div class="cb-card">
        <div class="cb-card-title">🧪 Identitas Aplikasi</div>
        <p><strong>ChemBio Guide</strong> adalah media pembelajaran praktikum Kimia Bioorganik untuk mahasiswa Program Studi D-IV Nanoteknologi Pangan, <strong>Politeknik AKA Bogor</strong>.</p>
        <p class="cb-muted">Lencana aktivitas tersimpan selama sesi aktif berlangsung.</p>
      </div>
      <div class="cb-card">
        <div class="cb-card-title">📚 Sumber Materi &amp; Acuan</div>
        <ul class="cb-bullet-list">
          <li><em>Penuntun Praktik Bioorganik</em> — Candra Irawan, M.Si. &amp; Cysilia K. Hindarto, M.Farm. (Politeknik AKA Bogor, 2022).</li>
          <li>Laporan Praktikum Kimia Bioorganik sebagai acuan tujuan, prinsip, reaksi, dan format tabel pengamatan.</li>
          <li>Naskah Kuis 1 &amp; Kuis II Praktik Bioorganik Politeknik AKA Bogor sebagai acuan Bank Soal.</li>
        </ul>
      </div>
    </div>
    """)


# ==============================================================================
# CUSTOM SIDEBAR & ROUTER
# ==============================================================================

NAV_ITEMS = [
    ("Dashboard", "🏠  Dashboard", home),
    ("Learn", "📘  Learn", learn),
    ("Practice", "🥼  Practice", practice),
    ("Calculate", "🧮  Calculate", calculate),
    ("Safety", "⚠️  Safety", safety),
    ("Bank Soal", "🗂️  Bank Soal", bank_soal),
    ("Fun Lab Zone", "🎮  Fun Lab Zone", fun),
    ("About", "ℹ️  About", about),
]
PAGE_MAP = {key: fn for key, _, fn in NAV_ITEMS}

st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

with st.sidebar:
    html_block("""
    <div class="cb-brand">
      <div class="cb-brand-title">🧪 ChemBio Guide</div>
      <div class="cb-brand-sub">Kimia Bioorganik • Politeknik AKA Bogor</div>
    </div>
    <div class="cb-side-label">Navigasi Utama</div>
    """)
    for key, label, _ in NAV_ITEMS:
        if st.button(
            label,
            key=f"nav_{key}",
            type="primary" if s.page == key else "secondary",
            width="stretch",
        ):
            go_to(key)

    html_block(f"""
    <div class="cb-side-stat">
      <div class="cb-side-stat-row"><span>Percobaan</span><strong>{len(EXP)} modul</strong></div>
      <div class="cb-side-stat-row"><span>Kuis Resmi</span><strong>Kuis 1 &amp; II</strong></div>
      <div class="cb-side-stat-row"><span>Bank Soal PG</span><strong>{len(BANK_SOAL)} soal</strong></div>
      <div class="cb-side-stat-row"><span>Tes Formatif</span><strong>{len(KUIS)} soal</strong></div>
    </div>
    """)

PAGE_MAP.get(s.page, home)()
