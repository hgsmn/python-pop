from abc import ABC, abstractmethod
from typing import List, Optional

from src.core.domain.models import Recipe, CreateRecipeRequest

class RecipeRepository(ABC):

    @abstractmethod
    def create(self, recipe: CreateRecipeRequest) -> Recipe:
        pass

    @abstractmethod
    def get_all(self) -> List[Recipe]:
        pass

    @abstractmethod
    def get_by_id(self, recipe_id: str) -> Optional[Recipe]:
        pass

    @abstractmethod
    def update(self, recipe_id: str, recipe: Recipe) -> Optional[Recipe]:
        pass

    @abstractmethod
    def delete(self, recipe_id: str) -> None:
        pass
