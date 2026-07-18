# API Reference: Orders

!!! warning "Not a live API yet"
    Nothing below is callable today. There's no route wired to either `OrderController`, and even once one is, the controller currently returns a **Blade view** (`return view('orders.index', [...])`), not JSON — see [the design gap](#design-gap-this-isnt-actually-json-yet) below. This page documents the intended contract so that whoever wires this up has a spec to build against.

## Auto-generated docs (Scribe)

This project has [`knuckleswtf/scribe`](https://scribe.knuckles.wtf/) installed and configured (`config/scribe.php`) to scan routes and generate live API reference docs, Postman collections, and an OpenAPI spec directly from the code. Right now it has nothing to document — there are no `/api/*` routes, and the match rules are intentionally broadened to `'*'` since this project has no `routes/api.php` at all yet.

Once a real, JSON-returning route exists:

```bash
php artisan scribe:generate
```

regenerates the docs from the actual route/controller (pulling from PHPDoc blocks, form request rules, etc.). View them by running `php artisan serve` and visiting `/docs`. Re-run generation any time the endpoint's shape changes — that auto-generated reference should eventually replace (or supplement) the hand-written spec on this page, since it can't drift from the real code the way hand-written docs can.

## Intended endpoint

### `GET /orders`

Returns a list of all orders with computed summary fields.

**Request**

No parameters, no request body, no authentication described in the current code.

**Response** (intended shape — currently rendered into a Blade view instead of returned as JSON)

```json
[
  {
    "order_id": 1,
    "customer_name": "Jane Doe",
    "total_amount": 149.97,
    "items_count": 3,
    "last_added_to_cart": "2026-07-10T14:32:00Z",
    "completed_order_exists": true,
    "completed_at": "2026-07-11T09:00:00Z",
    "created_at": "2026-07-10T14:20:00Z"
  }
]
```

| Field | Type | Description |
|---|---|---|
| `order_id` | integer | Primary key of the order |
| `customer_name` | string | Name of the customer who placed the order (from the `customer` relationship) |
| `total_amount` | decimal | Sum of `price * quantity` across the order's items |
| `items_count` | integer | Number of items on the order (from `withCount('items')`) |
| `last_added_to_cart` | datetime \| null | `created_at` of the most recently added item; `null` if the order has no items |
| `completed_order_exists` | boolean | `true` if `status === 'completed'` |
| `completed_at` | datetime \| null | When the order was completed, if it has been |
| `created_at` | datetime | When the order was placed |

**Sort order:** descending by `completed_at` (uncompleted orders — `null` — sort last).

**Errors:** none handled explicitly in the current code. Notably, `$order->items()->orderByDesc('created_at')->first()->created_at` will throw if an order has zero items and the `?? null` fallback is relied upon after a method call on a possibly-null result — worth verifying once real data exists, since `first()` returning `null` combined with `->created_at` would be a null-property-access error before the `??` ever gets a chance to apply. This is a good candidate for an actual test case once routes/models exist.

## Design gap: this isn't actually JSON yet

Both `OrderController.php` and `NewOrderController.php` end with:

```php
return view('orders.index', ['orders' => $sortedOrderData]);
```

That's a server-rendered HTML response, not a JSON API response. If the intent is genuinely an "API" (as opposed to a server-rendered page), someone needs to decide between:

- Adding a separate JSON-returning route/controller method (e.g. under a new `routes/api.php`, which doesn't exist in this Laravel 11 project yet — run `php artisan install:api` to add it), probably using an `OrderResource` / `OrderCollection` for consistent JSON shaping, **or**
- Treating this as a web page only, and dropping "API" framing entirely in favor of just documenting it under [User Guide](../user-guide/viewing-orders.md).

This page assumes the former, since you asked for API documentation specifically — but this decision should be made deliberately, not left implicit.
