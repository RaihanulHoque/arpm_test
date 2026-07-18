# Architecture

!!! info "Status"
    This page describes the **intended** architecture for the order-listing feature, inferred from the WIP controllers in `app/Http/Controllers/`. None of the models, migrations, or routes described below exist yet — see [Current State & WIP](current-state.md) for exactly what's missing. Treat this as the target design to build toward, not a description of working code.

## Layering

The order-listing feature follows standard Laravel MVC layering, with no service/repository layer yet — see [Conventions](conventions.md) for a note on when to introduce one.

```mermaid
flowchart LR
    Route["routes/web.php\nGET /orders (not yet wired)"] --> Controller["OrderController::index()"]
    Controller --> Eloquent["Eloquent: Order::with(['customer','items.product'])"]
    Eloquent --> DB[(MySQL)]
    Controller --> Transform["Collection::map() — compute totals, timestamps, status"]
    Transform --> View["Blade: resources/views/orders/index.blade.php"]
    View --> Browser["Browser"]
```

## Intended data model

Four Eloquent models are referenced by the controllers but don't exist yet under `app/Models/`:

```mermaid
erDiagram
    CUSTOMER ||--o{ ORDER : places
    ORDER ||--o{ CART_ITEM : contains
    PRODUCT ||--o{ CART_ITEM : "referenced by"

    CUSTOMER {
        bigint id
        string name
    }
    ORDER {
        bigint id
        bigint customer_id
        string status
        timestamp completed_at
        timestamp created_at
    }
    CART_ITEM {
        bigint id
        bigint order_id
        bigint product_id
        int quantity
        decimal price
        timestamp created_at
    }
    PRODUCT {
        bigint id
        string name
        decimal price
    }
```

Notes on the design implied by the controller code:

- **`Order` belongs to `Customer`** — used for `$order->customer->name`.
- **`Order` has many `CartItem` (aliased as `items`)** — used for `$order->items`, `$order->items()->orderByDesc('created_at')`, and `withCount('items')`.
- **`CartItem` belongs to `Product`** — used via `items.product` eager loading, though the current controller output doesn't actually surface product data (only `price`/`quantity` off the cart item itself). Worth revisiting once the feature is built out — either drop the `items.product` eager load if unused, or start using it (e.g. product name in the response).
- **`price` lives on `CartItem`, not `Product`** — the total calculation (`$item->price * $item->quantity`) reads price from the cart item, which is the correct pattern for preserving historical pricing (a product's price can change after an order is placed; the cart item should snapshot the price at order time).
- **`status` and `completed_at` live on `Order`** — used to compute `completed_order_exists` and to sort the final collection.

## Why eager loading matters here

The original `OrderController.php` keeps a commented-out "OLD CODES" block showing the N+1 version: looping over every order and separately querying `customer`, `items`, `product`, and `CartItem::where(...)` per iteration. For N orders with M items each, that's roughly `1 + N + N*M` queries. The rewrite (`NewOrderController.php`, and the fixed version of `OrderController.php`) uses:

```php
Order::with(['customer', 'items.product'])->withCount('items')->get();
```

This drops the query count to a small constant number regardless of N — one query for orders, one for customers (batched via `IN`), one for items (batched), one for products (batched). This is the single most important architectural decision already made in this codebase; preserve it as the feature grows (e.g. don't reintroduce per-row queries when adding new computed fields).

## Where business logic should live as this grows

Right now all the transformation logic (`$orderData = $orders->map(...)`) sits directly in the controller. That's fine at this size, but per [Conventions](conventions.md), once more computed fields or more entry points (e.g. a JSON API alongside the Blade view — see [API Reference](../api/orders.md)) are added, extract the mapping logic into either:

- A Laravel API Resource (`OrderResource`) if the output needs to be shared between a web view and a JSON API, or
- A small "action" or service class (e.g. `App\Actions\BuildOrderListing`) if the transformation itself grows non-trivial.

Avoid introducing this abstraction before it's needed — see the project's general convention against premature abstraction.
