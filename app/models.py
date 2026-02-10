from pydantic import BaseModel

class SupplierCreate(BaseModel):
    supplier_name: str

class SupplierUpdate(BaseModel):
    supplier_name: str
