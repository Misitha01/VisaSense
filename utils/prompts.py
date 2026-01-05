def visa_prompt(country, purpose, missing_docs):
    return f"""
You are an expert visa consultant.

Country: {country}
Purpose: {purpose}

Missing documents:
{missing_docs}

Explain clearly:
1. Why these documents are important
2. What problems may occur if they are missing
3. Tips to prepare them correctly

Use simple language for a student.
"""
