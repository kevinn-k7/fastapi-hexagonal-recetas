from app.domain.ports.recipe_repository import RecipeRepository
from app.domain.models.recipe import Recipe


class RecipeRepositoryMemory(RecipeRepository):

    def get_by_id(self, recipe_id: int) -> Recipe:
        return Recipe(
            id=recipe_id,
            message=f"Consultando la receta {recipe_id}",
            equipo_base=[
                "Sartén de teflón",
                "Cuchillo de chef",
                "Espátula"
            ]
        )
