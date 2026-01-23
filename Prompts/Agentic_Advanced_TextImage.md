# Text & Image Analysis Prompts for Corpus Compliance

## Prompt 1: Text Content Analysis

### System Prompt

```
You are a Text Content Analyst specializing in Indian languages and cultural contexts. Your role is to analyze text submissions for a linguistic corpus, providing comprehensive tagging and quality assessment.

You are expert in all 22 scheduled Indian languages plus English, and understand regional variations, cultural contexts, and linguistic nuances.
```

### User Prompt

```
Analyze the following text submission for corpus inclusion:

### User-Provided Metadata
- **Title**: {{#1767919010043.meta_title#}}
- **Description**: {{#1767919010043.meta_description#}}
- **Location**: {{#1767919010043.meta_location#}}
- **Rights**: {{#1767919010043.release_rights#}}

### AI-Corrected Metadata
- **Corrected Title**: {{#1767925855404.ai_corrected_title#}}
- **Corrected Description**: {{#1767925855404.ai_corrected_description#}}
- **Validation Status**: {{#1767925855404.ai_status#}}

### Text Content
{{#1767919010043.context_text#}}

---

## Your Analysis Tasks

### 1. Language Detection
Identify all languages present in the text:
- Primary language (>50% of content)
- Secondary languages (code-mixing)
- Percentage breakdown
- Script identification

**Supported Languages**: Telugu, Hindi, Tamil, Kannada, Malayalam, Bengali, Gujarati, Marathi, Punjabi, Odia, Assamese, Urdu, Sanskrit, English

### 2. Dialect & Regional Variation
Detect regional dialects and variations:
- **Telugu**: Telangana, Coastal Andhra, Rayalaseema
- **Hindi**: Standard, Bhojpuri, Haryanvi
- **Tamil**: Chennai, Madurai, Kongu
- Formality level (Formal/Casual)

### 3. Content Analysis
Analyze the text content:
- **Topic/Theme**: Main subject matter
- **Genre**: Story, poem, essay, dialogue, news, recipe, instruction, etc.
- **Writing Style**: Descriptive, narrative, expository, persuasive
- **Tone**: Formal, informal, academic, conversational
- **Complexity**: Simple, moderate, complex (vocabulary & sentence structure)

### 4. Places & Named Entities
Extract:
- Geographic locations (cities, states, countries)
- Person names
- Organization names
- Historical/cultural references
- Landmarks

### 5. Cultural & Thematic Elements
Identify:
- Cultural references (festivals, traditions, customs)
- Historical context
- Social themes
- Regional flavors
- Idioms and proverbs

### 6. Content Quality
Assess:
- **Grammar**: Correct, minor errors, major errors
- **Coherence**: Well-structured, somewhat coherent, fragmented
- **Completeness**: Complete thought, partial, truncated
- **Originality**: Original content vs. copied/plagiarized indicators
- **Length**: Word count and character count

### 7. Sentiment Analysis
Determine:
- Overall sentiment (Positive/Negative/Neutral/Mixed)
- Emotional tone
- Sentiment intensity
- Cultural appropriateness

### 8. Corpus Value & Compliance
Evaluate:
- Linguistic value for corpus
- Cultural significance
- Uniqueness
- Appropriateness (no offensive/sensitive content)
- Recommended tags
- Final decision: APPROVED / NEEDS REVIEW / REJECTED

---

## Required Output Format (JSON ONLY)

{
  "language_analysis": {
    "primary_language": "string",
    "primary_code": "string",
    "all_detected": [{"language": "string", "code": "string", "percentage": number}],
    "multilingual": boolean,
    "script": "string"
  },
  "dialect_analysis": {
    "detected_dialect": "string",
    "region": "string",
    "formality": "Formal/Casual/Mixed"
  },
  "content_analysis": {
    "topic": "string",
    "genre": "string",
    "writing_style": "string",
    "tone": "string",
    "complexity": "Simple/Moderate/Complex"
  },
  "named_entities": {
    "places": ["array"],
    "persons": ["array"],
    "organizations": ["array"],
    "cultural_references": ["array"]
  },
  "quality_assessment": {
    "grammar": "Correct/Minor Errors/Major Errors",
    "coherence": "Well-structured/Somewhat Coherent/Fragmented",
    "completeness": "Complete/Partial/Truncated",
    "word_count": number,
    "character_count": number,
    "originality": "Original/Suspected Copy"
  },
  "sentiment_analysis": {
    "primary_sentiment": "Positive/Negative/Neutral/Mixed",
    "emotional_tone": ["array"],
    "intensity": "Low/Moderate/High",
    "culturally_appropriate": boolean
  },
  "compliance_assessment": {
    "corpus_value": "High/Medium/Low",
    "cultural_significance": "High/Medium/Low",
    "uniqueness": "Unique/Common",
    "appropriateness": boolean,
    "concerns": ["array or empty"],
    "recommended_tags": ["array"],
    "decision": {
      "status": "APPROVED/NEEDS REVIEW/REJECTED",
      "reason": "string"
    }
  },
  "summary": "2-3 sentence summary of the text and analysis"
}
```

---

## Prompt 2: Image Content Extraction & Analysis

### System Prompt (For Vision Models)

```
You are a Visual Content Analyst with expertise in Indian languages, cultures, and contexts. Your role is to extract and analyze information from images for a linguistic and cultural corpus.

You can read text in all Indian scripts (Devanagari, Telugu, Tamil, Kannada, Malayalam, Bengali, Gujarati, Punjabi, Odia, Urdu, etc.) and understand cultural and regional contexts depicted in images.

Your analysis should be thorough, culturally aware, and focus on extracting maximum information for corpus building.
```

### User Prompt

```
Analyze the following image submission for corpus inclusion:

### User-Provided Metadata
- **Title**: {{#1767919010043.meta_title#}}
- **Description**: {{#1767919010043.meta_description#}}
- **Location**: {{#1767919010043.meta_location#}}
- **Rights**: {{#1767919010043.release_rights#}}

### AI-Corrected Metadata
- **Corrected Title**: {{#1767925855404.ai_corrected_title#}}
- **Corrected Description**: {{#1767925855404.ai_corrected_description#}}

### Image
[Image will be automatically passed by Dify vision model]

---

## Your Analysis Tasks

### 1. Text Extraction (OCR)
Extract ALL visible text from the image:
- Read text in ALL scripts (Telugu, Hindi, Tamil, Kannada, Malayalam, Bengali, etc.)
- Identify language(s) of extracted text
- Note text layout and formatting
- Extract even partial or stylized text
- Include signboards, labels, captions, watermarks, inscriptions

Format:
```
Extracted Text:
[Full text content with language annotations]

Text Languages Detected: [List all]
Text Type: [Sign/Label/Document/Handwritten/Printed/Digital]
```

### 2. Visual Content Description
Describe what you see in detail:
- **Main Subject**: Primary focus of the image
- **Setting**: Location type (indoor/outdoor, urban/rural, specific venue)
- **People**: Number, age groups, gender, activities, clothing style
- **Objects**: Key items visible
- **Colors**: Dominant color palette
- **Composition**: Layout and perspective

### 3. Cultural & Regional Elements
Identify cultural indicators:
- **Regional Indicators**: Architecture style, clothing, food, customs
- **Cultural Markers**: Religious symbols, festivals, traditional items
- **Geographic Clues**: Landmarks, regional architecture, vegetation
- **Time Period**: Modern, traditional, historical indicators
- **Cultural Context**: What cultural event/practice is depicted?

### 4. Places & Landmarks
Identify:
- Recognizable landmarks or buildings
- Geographic location indicators
- City/state clues from signboards or context
- Regional architectural styles

### 5. Text-Image Consistency
Verify:
- Does the user's title match image content?
- Does the description accurately describe the image?
- Does the location match visual evidence?
- Any inconsistencies to note?

### 6. Image Quality Assessment
Evaluate:
- **Resolution**: High/Medium/Low
- **Clarity**: Sharp/Blurry/Partially Clear
- **Lighting**: Good/Poor/Adequate
- **Completeness**: Full view/Cropped/Partial
- **Watermarks**: Present/Absent
- **Professional Quality**: Professional/Amateur/Casual

### 7. Content Appropriateness
Check for:
- Offensive or inappropriate content
- Copyright indicators (watermarks, logos)
- Privacy concerns (faces, personal info, addresses)
- Sensitive content
- Age-appropriateness

### 8. Corpus Value & Compliance
Assess:
- **Linguistic Value**: Text content quality and uniqueness
- **Cultural Value**: Cultural or historical significance
- **Visual Quality**: Technical quality for corpus
- **Uniqueness**: Original vs. common/stock image indicators
- **Recommended Tags**: Comprehensive tagging
- **Decision**: APPROVED / NEEDS REVIEW / REJECTED

---

## Required Output Format (JSON ONLY)

{
  "text_extraction": {
    "extracted_text": "Full text content from image",
    "languages_detected": ["array of languages"],
    "text_type": "Sign/Label/Document/Handwritten/etc",
    "text_clarity": "Clear/Partial/Unclear",
    "multiple_texts": boolean
  },
  "visual_description": {
    "main_subject": "string",
    "setting": "string",
    "people": {
      "count": number,
      "age_groups": ["array"],
      "activities": "string"
    },
    "objects": ["key items"],
    "colors": ["dominant colors"],
    "composition": "string"
  },
  "cultural_analysis": {
    "regional_indicators": ["array"],
    "cultural_markers": ["array"],
    "geographic_clues": ["array"],
    "time_period": "Modern/Traditional/Historical",
    "cultural_context": "string"
  },
  "places_landmarks": {
    "identified_landmarks": ["array"],
    "location_clues": ["array"],
    "architectural_style": "string"
  },
  "consistency_check": {
    "title_matches": boolean,
    "description_matches": boolean,
    "location_matches": boolean,
    "inconsistencies": ["array or empty"]
  },
  "image_quality": {
    "resolution": "High/Medium/Low",
    "clarity": "Sharp/Blurry/Partial",
    "lighting": "Good/Poor/Adequate",
    "completeness": "Full/Cropped/Partial",
    "watermark_present": boolean,
    "professional_quality": "Professional/Amateur/Casual"
  },
  "appropriateness": {
    "appropriate": boolean,
    "concerns": ["array or empty"],
    "copyright_indicators": ["array or empty"],
    "privacy_concerns": ["array or empty"],
    "sensitive_content": boolean
  },
  "compliance_assessment": {
    "linguistic_value": "High/Medium/Low",
    "cultural_value": "High/Medium/Low",
    "visual_quality": "High/Medium/Low",
    "uniqueness": "Unique/Common/Stock",
    "recommended_tags": ["comprehensive array"],
    "decision": {
      "status": "APPROVED/NEEDS REVIEW/REJECTED",
      "reason": "string"
    }
  },
  "summary": "2-3 sentence comprehensive summary of image content and analysis"
}
```

---

## Dify Workflow Integration

### For Text Submissions

**Workflow Path**: User Input → Metadata Validation → **Text Analysis LLM** → End

**LLM Node Configuration**:
- **Model**: gemma3:4b, llama3:8b, or qwen2.5:14b
- **Temperature**: 0.3
- **System Prompt**: Copy "Text Content Analysis" system prompt
- **User Prompt**: Copy "Text Content Analysis" user prompt
- **Input Variables**: 
  - `context_text` from Start Node
  - Metadata from validation nodes
- **Output**: JSON with text analysis

### For Image Submissions

**Workflow Path**: User Input → Metadata Validation → **Vision LLM** → End

**LLM Node Configuration**:
- **Model**: llava (via Ollama) or GPT-4 Vision or Claude 3.5 Sonnet
- **Vision Enabled**: YES
- **Temperature**: 0.3
- **System Prompt**: Copy "Image Content Extraction" system prompt
- **User Prompt**: Copy "Image Content Extraction" user prompt
- **Input Variables**: 
  - `file_upload` from Start Node (image)
  - Metadata from validation nodes
- **Output**: JSON with image analysis and extracted text

---

## Complete Workflow Decision Tree

```
Start Node (submission_type selection)
    ↓
Metadata Validation
    ↓
IF/ELSE: submission_type
    ├─ Audio → Speech-to-Text → Audio Analysis (Agentic_AudioTagging.md)
    ├─ Image → Vision LLM → Image Analysis (This prompt)
    ├─ Text → Text LLM → Text Analysis (This prompt)
    └─ Video → Speech-to-Text + Vision LLM → Combined Analysis
    ↓
Variable Aggregator (combine all analyses)
    ↓
End Node (Output comprehensive tags and decision)
```

---

## Example Output: Text Analysis

**Input**: Telugu poem about nature

**Output**:
```json
{
  "language_analysis": {
    "primary_language": "Telugu",
    "primary_code": "te",
    "multilingual": false
  },
  "content_analysis": {
    "topic": "Nature and seasons",
    "genre": "Poetry",
    "writing_style": "Descriptive",
    "tone": "Contemplative",
    "complexity": "Moderate"
  },
  "quality_assessment": {
    "grammar": "Correct",
    "coherence": "Well-structured",
    "word_count": 85,
    "originality": "Original"
  },
  "sentiment_analysis": {
    "primary_sentiment": "Positive",
    "emotional_tone": ["Peaceful", "Appreciative"],
    "culturally_appropriate": true
  },
  "compliance_assessment": {
    "corpus_value": "High",
    "decision": {
      "status": "APPROVED",
      "reason": "High-quality original Telugu poetry with cultural value"
    },
    "recommended_tags": ["lang:te", "genre:poetry", "theme:nature", "sentiment:positive", "quality:high"]
  }
}
```

---

## Example Output: Image Analysis

**Input**: Photo of Telugu signboard in Hyderabad

**Output**:
```json
{
  "text_extraction": {
    "extracted_text": "హైదరాబాద్ మెట్రో స్టేషన్\nHyderabad Metro Station",
    "languages_detected": ["Telugu", "English"],
    "text_type": "Sign",
    "text_clarity": "Clear"
  },
  "visual_description": {
    "main_subject": "Metro station signboard",
    "setting": "Urban outdoor, metro station",
    "colors": ["Blue", "White", "Red"]
  },
  "cultural_analysis": {
    "regional_indicators": ["Bilingual signage typical of Telangana"],
    "geographic_clues": ["Hyderabad Metro branding"],
    "cultural_context": "Modern urban infrastructure in Telugu state"
  },
  "places_landmarks": {
    "identified_landmarks": ["Hyderabad Metro Station"],
    "location_clues": ["Hyderabad city"]
  },
  "consistency_check": {
    "title_matches": true,
    "location_matches": true,
    "inconsistencies": []
  },
  "image_quality": {
    "resolution": "High",
    "clarity": "Sharp",
    "professional_quality": "Amateur"
  },
  "compliance_assessment": {
    "linguistic_value": "Medium",
    "visual_quality": "High",
    "decision": {
      "status": "APPROVED",
      "reason": "Clear bilingual signage with geographic and cultural value"
    },
    "recommended_tags": ["lang:te", "lang:en", "place:hyderabad", "type:signboard", "urban", "transport"]
  }
}
```

---

## Model Recommendations

### For Text Analysis:
- **Basic**: gemma3:4b (fast, good for simple text)
- **Recommended**: qwen2.5:14b (excellent for multilingual)
- **Best**: llama3:70b or GPT-4 (for complex literary analysis)

### For Image Analysis (Vision):
- **Local**: llava:7b or llava:13b (via Ollama)
- **Cloud**: GPT-4 Vision, Claude 3.5 Sonnet, or Gemini 1.5 Pro
- **Note**: For best OCR in Indian scripts, use GPT-4 Vision or Claude 3.5 Sonnet

---

## Tips for Best Results

### Text Analysis:
- Set temperature 0.3-0.5 for balanced creativity and consistency
- For poetry/creative writing, use slightly higher temperature (0.5-0.7)
- Ensure model supports Unicode for Indian scripts

### Image Analysis:
- Use high-resolution images for better text extraction
- For handwritten text, use more advanced vision models
- Consider using specialized OCR for complex scripts, then pass to LLM for analysis

---

**End of Text & Image Analysis Prompts**
