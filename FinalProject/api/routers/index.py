from . import customers, orders, order_details,ingredients, menu_items, payments, promotions,recipes, resources, reviews, sandwiches


def load_routes(app):
    app.include_router(orders.router)
    app.include_router(order_details.router)
    app.include_router(ingredients.router)
    app.include_router(menu_items.router)
    app.include_router(payments.router)
    app.include_router(promotions.router)
    app.include_router(recipes.router)
    app.include_router(resources.router)
    app.include_router(reviews.router)
    app.include_router(sandwiches.router)
    app.include_router(customers.router)
