import re
from typing import List

# 1. Compile the regex ONCE at the module level. 
# Compiling caches the regex state machine, making it much faster 
# to execute when you run this function across multiple files.
JD_START_PATTERN = re.compile(
    r'\n\s*(?:About the Role|About the Job|Job Description|Role Description|Position Overview|What you[\'’]ll do|Responsibilities)\b',
    re.IGNORECASE
)

def split_job_descriptions(text: str) -> List[str]:
    """
    Efficiently split large text into individual job descriptions 
    using regex index mapping to avoid intermediate memory allocation.
    """
    # 2. finditer() returns an iterator of match objects (which contain indices)
    matches = list(JD_START_PATTERN.finditer(text))
    
    # If no headers are found, evaluate the whole text as one chunk
    if not matches:
        cleaned = text.strip()
        return [cleaned] if len(cleaned) > 300 else []

    jds = []
    
    # 3. Check for any valid introductory text before the first JD header
    first_chunk = text[:matches[0].start()].strip()
    if len(first_chunk) > 300:
        jds.append(first_chunk)
        
    # 4. Slice the original text directly using the start indices
    for i in range(len(matches)):
        start_idx = matches[i].start()
        
        # The end of this chunk is the start of the next match, 
        # or the end of the document if it's the last match.
        end_idx = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        
        chunk = text[start_idx:end_idx].strip()
        
        if len(chunk) > 300:
            jds.append(chunk)
            
    return jds