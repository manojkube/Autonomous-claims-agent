import re
def extract_fields(text):
    data={
       "Policy Information": {
           "Policy Number": None,
           "Policyholder Name": None,
           "Effective Dates": None
       },
       "Incident Information": {
           "Date": None,
           "Time": None,
           "Location": None,
           "Description": None
       },
       "Involved_Parties": {
           "Claimant": None,
           "Third Parties": None,
           "Contact Details": None
       },
       "Asset Details": {
           "Asset Type": None,
           "Asset ID": None,
           "Estimated Damage": None

       },
       "Other Mandatory Fields": {
           "Claim Type": None,
           "Attachments": None,
           "Initial Estimate": None
       }
    }
    # Contains regex-based field extraction logic for FNOL documents

    match=re.search(r'policy number[:\s\n]*([A-Za-z0-9-]+)',text,re.I)
    if match:
        data["Policy Information"]["Policy Number"]=match.group(1)
    match=re.search(r'policyholder name[:\s\n]*(.*)',text,re.I)
    if match:
        data["Policy Information"]["Policyholder Name"]=match.group(1)
    match=re.search(r'effective date[s]?[:\s\n]*([0-9]{1,2}[-/][0-9]{1,2}[-/][0-9]{4})',text,re.I)
    if match:
        data["Policy Information"]["Effective Dates"]=match.group(1)
    
    match=re.search(r'date[:\s\n]*([0-9]{1,2}[-/][0-9]{1,2}[-/][0-9]{4})',text,re.I)
    if match:
        data["Incident Information"]["Date"]=match.group(1)
    match=re.search(r'time[:\s\n]*([0-9]{1,2}[:/][0-9]{1,2})',text,re.I)
    if match:
        data["Incident Information"]["Time"]=match.group(1)
    match=re.search(r'location[:\s\n]*(.*)',text,re.I)
    if match:
        data["Incident Information"]["Location"]=match.group(1).strip()
    match=re.search(r'description[:\s\n]*(.*)',text,re.I)
    if match:
        data["Incident Information"]["Description"]=match.group(1).strip()
    match=re.search(r'claimant[:\s\n]*(.*)',text,re.I)
    if match:
        data["Involved_Parties"]["Claimant"]=match.group(1).strip()
    match=re.search(r'third partie[s]?[:\s\n]*(.*)',text,re.I)
    if match:
        data["Involved_Parties"]["Third Parties"]=match.group(1).strip()
    match=re.search(r'(contact|phone|mobile)[^\d+]*([+]?\d{10,12})',text,re.I)
    if match:
        data["Involved_Parties"]["Contact Details"]=match.group(2)
    match=re.search(r'asset type[:\s\n]*(.*)',text,re.I)
    if match:
        data["Asset Details"]["Asset Type"]=match.group(1).strip()
    match=re.search(r'asset id[:\s\n]*([0-9]+)',text,re.I)
    if match:
        data["Asset Details"]["Asset ID"]=match.group(1)
    match=re.search(r'(estimated damage|estimate amount)[:\s\n]*([0-9,]+)',text,re.I)
    if match:
        amt=match.group(2).replace(",","")
        data["Asset Details"]["Estimated Damage"]=int(amt)
    match=re.search(r'claim type[:\s\n]*(.*)',text,re.I)
    if match:
        data["Other Mandatory Fields"]["Claim Type"]=match.group(1).strip()
    match=re.search(r'attachment[s]?[:\s\n]*(.*)',text,re.I)
    if match:
        data["Other Mandatory Fields"]["Attachments"]=match.group(1).strip()
    match=re.search(r'initial estimate[:\s\n]*([0-9,]+)',text,re.I)
    if match:
        amt=match.group(1).replace(",","")
        data["Other Mandatory Fields"]["Initial Estimate"]=int(amt)
    
    # Returns structured dictionary of extracted claim information
    return data