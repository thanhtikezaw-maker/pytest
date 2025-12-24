from fastapi import APIRouter,HTTPException,status,Path
from data.cats import cats
from schemas.cat import Cat
router=APIRouter(
    prefix='/cats',
    tags=['Cats']
)

@router.get('/')
def get_cats():
    return {
        "message":"its cats",
        "cats":cats
    }

@router.get('/{cat_id}')
def get_cat(cat_id:int=Path(...,description="card id should be int")):
    if cat_id not in cats:
        return HTTPException(status_code=400,detail="not found")
    
    return cats[cat_id]
@router.post('/')
def create_cat(cat:Cat):
    cats[2]=cat.dict()
    return {
        "cat":cat,
    }


