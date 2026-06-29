from fastapi import Depends, HTTPException

from users.dependencies import get_current_user

def admin_only(current_user=Depends(get_current_user)):
    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Only admin can access this resource"
        )

    return current_user


def customer_only(current_user=Depends(get_current_user)):
    if current_user["role"] != "customer":
        raise HTTPException(
            status_code=403,
            detail="Only customers can access this resource"
        )

    return current_user


def support_only(current_user=Depends(get_current_user)):
    if current_user["role"] != "customersupport":
        raise HTTPException(
            status_code=403,
            detail="Only customer support can access this resource"
        )

    return current_user

