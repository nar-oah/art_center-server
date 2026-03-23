from fastapi import FastAPI
from vector import VectorizerService
from db import DatabaseService

app = FastAPI(title="Art Search API", description="画师辅助图片向量检索服务")
vector = VectorizerService()
db = DatabaseService()


@app.post("/search")
async def search_images(prompt: str, limit: int = 20) -> list[str]:
    return db.get_data(vector.get_vector(prompt), limit)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=False)
