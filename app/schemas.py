from pydantic import BaseModel

class ChannelBase(BaseModel):
    id: str
    name: str

    class Config:
        orm_mode = True
