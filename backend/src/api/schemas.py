# pydantic models for our crew task outputs - these define the expected structure of the data we want from each task, making it easier to work with downstream in our API and frontend. By using Pydantic, we get built-in validation and parsing, ensuring that the data we receive from the Crew is in the correct format and contains all necessary fields. This also allows us to easily convert the Crew's output into JSON for our API responses.
from pydantic import BaseModel
from typing import Optional, List

class PricingItem(BaseModel):
    service: str
    price_range: str
    currency: str
class Competitor(BaseModel):
    name: str
    strengths: List[str]
    weaknesses: List[str]
    price_range: Optional[str]
class CustomerPersona(BaseModel):
    segment: str
    needs: List[str]
    pain_points: List[str]
class MarketResearchReport(BaseModel):
    market_summary: str
    pricing_table: List[PricingItem]
    competitors: List[Competitor]
    customer_personas: List[CustomerPersona]
    opportunities: List[str]


class BusinessPlan(BaseModel):
    business_overview: str
    target_customers: List[str]
    value_proposition: str
    revenue_model: List[str]
    cost_structure: List[str]
    pricing_strategy: str
    go_to_market_plan: List[str]


class BrandIdentity(BaseModel):
    name_options: List[str]
    slogan: str
    brand_personality: List[str]
    tone_of_voice: str
    visual_identity: List[str]


class MarketingStrategy(BaseModel):
    channels: List[str]
    campaign_ideas: List[str]
    sample_ad_copy: List[str]
    messaging_guidelines: List[str]


class BudgetItem(BaseModel):
    item: str
    estimated_cost: float
    currency: str


class ExecutionPlan(BaseModel):
    execution_roadmap: List[str]
    resource_requirements: List[str]
    budget: List[BudgetItem]
    staffing_plan: List[str]
    timeline: List[str]
    first_7_days_action_plan: List[str]