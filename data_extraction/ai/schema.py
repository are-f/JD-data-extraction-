from typing import List, Optional
from pydantic import BaseModel, Field

class JobDescriptionSchema(BaseModel):
    
    role: Optional[str] = Field(
        default=None,
        description="Job title or role (e.g., Data Scientist, Software Engineer)"
    )
    
    company_name: Optional[str] = Field(
        default=None,
        description="Name of the company offering the job"
    )
    
    location: Optional[str] = Field(
        default=None,
        description="Job location (city, country, or remote)"
    )
    
    seniority_level: Optional[str] = Field(
        default=None,
        description="Seniority level (e.g., Intern, Junior, Mid-level, Senior, Lead)"
    )
    
    employment_type: Optional[str] = Field(
        default=None,
        description="Type of employment (e.g., Full-time, Part-time, Contract, Internship)"
    )
    
    required_skills: List[str] = Field(
        default_factory=list,
        description="List of required technical and soft skills (e.g., Python, SQL, Communication)"
    )
    
    preferred_skills: List[str] = Field(
        default_factory=list,
        description="List of preferred or optional skills"
    )
    
    experience_required: Optional[str] = Field(
        default=None,
        description="Years or level of experience required (e.g., 2+ years, Fresher)"
    )
    
    salary_range: Optional[str] = Field(
        default=None,
        description="Salary range if mentioned (e.g., 6-10 LPA, $80k-$100k)"
    )
    
    currency: Optional[str] = Field(
        default=None,
        description="Currency for salary (e.g., INR, USD)"
    )
    
    job_description_summary: Optional[str] = Field(
        default=None,
        description="Short summary of the job description"
    )
    
    key_responsibilities: List[str] = Field(
        default_factory=list,
        description="List of main job responsibilities"
    )
    
    education_required: Optional[str] = Field(
        default=None,
        description="Educational qualifications required (e.g., B.Tech, MSc, etc.)"
    )
    
    posted_date: Optional[str] = Field(
        default=None,
        description="Date when the job was posted, if available"
    )