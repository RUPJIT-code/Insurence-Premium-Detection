from typing import Literal,Annotated
from pydantic import BaseModel,Field,computed_field
from config.city_tier import tier_1_cities,tier_2_cities

# Pydantic Model to validate incoming data
class UserInput(BaseModel):
    age:Annotated[int,Field(...,description='Age of the User',gt=1,lt=90)]
    weight: Annotated[float,Field(...,description='Weight of the User',gt=0)]
    height:Annotated[float,Field(...,description='Height of the User',gt=0,lt=2.5)]
    income_lpa:Annotated[float,Field(...,description='Annual Salary of the User in LPA',gt=0)]
    smoker:Annotated[bool,Field(...,description='Is User a Smoker')]
    city:Annotated[str,Field(...,description='City the User currently reside in')]
    occupation:Annotated[Literal['retired','freelancer','student','government_job','business_owner',
                                 'unemployed','private_job'],Field(...,description='Occupation of the User')]
    
    @computed_field
    @classmethod
    def normalize_city(cls, v:str)->str:
        v=v.strip().title()
        return v

    @computed_field     
    @property
    def bmi(self) -> float:
        bmf=round(self.weight/(self.height**2),2)
        return bmf
    
    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
            return "high"
        elif self.smoker or self.bmi > 27:
            return "medium"
        else:
            return "low"
        
    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return "young"
        elif self.age < 45:
            return "adult"
        elif self.age < 60:
            return "middle_aged"
        else:
            return "senior"
        
    @computed_field
    @property
    def city_tier(self) -> int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3