from fastapi import APIRouter, Depends, FastAPI


def get_admin() -> bool:
    return True


router = APIRouter(prefix="/items", tags=["items"])


@router.get("/")
def list_items() -> list[str]:
    return ["a", "b"]


@router.post("/{item_id}")
def create_item(item_id: int) -> int:
    return item_id


@router.delete(
    "/{item_id}",
    dependencies=[Depends(get_admin)],
)
def delete_item(item_id: int) -> bool:
    return True


@router.patch(
    "/{item_id}",
    dependencies=[Depends(get_admin)],
)
def update_item(item_id: int) -> bool:
    return True


app = FastAPI(title="Mini")
app.include_router(router)
