from abc import ABC, abstractmethod
from app.domain.models.recipe import Recipe


class RecipeRepository(ABC):

    @abstractmethod
    def get_by_id(self, recipe_id: int) -> Recipe:
        pass
