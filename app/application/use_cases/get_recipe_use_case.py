from app.domain.ports.recipe_repository import RecipeRepository


class GetRecipeUseCase:

    def __init__(self, repository: RecipeRepository):
        self.repository = repository

    def execute(self, recipe_id: int):
        return self.repository.get_by_id(recipe_id)
