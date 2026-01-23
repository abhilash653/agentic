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

This is the image path: /{{#1767919010043.submission_type#}}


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
- **Cultural Markers**: symbols, festivals, traditional items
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