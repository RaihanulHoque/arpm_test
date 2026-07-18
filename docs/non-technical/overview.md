# Non-technical Overview

## What is this project?

`arpm_test` is an early-stage internal tool for looking at customer orders in one place. Right now it's built on Laravel, a widely-used web application framework, but almost nothing specific to this business has been built yet — think of it as a construction site with the foundation poured and one room framed out, rather than a finished building.

## What can it do today?

Practically speaking: **nothing is usable yet.** There's no way to actually load the app and see an order. What exists is a piece of in-progress work — two draft versions of the code that would eventually power an "orders list" screen — but it isn't connected to anything a real user could click on, and the underlying data storage (where customer, order, and product information would actually live) hasn't been built either.

## What's the plan?

Once finished, the intended feature is a single screen that lists every order and shows, at a glance:

- Who placed it
- How much it's worth in total
- How many items are in it
- Whether it's been completed, and when
- When it was placed, and when it was last touched

Think of it like a simple dashboard a customer service or operations person could glance at to answer "what's the state of our orders right now?" without opening each order individually.

## Why does the technical approach matter to the business?

The two draft versions of the code aren't just cosmetic differences — one of them was written in a way that would get **slower and slower as more orders come in** (querying the database repeatedly in a loop for every single order), while the other was rewritten to fetch everything it needs efficiently up front. For a tool meant to show "all orders," that difference is the gap between a screen that loads instantly and one that times out once there are a few thousand orders. The team caught this early and fixed it before it became a production problem — that's a good sign for how this project is being built, even though the feature itself isn't finished yet.

## Where things stand, honestly

- No working feature yet — this is pre-alpha, internal-tooling-in-progress.
- The two draft code files currently conflict with each other (they're named the same thing internally) and need to be reconciled before either can be used.
- No timeline is implied by the current state of the code; this document will be updated as the feature takes shape.

For a more detailed, engineering-oriented account of what's built and what's missing, see the [Technical Documentation](../technical/architecture.md) section.
