import json
from typing import List
from pydantic import ValidationError
from schema import JobDescriptionSchema   
from langchain_core.prompts import PromptTemplate
from llm import get_structured_llm       
from extract import extract_text_from_file     
from split import split_job_descriptions   

prompt = PromptTemplate(
    input_variables=["job_text"],
    template="""You are an expert information extraction system specializing in recruitment data.

Extract structured information from the job description below. Return ONLY a valid JSON object.

### Instructions:
1. Extract all relevant fields from the text
2. If a field is missing, use null (not a string)
3. Keep skills concise (1-3 words each)
4. Extract exact salary text as written
5. Do NOT hallucinate or invent data

### Expected JSON Output:
{{
  "role": "Senior Software Engineer",
  "company_name": "Tech Corp",
  "location": "Remote",
  "seniority_level": "Senior",
  "employment_type": "Full-time",
  "required_skills": ["Python", "AWS", "Docker"],
  "preferred_skills": ["Kubernetes"],
  "experience_required": "5+ years",
  "salary_range": "$150k-$200k",
  "currency": "USD",
  "job_description_summary": "Summary here...",
  "key_responsibilities": ["Lead team", "Design systems"],
  "education_required": "Bachelor's",
  "posted_date": null
}}

### Job Description:
{job_text}
""",
)


def callone(file_object) -> List[JobDescriptionSchema]:
    """
    Process multiple job descriptions from a single file
    """

    text = extract_text_from_file(file_object)
    if not text:
        raise ValueError("Failed to extract text from file.")
    # Step 1: Split JDs
    job_descriptions = split_job_descriptions(text)
    print(f"Detected {len(job_descriptions)} job descriptions")
    llm = get_structured_llm(JobDescriptionSchema)
    results: List[JobDescriptionSchema] = []
    # Step 2: Process each JD
    for idx, jd in enumerate(job_descriptions):
        print(f"Processing JD {idx+1}/{len(job_descriptions)}...")
        formatted_prompt = prompt.format(job_text=jd)
        try:
            result: JobDescriptionSchema = llm.invoke(formatted_prompt)  # type: ignore
            results.append(result)
        except ValidationError as ve:
            print(f"[ERROR] Validation failed for JD {idx+1}: {ve}")
        except Exception as e:
            print(f"[ERROR] LLM failed for JD {idx+1}: {e}")
    return results