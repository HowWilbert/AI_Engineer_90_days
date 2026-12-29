'''
Goal To create: A simple URL shortner using FastApi.

Functional Requirements:
1. Long to Short Url
2. Redirect to Long Url

Non Functional Requirements:
1. Low Latency
2. Availability


Steps: 
1. user enters the long url 
2. generate a short url using base 62 encoding
3. store the mapping of long url and short url in a datastructure ( using a dictionary for now )
4. when user enters short url in browser, redirected to long url using the mapping stored in dictionary.
'''

# Importing the required Libraries 

from fastapi import FastAPI, HTTPException, Request

from fastapi.responses import RedirectResponse 

from pydantic import BaseModel , HttpUrl

import base62

app = FastAPI()

# In-memory database
url_database = {}

#counter for generating unique short urls
counter = 1 

class URLRequest(BaseModel):
    long_url: HttpUrl

@app.post("/shorten")
def shorten_url(data: URLRequest, request: Request):
    global counter
    original_url = str(data.long_url)
    #Generate a unique number
    unique_id = counter
    counter +=1 

    # encode Id in base62 
    short_code = base62.encode(unique_id)

    # Store mapping
    url_database[short_code] = original_url

    #Generate Short Url
    short_url = str(request.base_url) + short_code

    return{
        "original_url": original_url,
        "short_url": short_url,
        "short_code": short_code
    }

@app.get("/{short_code}")
def redirect_to_long_url(short_code: str):
    original_url = url_database.get(short_code)
    if original_url:
        return RedirectResponse(original_url)
    else:
        raise HTTPException(status_code=404, detail="Short URL not found")

