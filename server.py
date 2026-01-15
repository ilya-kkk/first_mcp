from __future__ import annotations

from datetime import datetime, timezone

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("first-mcp")


@mcp.tool(name="add", description="Складывает два числа.")
def add(a: float, b: float) -> float:
    return a + b


@mcp.tool(name="echo", description="Возвращает переданный текст.")
def echo(text: str) -> str:
    return text


@mcp.tool(
    name="now_utc_iso",
    description="Возвращает текущую дату и время в UTC формате ISO 8601.",
)
def now_utc_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


@mcp.resource(
    uri="greeting://{name}",
    name="greeting",
    description="Простое приветствие по имени.",
)
def greeting(name: str) -> str:
    return f"Привет, {name}!"


@mcp.prompt(
    name="summarize_ru",
    description="Шаблон промпта для краткого резюме на русском.",
)
def summarize_ru(text: str) -> str:
    return f"Сделай краткое резюме на русском:\n\n{text}"


if __name__ == "__main__":
    mcp.run()

