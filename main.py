# Entry point for the autonomous claims processing agent
from file_reader import read_document
from extract import extract_fields
from validator import find_missing_fields
from router import ClaimRouter
import json

# Reads document → extracts fields → validates → routes → outputs JSON
text=read_document("Sample_claim.txt")
data = extract_fields(text)     
missing = find_missing_fields(data)
router=ClaimRouter(data,missing)    
route, reason = router.route()  

final_output = {
    "extractedFields": data,
    "missingFields": missing,
    "recommendedRoute": route,
    "reasoning": reason
}

with open("output.json","w") as f:
    json.dump(final_output,f,indent=4)