import uvicorn

from src.core.env import env


def main() -> None:
    uvicorn.run(
        "src.main.server.server:app",
        host=env.APP_HOST,
        port=env.APP_PORT,
        reload=env.APP_ENV == "development",
    )


if __name__ == "__main__":
    main()
