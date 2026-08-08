CUSTOMERS
    │
    │ 1:N
    ▼
  ORDERS
    │
    │ 1:N
    ▼
ORDER_ITEMS
    │
    │ N:1
    ▼
 PRODUCTS

ORDERS
    │
    ├──────────> PAYMENTS
    │
    └──────────> RETURNS

STORES
    │
    └──────────> ORDERS