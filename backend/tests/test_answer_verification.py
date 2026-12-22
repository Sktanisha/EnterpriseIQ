import json
from app.services.answer_verification_service import (
    answer_verification_service
)


evidence = [
    {
        "evidence_id": "S1",
        "filename": "sample_hr_policy.pdf",
        "chunk_index": 0,
        "text": "Employees receive 20 days of annual paid leave."
    },
    {
        "evidence_id": "S2",
        "filename": "sample_hr_policy.pdf",
        "chunk_index": 1,
        "text": "Employees receive 10 days of paid sick leave."
    }
]


answer = (
    "Employees receive 25 days of annual paid leave "
    "and 10 days of paid sick leave."
)


result = answer_verification_service.verify_answer(
    answer=answer,
    evidence=evidence
)

print(json.dumps(result, indent=4))
