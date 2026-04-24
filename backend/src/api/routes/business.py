# business.py - API route for business generation
from fastapi import APIRouter, Request
from src.services.business_service import BusinessService
from src.core.input_parser import InputParser

router = APIRouter()
service = BusinessService()
parser = InputParser()

@router.post("/generate")
async def generate_business(request: Request):
    """
    Endpoint to generate a business-in-a-box based on a topic and optional location.
    """
    # receiving raw user input and IP for location resolution
    data = await request.json()
    user_input = data.get("message")
    user_ip = request.client.host
    
    # structuring user input into topic and location using the InputParser
    structured_input = parser.structure_user_input(user_input)
    topic = structured_input.get("topic", "general business idea")
    location = structured_input.get("location", None)

    # running the business pipeline to get the result which will be sent back to the frontend
    result = service.run_business_pipeline(topic, location, user_ip)

    return result 
