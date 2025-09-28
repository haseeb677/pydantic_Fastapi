from pydantic import BaseModel,field_validator, model_validator, computed_field  #type:ignore

class Booking_hotel(BaseModel):
    user_id : int 
    room_id : int
    nights: int = field(..., ge=1),
    rate_per_night: float

    @computed_field
    @property
    def total_amount(self) -> float:
        return self.nights * self.rate_per_night

