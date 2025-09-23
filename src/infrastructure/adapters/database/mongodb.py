
from typing import List, Optional
from pymongo import MongoClient
from bson import ObjectId

from src.core.domain.models import Recipe, CreateRecipeRequest
from src.core.domain.repositories import RecipeRepository
from src.config.settings import settings

class MongoRecipeRepository(RecipeRepository):
    def __init__(self):
        self.client = MongoClient(settings.MONGO_URI)
        self.db = self.client[settings.MONGO_DB_NAME]
        self.collection = self.db.recipes

    def create(self, recipe: CreateRecipeRequest) -> Recipe:
        recipe_dict = recipe.model_dump()
        result = self.collection.insert_one(recipe_dict)
        created_recipe = self.get_by_id(str(result.inserted_id))
        return created_recipe

    def get_all(self) -> List[Recipe]:
        recipes = self.collection.find()
        return [Recipe(**recipe) for recipe in recipes]

    def get_by_id(self, recipe_id: str) -> Optional[Recipe]:
        recipe = self.collection.find_one({"_id": ObjectId(recipe_id)})
        print(recipe)
        if recipe:
            return Recipe(**recipe)
        return None

    def update(self, recipe_id: str, recipe: Recipe) -> Optional[Recipe]:
        recipe_dict = recipe.model_dump(exclude={"id"})
        result = self.collection.update_one(
            {"_id": ObjectId(recipe_id)},
            {"$set": recipe_dict}
        )
        if result.modified_count > 0:
            return self.get_by_id(recipe_id)
        return None

    def delete(self, recipe_id: str) -> None:
        self.collection.delete_one({"_id": ObjectId(recipe_id)})
