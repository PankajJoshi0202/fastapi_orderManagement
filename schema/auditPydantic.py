from pydantic import BaseModel

class auditpydantic(BaseModel):
    entity_id:int
    new_data:str
    old_data:str
    class Config:
        from_attributes = True
