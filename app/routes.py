from fastapi import APIRouter
from app import crud
from app.models import SupplierCreate, SupplierUpdate

router = APIRouter()

# GET
@router.get("/suppliers")
def fetch_suppliers():
    data = crud.get_suppliers()
    return {"suppliers": [row[0] for row in data]}


# POST
@router.post("/suppliers")
def create_supplier(supplier: SupplierCreate):
    crud.add_supplier(supplier.supplier_name)
    return {"message": "Supplier added successfully"}


# PUT
@router.put("/suppliers/{old_name}")
def modify_supplier(old_name: str, supplier: SupplierUpdate):
    crud.update_supplier(old_name, supplier.supplier_name)
    return {"message": "Supplier updated successfully"}


# DELETE
@router.delete("/suppliers/{name}")
def remove_supplier(name: str):
    crud.delete_supplier(name)
    return {"message": "Supplier deleted successfully"}
