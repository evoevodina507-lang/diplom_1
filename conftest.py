import pytest
from unittest.mock import Mock

from praktikum.burger import Burger
from praktikum.bun import Bun
from praktikum.ingredient import Ingredient
from praktikum.ingredient_types import INGREDIENT_TYPE_SAUCE


@pytest.fixture
def burger():
    """Фикстура для создания экземпляра бургера перед каждым тестом."""
    return Burger()


@pytest.fixture
def mock_bun():
    """Мок для булочки."""
    mock = Mock(spec=Bun)
    mock.get_name.return_value = "Булочка с кунжутом"
    mock.get_price.return_value = 100.0
    return mock


@pytest.fixture
def mock_ingredient():
    """Мок для ингредиента."""
    mock = Mock(spec=Ingredient)
    mock.get_type.return_value = INGREDIENT_TYPE_SAUCE
    mock.get_name.return_value = "Соус барбекю"
    mock.get_price.return_value = 50.0
    return mock
