from app.models.user_model import get_user_by_id, update_user_profile
from fastapi import HTTPException

def view_profile(user):
    row = get_user_by_id(user['id'])
    if not row:
        raise HTTPException(status_code=404, detail="User not found")
    return row

def edit_profile(user, payload):
    updated = update_user_profile(user['id'], payload.dict())
    if not updated:
        raise HTTPException(status_code=400, detail="Update failed")
    return updated





# from app.models.user_model import get_user_by_id, update_user_profile
# from fastapi import HTTPException

# def view_profile(user):
#     row = get_user_by_id(user['id'])
#     if not row:
#         raise HTTPException(status_code=404, detail="User not found")
#     return row

# def edit_profile(user, payload):
#     updated = update_user_profile(user['id'], payload.dict())
#     if not updated:
#         raise HTTPException(status_code=400, detail="Update failed")
#     return updated
