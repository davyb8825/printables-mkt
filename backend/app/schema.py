from pydantic import BaseModel, Field
class ProductIn(BaseModel):
  title: str = Field(..., max_length=160)
  description: str = ""
  price: float = 0.0
  file_key: str
  thumbnail_url: str = ""
  seller_id: str
class ProductOut(ProductIn):
  id: int
