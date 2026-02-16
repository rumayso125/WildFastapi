from fastapi import FastAPI
from mysite .api import users, category, subcategory, product, product_image, review, auth
from mysite.admin.setup import setup_admin
import uvicorn

shop_app = FastAPI(title='Store Project')
shop_app.include_router(users.user_router)
shop_app.include_router(category.category_router)
shop_app.include_router(subcategory.sub_category_router)
shop_app.include_router(product.product_router)
shop_app.include_router(product_image.product_image_router)
shop_app.include_router(review.review_router)
shop_app.include_router(auth.auth_router)
setup_admin(shop_app)

if __name__ == '__main__':
    uvicorn.run(shop_app, host='127.0.0.1', port=8001)