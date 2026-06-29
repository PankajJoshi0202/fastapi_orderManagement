from pydantic import BaseModel


class RequestLogResponse(BaseModel):
    id: int
    method: str
    endpoint: str
    status_code: int
    status_message:str

    class Config:
        from_attributes = True