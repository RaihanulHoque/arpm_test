# User Guide: Viewing Orders

!!! warning "Not yet available"
    This walks through the intended user experience once the order-listing feature is finished. Right now, visiting this page's URL will 404 — no route is wired up yet (see [Current State & WIP](../technical/current-state.md)).

## What this feature does

The Orders page gives you a single-screen view of every order in the system, so you can quickly see what's been ordered, by whom, how much it's worth, and whether it's been completed — without digging through individual order records one at a time.

## Getting there

Once live, you'll reach the page at:

```
GET /orders
```

There's no navigation link wired up yet either — for now this would be a directly-visited URL.

## What you'll see

Each row in the list represents one order, with:

| Column | What it means |
|---|---|
| **Customer** | The name of the customer who placed the order |
| **Total amount** | Sum of (price × quantity) across every item in the order |
| **Items count** | How many line items are in the order |
| **Last added to cart** | The timestamp of the most recently added item — useful for spotting orders that are still being actively built vs. ones that have gone stale |
| **Completed?** | Whether the order's status is `completed` |
| **Completed at** | When the order was marked completed, if it has been |
| **Created at** | When the order was originally placed |

## Sort order

Orders are sorted with the **most recently completed order first**. Orders that haven't been completed yet (no `completed_at`) sort to the bottom. This means the page is oriented around "what just got finished," not "what's newest overall" — worth knowing if you're looking for a brand-new order that hasn't been completed yet, since it won't be at the top.

## What this page is *not* (yet)

- There's no filtering, searching, or pagination described in the current code — every order in the database would be loaded and rendered at once. That's fine for a handful of orders, but worth flagging as a gap before this goes anywhere near production data.
- There's no way to click into an individual order for more detail — this is a list-only view for now.
- There's no create/edit/delete action on this page — it's read-only.

These are natural next steps once the base feature is built and real usage patterns are understood, not gaps that need solving today.
