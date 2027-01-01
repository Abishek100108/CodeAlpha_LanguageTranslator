🌐 Language Translation Tool

A multi-language translation web application built with **Python**, **Streamlit**, **`deep-translator`**, and **`gTTS`** as part of **Task 1 of the CodeAlpha AI Internship**.

![App Screenshot](CodeAlpha%20language%20translation%20tool.png)

## ✨ Features
- **Dual-Engine Translation with Automatic Fallback:** Uses **Google Translate** as the primary engine and automatically falls back to **MyMemory** if a request fails or hits rate limits.
- **Robust Locale Mapping:** Handles MyMemory's strict regional locale codes (e.g., `en-GB`, `ta-IN`) with normalized input sanitization to prevent unsupported-language errors.
- **Auto-Detect Source Language:** Supports automatic source language detection as well as manual language selection.
- **Text-to-Speech (TTS):** Generates and plays back audio of the translated text directly in the browser using `gTTS`.
- **Clean, Copy-Ready UI:** Displays real-time character counts, active engine indicators, and copyable output inside a responsive two-column Streamlit interface.

## 🛠️ Tech Stack
- **Language:** Python 3.x
- **Framework:** Streamlit
- **Translation Engines:** `deep-translator` (Google Translator & MyMemory Translator)
- **Audio Synthesis:** `gTTS` (Google Text-to-Speech)

## 🚀 How to Run Locally

1. **Clone the repository**
   ```bash
   git clone [https://github.com/Abishek100108/CodeAlpha_LanguageTranslator.git](https://github.com/Abishek100108/CodeAlpha_LanguageTranslator.git)
   cd CodeAlpha_LanguageTranslator
