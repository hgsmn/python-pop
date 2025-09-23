from typing import List
from fastapi import APIRouter, Depends, HTTPException

from src.core.application.services import RecipeService
from src.core.domain.models import Recipe, CreateRecipeRequest
from src.core.domain.repositories import RecipeRepository
from src.infrastructure.adapters.database.mongodb import MongoRecipeRepository

router = APIRouter()

def get_recipe_repository() -> RecipeRepository:
    return MongoRecipeRepository()

def get_recipe_service(
    repo: RecipeRepository = Depends(get_recipe_repository)
) -> RecipeService:
    return RecipeService(repo)

@router.post("/recipes/", response_model=Recipe)
def create_recipe(
    recipe: CreateRecipeRequest,
    service: RecipeService = Depends(get_recipe_service)
):
    return service.create_recipe(recipe)

@router.get("/recipes/", response_model=List[Recipe])
def get_all_recipes(service: RecipeService = Depends(get_recipe_service)):
    return service.get_all_recipes()

@router.get("/recipes/{recipe_id}", response_model=Recipe)
def get_recipe(
    recipe_id: str,
    service: RecipeService = Depends(get_recipe_service)
):
    recipe = service.get_recipe_by_id(recipe_id)
    if recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return recipe

@router.put("/recipes/{recipe_id}", response_model=Recipe)
def update_recipe(
    recipe_id: str,
    recipe: Recipe,
    service: RecipeService = Depends(get_recipe_service)
):
    updated_recipe = service.update_recipe(recipe_id, recipe)
    if updated_recipe is None:
        raise HTTPException(status_code=404, detail="Recipe not found")
    return updated_recipe

@router.delete("/recipes/{recipe_id}", status_code=204)
def delete_recipe(
    recipe_id: str,
    service: RecipeService = Depends(get_recipe_service)
):
    service.delete_recipe(recipe_id)
