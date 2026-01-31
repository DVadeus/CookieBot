from behave import given, when, then
from pages.cookieclicker_page import CookieClickerPage

@given("El usuario ingresa al juego") # type: ignore
def step_open_game(context):
    context.page = CookieClickerPage(context.driver)
    context.page.open()

@when("Selecciona del modal el lenguaje español si es visible") # type: ignore
def step_select_language(context):
    context.page.select_spanish_if_prompted()

@then("El juego debería cargarse") # type: ignore
def step_validate_game_loaded(context):
    assert context.page.game_is_loaded(), "El juego no se cargó correctamente"