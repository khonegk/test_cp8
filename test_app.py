import pytest
import allure
from aiohttp import web, ClientResponseError

from app import get_json


@pytest.mark.asyncio
@allure.title("Получение JSON с сервера")
@allure.description("Проверяет, что get_json возвращает данные в формате JSON")
@allure.tag("get_json", "успешный запрос")
@allure.severity(allure.severity_level.NORMAL)
async def test_get_json_success(aiohttp_server):
    async def success_handler(request):
        return web.json_response({"message": "Привет"})

    app = web.Application()
    app.router.add_get("/success", success_handler)

    server = await aiohttp_server(app)
    url = server.make_url("/success")

    result = await get_json(url)

    assert result == {"message": "Привет"}


@pytest.mark.asyncio
@allure.title("Ошибка при ответе сервера 404")
@allure.description("Проверяет, что get_json сообщает об ошибке HTTP")
@allure.tag("get_json", "ошибка сервера")
@allure.severity(allure.severity_level.NORMAL)
async def test_get_json_server_error(aiohttp_server):
    async def error_handler(request):
        return web.json_response({"error": "Не найдено"}, status=404)

    app = web.Application()
    app.router.add_get("/error", error_handler)

    server = await aiohttp_server(app)
    url = server.make_url("/error")

    with pytest.raises(ClientResponseError):
        await get_json(url)