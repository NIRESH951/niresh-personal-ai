# NIRESH Personal AI — UI/UX Design Specification

**Design codename:** Nebula Neural — NIRESH Edition  
**Product:** NIRESH Personal AI  
**Target framework:** Streamlit  
**Design status:** Implemented Streamlit portfolio structure; continue verifying visual and responsive behavior in the browser  
**Reference:** User-provided Nebula chatbot screenshot. This document describes an original interface inspired by its layout and interaction patterns; it does not reuse Nebula's brand, logo, model names, proprietary assets, or text.

---

## 1. Product experience

The website is a company-facing personal portfolio with an optional AI assistant. The primary audience is recruiters, engineering managers and technical reviewers.

The home screen should answer four questions quickly: who Niresh is, what he builds, which technologies he has used, and where a reviewer can inspect or contact him.

Primary portfolio navigation:

1. Home and professional summary.
2. About and profile.
3. Skills.
4. Projects.
5. Experience.
6. Education.
7. Certifications.
8. Achievements.
9. Contact.

The AI Assistant and AI Lab are supporting features, not the main portfolio landing page.

The UI must accurately represent the backend. The baseline model is a local TF-IDF retrieval system. Do not label it as a generative LLM, imply live internet search, or display unsupported image/file/reasoning capabilities.

## 2. Design principles

- **Portfolio-first:** make the developer, selected work and contact/resume actions the primary experience; keep the AI assistant as a supporting feature.
- **Original identity:** use NIRESH AI / NIRESH Personal AI branding, not Nebula branding.
- **Low visual noise:** use one primary accent, one secondary accent, restrained glow, and consistent spacing.
- **Trust through transparency:** distinguish strong matches, uncertain matches, and unavailable information.
- **Privacy by default:** do not surface date of birth, government identifiers, bank details, or private contact information on the landing screen.
- **Public profile data:** Profile, Education, and Family & Friends read the committed `data/public_profile.json` file; these selected details are visible to anyone visiting the public repository/application.
- **Portfolio photo:** load `assets/profile.webp` on the Profile page and `assets/profile_avatar.webp` in the sidebar. These are public portfolio assets when the owner has approved publication.
- **Functional controls:** every visible button, card, menu item, and navigation control must perform its stated action.
- **Responsive layout:** preserve readability on laptop and smaller screens.

## 3. Visual system

### 3.1 Color tokens

| Token | Hex | Usage |
|---|---|---|
| App background | `#080B18` | Main canvas |
| Sidebar background | `#10101D` | Left navigation |
| Chat surface | `#10172A` | Main chat panel |
| Card surface | `#1A1B32` | Suggestion and content cards |
| Elevated surface | `#222238` | Composer and popovers |
| Primary purple | `#7136CA` | Main CTA and active controls |
| Deep purple | `#5925B5` | Gradient endpoint / selected state |
| Soft violet | `#B88AFF` | Secondary highlight |
| Main text | `#F5F3FF` | Headings and body copy |
| Secondary text | `#A6A7BD` | Labels and descriptions |
| Muted text | `#85879B` | Hints and metadata |
| Border | `#393354` | Card and input borders |
| Success | `#36C995` | Verified / healthy status |
| Warning | `#E7B45A` | Low-confidence / caution |
| Error | `#EF6B78` | Errors only |

Use purple as the brand accent, not as a replacement for every status color. Ensure text contrast is readable; do not use muted text for essential information.

### 3.2 Typography

- Use a clean sans-serif family such as Inter, system UI, or an available local fallback.
- Main welcome heading: approximately 30–36 px on desktop.
- Section heading: approximately 22–28 px.
- Body text: 14–16 px.
- Metadata and hints: 12–13 px, but never too faint to read.
- Use sentence case for labels; reserve uppercase for small section eyebrows.

### 3.3 Shape, spacing, and motion

- Main cards: 16–22 px corner radius.
- Buttons and input: 12–18 px corner radius.
- Use a consistent 8 px spacing scale.
- Use subtle borders and restrained shadows.
- Keep ambient purple glows behind the welcome orb and primary CTA only.
- Hover transitions should be subtle (roughly 120–200 ms); respect reduced-motion preferences where supported.
- Avoid constant pulsing, heavy blur, excessive gradients, and decorative animations that distract from reading.

## 4. Application shell

### 4.1 Desktop composition

Use a two-column layout:

- **Left sidebar:** approximately 250–290 px wide, with a compact/collapsed state.
- **Main workspace:** fills remaining width and owns the welcome screen or active conversation.
- Keep the primary portfolio calls to action prominent and show direct GitHub and LinkedIn profile links on Home.
- The main conversation area should scroll independently from the navigation when practical.

### 4.2 Sidebar structure

Top to bottom:

1. Original NIRESH AI mark and wordmark.
2. Primary **New Chat** button.
3. **Recent** heading and conversation list.
4. Navigation links:
   - AI Assistant
   - My Profile
   - Education
   - Projects
   - Certifications
   - Model Details
5. Settings and Help & Updates.
6. Compact local-model status panel at the bottom.

Sidebar behaviour:

- Active navigation receives a restrained purple highlight.
- Recent conversations show a useful short title and open the selected conversation.
- New Chat creates an empty conversation and clears the active input state.
- Provide a clear empty-state message when there are no recent conversations.
- Collapse/expand control must work and retain a usable main workspace width.
- Do not display a fake paid-plan or upgrade card unless the application has a real plan system.

### 4.3 Model status panel

Display only actual runtime state, for example:

- NIRESH Personal AI
- Local retrieval model
- Model loaded / model unavailable
- Knowledge records loaded (when count is read from the actual dataset)

Do not hardcode “17 records” if the local dataset count changes. Read the count from the loaded data.

## 5. Welcome / new-chat screen

The welcome screen is shown when a new or empty conversation is active.

### Content order

1. Small model selector/status chip showing **NIRESH Personal AI** (not an interactive model switcher unless multiple models truly exist).
2. Original neural orb or geometric AI mark.
3. Heading: **“Welcome to your personal AI copilot”**
4. Supporting copy: **“Ask about the profile, education, projects, skills, and achievements stored in the local knowledge base.”**
5. Four suggestion cards.
6. Large chat composer.

### Suggestion cards

| Card title | Suggested prompt | Icon idea |
|---|---|---|
| Explore My Profile | “Tell me about Niresh and his background.” | User |
| Academic Performance | “Summarize the available academic results.” | Graduation cap |
| Explore My Projects | “List the projects in the knowledge base.” | Folder kanban |
| Certifications | “Which certifications are recorded?” | Award |

Card interactions:

- Entire card is clickable.
- Clicking submits or pre-fills its prompt consistently.
- Use short titles and one-line descriptions.
- Cards should wrap to a two-column or single-column arrangement on narrower screens.

## 6. Chat experience

### 6.1 Message layout

- User messages align to the right or use a visually distinct user bubble.
- Assistant messages align to the left and may include the original NIRESH AI mark.
- Use readable line length and generous vertical separation.
- Preserve paragraph formatting and support code blocks where appropriate.
- Avoid overly narrow chat bubbles on desktop.

### 6.2 Composer

The bottom composer should include:

- Multi-line text input.
- Placeholder: **“Message NIRESH AI or ask about the knowledge base…”**
- Send button with an arrow icon.
- Enter-to-submit where supported; Shift+Enter should add a newline if supported by the chosen input component.
- Disabled/loading state while a request is being processed.
- Clear visible focus state.
- Optional future attachment controls only after file ingestion is implemented and secured.

Do not display decorative Files, Images, Microphone, or Reasoning controls unless those features are connected and genuinely work.

### 6.3 Retrieval transparency

For each answer, show a compact expandable details area when metadata exists:

- Matched category / record ID (avoid exposing private IDs unnecessarily).
- Similarity score, clearly labelled as a retrieval score.
- Source label from the knowledge record.
- Retrieval outcome.

Suggested status labels:

| Status | Presentation | Meaning |
|---|---|---|
| Strong match | Green/teal subtle badge | Candidate passed the calibrated high-confidence policy |
| Possible match | Amber subtle badge | Candidate is uncertain; phrase the answer cautiously or request clarification |
| Not found | Neutral badge | No supported answer was retrieved |
| Error | Red status | Model or data could not be loaded |

Do not use an arbitrary score cutoff without validating it. The configured threshold should be evaluated against held-out examples.

### 6.4 Empty and failure states

Provide distinct states for:

- No messages yet.
- Empty question submitted.
- Model file missing.
- Dataset missing or invalid.
- No reliable retrieval match.
- Unexpected inference error.

Error text should explain the next useful action without showing stack traces, local absolute file paths, or private dataset content to ordinary users.

## 7. Portfolio sections

The chat-first interface should retain dedicated portfolio pages.

### Home and About

- Display the owner's public portfolio portrait from `assets/profile.webp` when present.
- Display a compact circular avatar with a purple outline in the sidebar from `assets/profile_avatar.webp` when present.
- Load public profile fields from the committed `data/public_profile.json`.
- Verified short introduction.
- Technical skills as simple chips or grouped lists.
- Career objective only when present in the source knowledge base.
- Do not invent work experience or achievements.

### Education

- School results as compact cards.
- Semester results as a chart or simple table.
- Overall CGPA should be labelled as reported.
- Avoid exposing unnecessary personal details.

### Projects

- One card per verified project.
- Project title, short description, technologies, status, and repository/demo link only when backed by actual project data.
- Do not fabricate features, metrics, user counts, or outcomes.

### Family & Friends (public portfolio)

- Show family relationships and names from the committed public portfolio profile file.
- Show only friend display information (such as name, city, degree, or institution) after the friend has agreed to have those details included in the public portfolio.
- Do not display government IDs, bank details, passwords, or third-party phone numbers.
- This page is public when the Streamlit application is deployed publicly; make sure each displayed person has agreed to the disclosure.

### Certifications

- Certification name and provider.
- Score components as supplied and labelled accurately.
- Do not imply a downloadable certificate exists unless a certificate file is actually available.

### Model Details

- Model type: TF-IDF text retrieval.
- Training method and configured vectorizer.
- Number of valid records, dynamically loaded.
- Model load status.
- Evaluation results from the latest real evaluation output.
- Clear explanation: retrieval model, not generative LLM.

## 8. Responsive behaviour

### Wide desktop (above ~1100 px)

- Full sidebar and main chat area.
- Suggestion cards can use two or four columns depending on content width.
- Composer spans most of the conversation width with a sensible max width.

### Tablet / narrow desktop (~700–1100 px)

- Sidebar becomes collapsible or narrower.
- Suggestion cards use two columns.
- Chat content keeps a readable maximum line width.

### Mobile (below ~700 px)

- Sidebar becomes a drawer or compact navigation.
- Main workspace uses full width.
- Suggestion cards stack or use a horizontal scroll pattern.
- Composer remains visible and does not cover the last message.
- Controls retain comfortable touch targets (about 44 px).

## 9. Accessibility and usability

- Maintain WCAG-aware colour contrast for body text and essential controls.
- Use semantic headings and descriptive button labels.
- Ensure controls are keyboard reachable.
- Do not rely on colour alone for retrieval status.
- Provide visible focus rings.
- Keep animation subtle and avoid flashing.
- Make errors readable and actionable.
- Use icons alongside text for important navigation choices.

## 10. Streamlit implementation guidance

Suggested implementation approach:

- Use `st.set_page_config(layout="wide")`.
- Use `st.session_state` for current page, active conversation, messages, and recent conversation metadata.
- Use `st.cache_resource` for loading the fitted model once per app process where safe.
- Use `st.cache_data` only for deterministic data loading that is safe to cache.
- Keep prediction/retrieval logic in the backend module rather than duplicating it inside UI callbacks.
- Use modular helper functions for the sidebar, welcome view, chat view, portfolio pages, and model status.
- Use a small, scoped CSS layer for visual tokens, card surfaces, spacing, and layout.
- Avoid fragile CSS selectors tied to Streamlit's generated class names where possible.
- Use current Streamlit APIs; use `width="stretch"` or `width="content"` instead of deprecated `use_container_width`.
- Do not add arbitrary HTML/JS that bypasses Streamlit's state or security model.
- Ensure user-controlled text is rendered as text, not trusted HTML.

Suggested module organisation as the app grows:

```text
app.py
ui/
  theme.py
  sidebar.py
  welcome.py
  chat_view.py
  portfolio_views.py
  components.py
niresh_model.py
dataset/
models/
tests/
```

This is a suggested organisation; do not refactor the application solely to match it if doing so would risk a working baseline.

## 11. Functional acceptance checklist

### Shell and navigation
- [ ] Sidebar renders at desktop and narrow viewport sizes.
- [ ] Collapse/expand control works.
- [ ] New Chat starts an empty conversation.
- [ ] Navigation links open the correct section.
- [ ] Recent conversation entries reopen the correct messages.

### Welcome view
- [ ] Welcome heading and assistant identity are correct.
- [ ] Four prompt cards are visible and functional.
- [ ] Card prompts are passed to the same backend as typed questions.

### Chat
- [ ] User can submit a question.
- [ ] Empty submissions are ignored or validated.
- [ ] Chat history remains during Streamlit reruns.
- [ ] Model loading and inference errors are handled.
- [ ] Retrieval status and source are shown when available.
- [ ] Unsupported questions abstain rather than fabricating an answer.

### Identity and knowledge
- [ ] “What is your name?” identifies the assistant as NIRESH Personal AI.
- [ ] “Who is Niresh?” retrieves the owner/profile record.
- [ ] Education, project, and certification questions retrieve their corresponding records.
- [ ] Unknown personal information is not invented.

### Quality
- [ ] Desktop, tablet, and mobile layouts remain usable.
- [ ] Keyboard focus is visible.
- [ ] Text contrast is adequate.
- [ ] No decorative control is presented as a working feature.
- [ ] Automated tests pass.
- [ ] The UI has been manually checked in the browser.

## 12. Motion and performance

Use subtle animations to make the interface feel considered, not distracting:

- Fade-and-rise entrance for the main content region on navigation.
- Small upward hover movement and border emphasis on cards.
- Short hover transitions on primary buttons and project cards.
- A restrained glow on the neural orb or primary accent.
- Respect `prefers-reduced-motion: reduce`; disable non-essential motion when requested by the operating system.
- Avoid scroll hijacking, auto-playing video, continuous decorative parallax, cursor-following effects, or animations that delay access to content.

Animations should be CSS-driven and lightweight. Do not add a large animation dependency merely for hover effects.

## 13. Public profile file and photo assets

The public UI reads the following files from the repository:

```text
data/public_profile.json   # committed public portfolio profile
assets/profile.webp          # portrait used on My Profile
assets/profile_avatar.webp   # compact sidebar avatar
```

The committed `data/public_profile.json` is public and is rendered in the profile, education, and family/friends pages. The approved portrait assets are committed under `assets/`. Anyone can view, copy, or index these details. The owner has explicitly chosen to publish the email, mobile number, broad location, and postal code currently in this file. Remove any such field immediately if it should no longer be public. Never include government identity numbers, bank account details, passwords, or friends' phone numbers. The profile UI should display a graceful placeholder when an image is missing. Editing the public JSON and refreshing the app updates the profile and education views without retraining TF-IDF.

The public profile file drives the portfolio UI only. Project cards read case-study data and screenshot paths from this JSON; images render directly when present. It is separate from `dataset/personal_data.jsonl` and the fitted TF-IDF model. To make a fact available to chatbot retrieval, add an appropriate record to the private question-and-answer dataset and retrain the model. Never copy sensitive information into the chatbot dataset merely to make the UI display it.

## 14. Design status and release rule

This document is the **design specification**. It does not prove that the design has been implemented.

Move checklist items to completed only after implementation and testing. Add screenshots to the repository only after capturing the actual running application and checking that they contain no private personal information.

The goal is a professional, recruiter-friendly personal portfolio with a distinctive visual identity, restrained animation, project evidence and an optional transparent local retrieval assistant—not a visual clone of another product.
