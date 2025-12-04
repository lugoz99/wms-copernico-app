from django.urls import path
from app.api.cliente_api import ClientAPIView
from app.api.home_api import HomeAPIView
from app.api.auditory_api import AuditoryAPIView
from app.api.product_api import ProductAPIView
from app.api.purchase_detail_api import PurchaseDetailAPIView
from app.api.role_api import RoleAPIView

from app.api.category_api import CategoryAPIView

# from app.api.sale_detail_api import SaleDetailAPIView
from app.api.sale_detail_api import SaleDetailAPIView, SaleDetailBySaleAPIView
from app.api.supplier_api import SupplierAPIView

from app.api.user_api import UserAPIView
from app.api.warehouse_api import WarehouseAPIView
from app.api.sale_api import SaleAPIView, SaleStatsAPIView
from app.api.purchase_api import PurchaseAPIView
from app.api.inventory_movement_api import InventoryMovementAPIView

urlpatterns = [
    # API Home
    path("api/home/", HomeAPIView.as_view(), name="api_home"),
    # Auditory - GET ALL / POST
    path("api/auditory/", AuditoryAPIView.as_view(), name="auditory_list_create"),
    # Auditory - GET by id
    path("api/auditory/<int:pk>/", AuditoryAPIView.as_view(), name="auditory_detail"),
    path("api/roles/", RoleAPIView.as_view(), name="api_roles_list_create"),
    path("api/roles/<int:pk>/", RoleAPIView.as_view(), name="api_roles_detail"),
    # Categories API
    path("api/categories/", CategoryAPIView.as_view(), name="api_categories_list"),
    path(
        "api/categories/<int:pk>/",
        CategoryAPIView.as_view(),
        name="api_categories_detail",
    ),
    # Clients API
    path("api/clients/", ClientAPIView.as_view(), name="api_clients_list"),
    path("api/clients/<int:pk>/", ClientAPIView.as_view(), name="api_clients_detail"),
    # Products API
    path("api/products/", ProductAPIView.as_view(), name="api_products_list"),
    path(
        "api/products/<int:pk>/", ProductAPIView.as_view(), name="api_products_detail"
    ),
    # Suppliers API
    path("api/suppliers/", SupplierAPIView.as_view(), name="api_suppliers_list"),
    path(
        "api/suppliers/<int:pk>/",
        SupplierAPIView.as_view(),
        name="api_suppliers_detail",
    ),
    # Warehouses API
    path("api/warehouses/", WarehouseAPIView.as_view(), name="api_warehouses_list"),
    path(
        "api/warehouses/<int:pk>/",
        WarehouseAPIView.as_view(),
        name="api_warehouses_detail",
    ),
    # Sales API
    # path("api/sales/", SaleAPIView.as_view(), name="api_sales_list"),
    # path("api/sales/<int:pk>/", SaleAPIView.as_view(), name="api_sales_detail"),
    path("api/sales/", SaleAPIView.as_view(), name="sales-list"),
    path("api/sales/<int:pk>/", SaleAPIView.as_view(), name="sale-detail"),
    path("api/sales/stats/", SaleStatsAPIView.as_view(), name="sales-stats"),
    # Purchases API
    path("api/purchases/", PurchaseAPIView.as_view(), name="api_purchases_list"),
    path(
        "api/purchases/<int:pk>/",
        PurchaseAPIView.as_view(),
        name="api_purchases_detail",
    ),
    # Inventory Movements API
    path(
        "api/inventory-movements/",
        InventoryMovementAPIView.as_view(),
        name="api_inventory_movements_list",
    ),
    path(
        "api/inventory-movements/<int:pk>/",
        InventoryMovementAPIView.as_view(),
        name="api_inventory_movements_detail",
    ),
    path(
        "api/purchase-details/",
        PurchaseDetailAPIView.as_view(),
        name="api_purchase_details_list",
    ),
    path(
        "api/purchase-details/<int:detail_id>/",
        PurchaseDetailAPIView.as_view(),
        name="api_purchase_details_detail",
    ),
    path("api/users/", UserAPIView.as_view(), name="api_users_list_create"),
    path("api/users/<int:pk>/", UserAPIView.as_view(), name="api_users_detail"),
    # path(
    #     "api/sale-details/", SaleDetailAPIView.as_view(), name="api_sale_details_list"
    # ),
    # path(
    #     "api/sale-details/<int:pk>/",
    #     SaleDetailAPIView.as_view(),
    #     name="api_sale_details_detail",
    # ),
    path("api/sale-details/", SaleDetailAPIView.as_view(), name="sale-details-list"),
    path(
        "api/sale-details/<int:pk>/",
        SaleDetailAPIView.as_view(),
        name="sale-detail-detail",
    ),
    path(
        "api/sales/<int:sale_id>/details/",
        SaleDetailBySaleAPIView.as_view(),
        name="sale-details-by-sale",
    ),
]
