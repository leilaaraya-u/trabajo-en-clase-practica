from fastapi import Query, HTTPException
from typing import Annotated

def get_admin_token(token: Annotated[str,Query()]):
    if token != "super-secreto":
        raise HTTPException(status_code=403, detail="No autorizado")
    return token