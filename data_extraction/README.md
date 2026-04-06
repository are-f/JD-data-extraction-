# Job Description Data Extraction System

## What is Built

A batch processing system that extracts structured job information from unstructured documents (PDF, TXT, DOCX). It ingests raw job description files, intelligently splits multi-job documents into individual records, and uses Google Gemini 2.5 Flash to extract 14 standardized fields (role, company, location, skills, salary, responsibilities, etc.) into a validated Pydantic schema. Output is serialized to JSON for downstream consumption.

## Why

Job descriptions are critical for recruitment, market analysis, and skills gap identification, but exist primarily as unstructured text. Manual extraction is error-prone and doesn't scale. This system automates extraction via LLM with structured constraints, enabling reliable bulk processing and consistent schema compliance across diverse source formats and company descriptions.

## Key Design Decisions

1. **LLM-Powered Extraction**: Chose Gemini 2.5 Flash (not Claude/GPT) for speed, cost, and built-in `with_structured_output()` support that enforces schema validation at generation time. Temperature = 0 for deterministic results.

2. **Regex-Based Splitting**: Pre-processes text to detect job boundaries (headers like "About the Role", "Responsibilities") rather than relying on LLM to split—cheaper and more predictable than calling LLM twice per document.

3. **Streaming File Handling**: Accepts `BinaryIO` streams (FastAPI uploads) rather than paths—enables direct cloud storage/streaming without disk I/O.

4. **Lenient Extraction**: Schema fields default to `None`/empty lists instead of failing; rules in the prompt ("Do NOT hallucinate") prevent fabrication while allowing graceful degradation when data is absent.

5. **Pydantic Validation**: Strong typing catches malformed LLM output; `ValidationError` is caught and logged, not fatal.

## What Broke Along the Way

- **Encoding Issues**: PDFs with mixed encodings initially failed; now use `errors="ignore"` in `extract.py` for robustness.
- **PDF Encryption**: Passwords were unexpected; pipeline now specifically handles `PDFPasswordIncorrect` and `PDFEncryptionError` with user-friendly HTTP responses.
- **Multi-Job Detection**: Early splits relied on naive newline detection; regressed to 30% precision. Switched to semantic headers—precision improved to ~95% but false positives on section headings inside job descriptions remain (5-10% edge case).
- **LLM Output Drifting**: Gemini initially hallucinated fields; fixed via explicit prompt instruction "Do NOT hallucinate" and field presence checking.

## What Can Improve With More Time

1. **Hierarchical Splitting**: Current regex only detects top-level boundaries. Multi-level nesting (e.g., "Benefits" subsections) could be parsed into a nested schema if that structure proves valuable.

2. **Confidence Scoring**: Return extraction confidence per field (0–1) based on LLM logits or input signal clarity—allows downstream filtering or manual review priority.

3. **Incremental Processing**: Replace single-pass batch with streaming pipeline; emit results as they complete rather than buffering all JDs in memory.

4. **Field Post-Processing**: Normalize salary formats (extract min/max as floats), standardize location names (fuzzy match to know cities), parse date strings—currently raw as extracted.

5. **LLM Fallback Chain**: If Gemini fails, retry with Claude or GPT3.5; currently fails loudly. Graceful degradation would improve reliability.

6. **Caching**: Deterministic prompts + temperature 0 = same input always produces same output. Cache by file hash to skip re-processing identical uploads.

7. **Testing & Observability**: No tests; no structured logging beyond print statements. Unit tests for split logic, integration tests with sample JDs, and traces for latency/cost monitoring would catch regressions.

8. **Doc Type Detection**: `file_ext` detection is fragile; use magic bytes (python-magic) for robustness.
