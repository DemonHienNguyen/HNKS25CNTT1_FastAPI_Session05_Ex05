from fastapi import FastAPI, HTTPException, status
from collections.abc import Callable
products:list[dict[str, str |int|bool]] = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000, "is_active": True},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000, "is_active": True},
    {"id": 3, "code": "SP003", "name": "Monitor", "price": 2500000, "is_active": False}
]
app = FastAPI(
    title="Bài 05 của Demon :D",
    description="sikibidi :)"
)

""" 
    1. LUỒNG DỮ LIỆU
    KHI NGƯỜI DÙNG NHẬP PRODUCT ID 
    NẾU TÌM ĐƯỢC SẢN PHẨM
    => NẾU SẢN PHẨM ĐÓ ĐÃ TỒN TỊA VÀ ĐANG ACTIVE THÌ 
    TRẢ VỀ NGỪNG KINH DOANH THÀNH CÔNG  VÀ CẬP NHẬT LẠI THÀNH FALSE
    
    NẾU PRODUCT_ID KHÔNG TỒN TẠI 
    => TRẢ VỀ LỖI 404 VÀ PRODUCT ID_KHÔNG TÒN TẠI
    
    NẾU TÌM SẢN PHẨM MÀ SẢN PHẨM ĐÓ INACTIVATE THÌ
    => THÔNG BÁO Product already inactive
"""
the_product_dict:dict[int | str, dict[str, str|int|bool]] = {pd["id"]: pd for pd in products}
find_the_product:Callable[[list[dict[str, str |int|bool]], int], dict[str, str |int|bool] | None] = lambda the_list, the_product_id: next((product for product in the_list if product["id"] == the_product_id), None)
@app.delete("/products/{product_id}", status_code=status.HTTP_202_ACCEPTED)
async def sort_delete(product_id:int):
    if product_id not in the_product_dict:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Lỗi ! mã sản phẩm {product_id} không tồn tại"
        )
    the_delete_product:dict[str, str |int|bool] | None = find_the_product(products, product_id)
    if the_delete_product is None:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Lỗi Không trả về được sản phẩm"
        )
    if not the_delete_product["is_active"]:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Product already inactive"
        )
    the_delete_product["is_active"] = not the_delete_product["is_active"]
    return {
        "message": "Ngừng kinh doanh thành công",
        "detail": f"Sản phẩm {the_delete_product["name"]} đã ngừng kinh doanh ({the_delete_product["is_active"]})"
    }