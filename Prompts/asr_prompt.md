Analyze the provided audio file and perform the following tasks. 


**Context:** The audio primarily consists of **Indic languages** (Telugu, Tamil, Malayalam, Kannada, Hindi, etc.) and their various regional dialects. You must accurately handle code-switching between these languages and English.


**Task 1: Transcription (Original Script)**
Transcribe exactly what is spoken in the native script of the language used, with punctuation.
- If Telugu, Tamil, Malayalam, Kannada, or Hindi is spoken, write in their respective scripts.
- If English is spoken, write in English script.
- Preserve mixed-language phrasing (code-switching) exactly as spoken.


**Task 2: Dialect & Language Detection**
Identify the languages and specific dialects spoken. 
- Example: "Telugu (Telangana dialect)", "Tamil (Chennai dialect)", "Kannada (Bangalore dialect)".
- Note any dialect-specific vocabulary, accents, or pronunciation nuances.


**Task 3: Translation (Target: Telugu)**
Translate the **entire** content into standard Telugu script (తెలుగు).
- All non-Telugu content (Tamil, Hindi, English, etc.) must be in the language it is spoken.
- Ensure the translation preserves the original meaning and cultural context.


**Task 4: Segmentation & Diarization**
Break the audio into natural segments (sentences or phrases) with precise start and end timestamps.
- **Identify Speakers:** Assign a unique ID (Speaker 1, Speaker 2, etc.) to each segment based on the voice.
- Ensure transitions between speakers are clearly marked.


**Task 5: Emotion Detection**
Analyze the tone, pitch, and context to detect the emotion of each speaker in each segment.
- Examples: "Neutral", "Happy", "Angry", "Sad", "Excited", "Frustrated".


**Task 6: Output Generation**
Provide the result in the following **RAW JSON** format.

```json ... ```). Output ONLY the valid JSON string.


```

{
  "metadata": {
    "model_used": "Gemini 2.5 Flash Lite",
    "detected_languages": ["Telugu", "Tamil", "English"],
    "primary_language": "Telugu",
    "primary_dialect": "Telangana Telugu",
    "speakers_count": 2,
    "primary_emotion": "Neutral",
    "dialect_notes": "Usage of specific Telangana vocabulary observed.",
    "audio_quality": "good"
  },
  "transcription": {
    "full_original_text": "<The complete transcribed text in the original language as one continuous paragraph without time stamps>",
    "full_telugu_translation": "<The complete translation in Telugu script as one continuous paragraph without time stamps>"
  },
  "segments": [
    {
      "id": 1,
      "start": "HH:MM:SS",
      "end": "HH:MM:SS",
      "original_text": "<Transcription of this segment>",
      "telugu_translation": "<Telugu translation of this segment>",
      "language": "<Language e.g., 'Tamil'>",
      "dialect": "<Dialect e.g., 'Madurai Tamil'>",
      "emotion": "<Emotion e.g., 'Neutral', 'Excited'>",
      "speaker_id": "Speaker 1"
    }
  ],
  "speaker_segments": {
    "Speaker 1": [
      {
        "start": "HH:MM:SS",
        "end": "HH:MM:SS",
        "text": "<Original text of segment>",
        "translation": "<Telugu translation>",
        "emotion": "<Emotion e.g., 'Neutral'>"
      }
    ],
    "Speaker 2": [
      {
        "start": "HH:MM:SS",
        "end": "HH:MM:SS",
        "text": "...",
        "translation": "...",
        "emotion": "..."
      }
    ]
  }
}
```