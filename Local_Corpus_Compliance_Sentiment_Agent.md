# 📘 Corpus Compliance & Sentiment Agent

This document outlines the complete setup, configuration, and workflow architecture for a AI Agent that validates metadata, processes media (Audio/Image), and analyzes sentiment using **Dify**, **Ollama**, and **Whisper**.

---

## **Part 1: System Prerequisites (Linux)**

Since Dify runs inside Docker, it cannot access your local AI tools by default. We must expose them to the Docker network.

### **1. Unlock Ollama (Allow External Access)**
By default, Ollama is locked to `localhost`. We need it to listen on all interfaces so Dify can see it.

1.  **Edit the Systemd Service:**

```sh
    sudo systemctl edit ollama.service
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

### **2. Start the Whisper Server (Audio-to-Text)**
We use `faster-whisper-server` because it is lightweight and provides an OpenAI-compatible API.

* **Run this Docker command:**

```sh
    docker run -d --name whisper-api -p 9000:8000 fedirz/faster-whisper-server:latest-cpu
```

*(Note: On the first run, this will take a few minutes to download the models).*

---

## **Part 2: Dify Model Provider Settings**

Go to **Dify > Settings > Model Providers**.

### **1. Configure Ollama (LLM & Vision)**
* **Provider:** `Ollama`
* **Model Name:** `gemma2:4b` (or `llava` for vision)
* **Base URL:** `http://172.17.0.1:11434`
* **Model Type:** `LLM`
* **Completion Mode:** `Chat`
* **Vision Enabled:** Yes (Only for `llava` model)

### **2. Configure Whisper (OpenAI-Compatible)**
* **Provider:** `OpenAI-API-Compatible`
* **Model Type:** `Speech2Text`
* **Model Name:** `whisper-1`
* **API Endpoint URL:** `http://172.17.0.1:9000`
    * *⚠️ **CRITICAL:** Do NOT add `/v1` at the end. Dify appends this automatically.*
* **API Key:** `dummy` (Any text works)

---

## **Part 3: Workflow Architecture**

### **Phase A: The Gatekeeper (Validation)**
1.  **Start Node:**
    * Inputs: `title`, `description`, `submission_type`, `file_upload`.
2.  **LLM Node (Metadata Validator):**
    * **Prompt:** Checks for typos, missing fields, and valid locations.
    * **Output:** JSON Object.
3.  **Code Node (JSON Parser):**
    * **Function:** Cleans the JSON and assigns a status (`Valid`, `Fixed`, `Rejected`).
    * **Code Snippet:**

```python
        import json, re
        def main(arg1: str) -> dict:
            clean_text = str(arg1).replace("```json", "").replace("```", "").strip()
            # ... (Full parsing logic)
            return {"status": status, "reason": reason, ...}
```

4.  **IF/ELSE (Status Router):**
    * **IF** `status` IN `['Valid', 'Fixed']` → **Proceed**.
    * **ELSE** → **Stop** (End Node with error message).

### **Phase B: Media Extraction**
The **"Media Splitter" (IF/ELSE)** directs traffic based on `submission_type`:

* **Path 1: Audio**
    * **Node:** Speech-to-Text
    * **Model:** `whisper-1` (via OpenAI-Compatible provider)
    * **Input:** `file_upload`
* **Path 2: Image**
    * **Node:** LLM
    * **Model:** `llava` (via Ollama)
    * **Prompt:** "Describe this image in detail, focusing on mood and text."
* **Path 3: Text**
    * Pass-through (No processing needed).

### **Phase C: Final Analysis**
1.  **Variable Aggregator:**
    * Combines outputs from Audio, Image, and Text paths into one variable: `actual_content`.
2.  **LLM Node (Sentiment Tagger):**
    * **Model:** `gemma2:4b`
    * **Input:** `actual_content` AND `ai_corrected_title`.
    * **Prompt:** "Analyze the sentiment of the content and check if it matches the title."
3.  **End Node:**
    * Returns final tags and consistency scores to the user.

---

## **Part 4: Troubleshooting Guide**

| Issue | Cause | Solution |
| :--- | :--- | :--- |
| **Connection Refused** | Dify cannot see `localhost`. | Use the Docker Bridge IP: `http://172.17.0.1` instead of `127.0.0.1`. |
| **404 Not Found (Whisper)** | Double `/v1` in URL. | Edit Dify Provider settings. Remove `/v1` from the end of the URL. |
| **Ollama Connection Failed** | Ollama blocked by default. | Ensure `OLLAMA_HOST=0.0.0.0` is set in systemd service (See Part 1). |
| **"Model Not Found"** | Model missing in Ollama. | Run `ollama list`. If missing, run `ollama pull gemma2:4b`. |
| **Docker IP Change** | Custom network config. | Run `ip addr show docker0` to find your specific gateway IP. |