from typing import List, Optional

from src.core.domain.models import Recipe, CreateRecipeRequest
from src.core.domain.repositories import RecipeRepository

class RecipeService:
    def __init__(self, recipe_repository: RecipeRepository):
        self.recipe_repository = recipe_repository

    def create_recipe(self, recipe: CreateRecipeRequest) -> Recipe:
        return self.recipe_repository.create(recipe)

    def get_all_recipes(self) -> List[Recipe]:
        return self.recipe_repository.get_all()

    def get_recipe_by_id(self, recipe_id: str) -> Optional[Recipe]:
        return self.recipe_repository.get_by_id(recipe_id)

    def update_recipe(self, recipe_id: str, recipe: Recipe) -> Optional[Recipe]:
        return self.recipe_repository.update(recipe_id, recipe)

    def delete_recipe(self, recipe_id: str) -> None:
        self.recipe_repository.delete(recipe_id)
