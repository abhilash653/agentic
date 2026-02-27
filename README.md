# 📘 Corpus Compliance Agent

This document outlines the setup, configuration, and workflow architecture for the **Corpus Compliance Agent**. This agent validates metadata, processes media (Audio/Image), and analyzes sentiment using **Dify** (Logic & Orchestration) and **LLMs** (Local & Cloud). 

**Note:** This workflow is currently in the alpha stage and will be tested extensively to evaluate the performance of different models within the workflow. As part of incorporating AI-based review processes for Corpus Reviews, it will operate in addition to the existing Basic Machine Validation and subsequent Human review processes.

Future releases are planned to incorporate deeper contextual analysis of submissions, enabling automated refinement and correction of submitted metadata fields (Title, Description, Location, and Release Rights).

All AI-based reviews will be clearly tagged as AI-assisted review, in addition to the existing review classifications.
---

## **Part 1: System Prerequisites (Linux)**

Since Dify runs inside Docker, it cannot access your local AI tools (like Ollama) by default on `localhost`. You must expose them to the Docker network.

### **1. Unlock Ollama (Allow External Access)**
By default, Ollama is locked to `127.0.0.1`. We need it to listen on all interfaces (`0.0.0.0`) so the Dify container can communicate with it.

1.  **Edit the Systemd Service:**

```sh
    sudo systemctl edit ollama.service
```

```text
sudo: a terminal is required to read the password; either use the -S option to read from standard input or configure an askpass helper
sudo: a password is required
```

2.  **Add the Environment Variable:**
    Paste this exactly into the editor window:

```ini
    [Service]
    Environment="OLLAMA_HOST=0.0.0.0"
```

3.  **Apply & Restart:**

```sh
    sudo systemctl daemon-reload
    sudo systemctl restart ollama
```

```text
sudo: a terminal is required to read the password; either use the -S option to read from standard input or configure an askpass helper
sudo: a password is required
sudo: a terminal is required to read the password; either use the -S option to read from standard input or configure an askpass helper
sudo: a password is required
```

---

## **Part 2: Dify Model Provider Settings**

Go to **Dify > Settings > Model Providers**.

### **1. Configuring Local Models (Ollama)**
To use local models (like `gemma2`, `llama3`, `llava`) within Dify:

*   **Provider:** `Ollama`
*   **Model Name:** Enter the exact model tag you pulled (e.g., `gemma2:4b`).
*   **Base URL:**
    *   **Do NOT use** `localhost` or `127.0.0.1` (this refers to the container itself).
    *   **Use the Docker Bridge IP:** `http://172.17.0.1:11434`
    *   *Alternatively, on valid setups:* `http://host.docker.internal:11434`
*   **Model Type:** Select `LLM` (for text) or ensure `Vision` is enabled for image models.

### **2. Configuring Audio Models (ASR)**
This agent requires an Audio-to-Text capability. You can connect any supported provider in Dify.

*   **Provider:** Choose your preferred provider (e.g., **Google / Gemini**, **OpenAI**, etc.).
*   **Model Type:** `Speech2Text`.
*   **Setup:** Follow the on-screen instructions in Dify to enter your API Key for the chosen provider.
    *   *Note: This workflow logic handles audio processing via the configured model.*

---

## **Part 3: Workflow Architecture**

The agent follows a structured pipeline to validate and analyze submissions.

### **Phase A: The Gatekeeper (Validation)**
Before any processing, the agent validates the input.
1.  **Start Node:** Collects specific metadata (`title`, `description`, `location`, `rights`).
2.  **LLM Validator:** Checks for typos, missing fields, and logical consistency.
3.  **Router:**
    *   If **Valid/Fixed:** Proceeds to processing.
    *   If **Rejected:** Stops immediately with an error reason.

### **Phase B: Media Extraction & Routing**
The workflow directs traffic based on the `submission_type`:

*   **Audio Path:**
    *   **Action:** Uses the connected **ASR Model** through the ASR node to transcribe audio.
    *   **Output:** Transcribed text with STT and Speaker Diarization.
*   **Image Path:**
    *   **Action:** Uses a **Local Vision Model** (via Ollama) to analyze the image.
    *   **Prompt:** extracting text, describing visual elements, and mood.
*   **Text Path:**
    *   **Action:** direct pass-through for analysis.

### **Phase C: Final Analysis**
1.  **Aggregator:** Combines the "Original Content" (extracted from Audio/Image/Text) with the "Corrected Metadata".
2.  **Sentiment Tagger:** Uses a **Local LLM** to:
    *   Analyze the sentiment (Positive/Negative/Neutral).
    *   Verify consistency between the Title and the Content.
3.  **Output:** Returns the final validation status, tags, and consistency report.

---

## **Part 4: Troubleshooting Guide**

| Issue | Cause | Solution |
| :--- | :--- | :--- |
| **Connection Refused** | Dify cannot see `localhost`. | Use the Docker Bridge IP: `http://172.17.0.1` instead of `127.0.0.1`. |
| **"Model Not Found"** | Model missing in Ollama. | Run `ollama list`. If missing, run `ollama pull <model_name>`. |
| **Docker IP Change** | Custom network config. | Run `ip addr show docker0` to find your specific gateway IP. |