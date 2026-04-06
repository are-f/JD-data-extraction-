from callone import callone
import io
import json
from fastapi import HTTPException
from pdfminer.pdfdocument import PDFPasswordIncorrect, PDFEncryptionError
import getpass


def run_pipeline(file_object):
    try:
        call_one_result = callone(file_object)
        return call_one_result
    except (PDFPasswordIncorrect, PDFEncryptionError):
        raise HTTPException(status_code=400, detail="Incorrect PDF password.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
        

if __name__ == "__main__":
    file_path = input("Enter the path to the job description file: ")
    password = getpass.getpass("Enter PDF password (if applicable, else press Enter): ") or None
    try:
        with open(file_path, "rb") as f:
            results = callone(f)
        with open("output.json", "w", encoding="utf-8") as out:
            json.dump([r.model_dump() for r in results], out, indent=2)
        print(f"Saved {len(results)} records to output.json")
    except Exception as e:
        print(f"Error processing file: {e}")

