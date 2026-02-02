from fastapi import APIRouter
from app.application.use_cases.get_recipe_use_case import GetRecipeUseCase
from app.adapters.outbound.recipe_repository_memory import RecipeRepositoryMemory

router = APIRouter()

repository = RecipeRepositoryMemory()
use_case = GetRecipeUseCase(repository)


@router.get("/recetas/{recipe_id}")
def get_recipe(recipe_id: int):
    recipe = use_case.execute(recipe_id)
    return {
        "message": recipe.message,
        "equipo_base": recipe.equipo_base
    }
