# Current State & Work in Progress

`app/Http/Controllers/` contains **two controllers that both declare `class OrderController`**:

- `OrderController.php` — heavily commented version with an "OLD CODES" block showing an original N+1-query implementation left in place for comparison, plus notes on the eager-loading fix applied.
- `NewOrderController.php` — a cleaner rewrite of the same logic (eager loads `customer` and `items.product`, uses `withCount('items')`, computes total amount / last-added-to-cart timestamp / completion status, sorts by `completed_at`).

!!! warning "Known issue"
    Both files declare the same class name (`OrderController` in the `App\Http\Controllers` namespace). Loading both will cause a PHP class-redeclaration fatal error — one needs to be renamed (e.g. `NewOrderController`) or removed before this code can run.

Neither controller is functional yet because:

- `routes/web.php` only defines the default `/` welcome route — no route points at either controller.
- The models referenced (`App\Models\Order`, `Customer`, `CartItem`, `Product`) do not exist under `app/Models/` (only `User.php` is present).
- No migrations exist for `orders`, `customers`, `products`, `cart_items`, or their relationships.
- The `orders.index` Blade view referenced by both controllers does not exist under `resources/views/`.

## Keeping this page current

Update this page whenever the WIP status changes — resolve the "known issue" note once the class collision is fixed, and remove each bullet above as its underlying gap is closed (model created, migration added, route wired, view added).
