from datetime import date
from pydantic import BaseModel, Field


class CompanyFeatures(BaseModel):
    company_name: str
    industry: str
    employee_count: int = Field(ge=1)
    headquarters: str
    estimated_revenue: float = Field(ge=0)
    company_age: int = Field(ge=0)
    linkedin_hiring_trend: float
    website_traffic_trend: float
    funding_rounds: int = Field(ge=0)
    growth_rate: float
    social_media_engagement: float
    product_launch_frequency: float
    hiring_activity: float
    previous_sponsorship_history: int = Field(ge=0)
    prior_partnership_count: int = Field(ge=0)
    past_event_participation: int = Field(ge=0)
    outreach_attempts: int = Field(ge=0)
    response_history: float
    industry_overlap_score: float
    target_audience_overlap: float
    brand_alignment_score: float
    geographic_overlap: float
    quarter_of_year: int = Field(ge=1, le=4)
    month: int = Field(ge=1, le=12)
    festival_season: int = Field(ge=0, le=1)
    college_fest_season: int = Field(ge=0, le=1)
    hiring_season: int = Field(ge=0, le=1)
    budget_cycle_period: int = Field(ge=0, le=1)
    financial_quarter_end: int = Field(ge=0, le=1)
    marketing_spend_season: int = Field(ge=0, le=1)
    previous_response_delay: float
    preferred_contact_month: int = Field(ge=1, le=12)
    preferred_outreach_channel: str
    average_response_rate: float


class ScoreResponse(BaseModel):
    company_name: str
    partnership_score: float
    conversion_probability: float
    expected_sponsorship_value: float
    outreach_timing_score: float
    best_month_window: str
    best_quarter: str
    best_week: str
    reasoning: list[str]


class RecommendationItem(BaseModel):
    company_name: str
    partnership_score: float
    expected_sponsorship_value: float
    conversion_probability: float
    best_contact_window: str
    reasoning: str


class HeatmapCell(BaseModel):
    x: str
    y: str
    value: float


class VolunteerCreate(BaseModel):
    name: str


class AssignmentCreate(BaseModel):
    volunteer_id: int
    company_name: str
    status: str = "Not Contacted"
    contact_date: date | None = None
    response_status: str = "Pending"


class VolunteerStats(BaseModel):
    volunteer_name: str
    total_assigned: int
    converted: int
    conversion_rate: float


class VolunteerDashboard(BaseModel):
    pending_outreach: int
    top_performers: list[VolunteerStats]
    all_stats: list[VolunteerStats]
