[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/OGEOxY39)
[![Open in Visual Studio Code](https://classroom.github.com/assets/open-in-vscode-2e0aaae1b6195c2367325f4f02e2d04e9abb55f0b24a779b69b11b9e10269abc.svg)](https://classroom.github.com/online_ide?assignment_repo_id=20345535&assignment_repo_type=AssignmentRepo)
# 📘 LIWC Nano

_文本情緒比例辨識工具
---

## 🚀 Overview
LIWC Nano is a lightweight text analysis tool that identifies emotional words 
and calculates the ratio of positive and negative emotions in any text.  

---

## 🛠️ Features
- Detects positive and negative emotion words
- Calculates emotion ratios and percentages
- Supports both short texts (sentences) and long documents

---

## 📦 Environment
Python 3.13.5

---

## 🌐 Web App (static, GitHub Pages)
`index.html` is a pure HTML/JS page (no backend). It loads `dict_posemo.txt` and `dict_negemo.txt` in the browser.

Run locally:
```bash
python3 -m http.server 8000
# open http://localhost:8000
```

Embed in your own site:
```html
<iframe src="https://athenalin11.github.io/emotionratio/" width="100%" height="760" style="border:0"></iframe>
```

(An optional Streamlit version is in `app.py`: `pip install -r requirements.txt && streamlit run app.py`.)
