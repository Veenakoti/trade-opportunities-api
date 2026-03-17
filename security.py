from fastapi import Header, HTTPException

def verify_api_key(authorization: str = Header(...)):
    if authorization != "my-secret-key":
        raise HTTPException(status_code=401, detail="Invalid API key")
    return authorization