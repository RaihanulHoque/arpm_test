<?php

namespace App\Http\Controllers;

use App\Models\Order;

class OrderController extends Controller
{
    public function index()
    {
        // Eager load customer and items relationships to avoid N+1 queries
        $orders = Order::with(['customer', 'items.product'])
            ->withCount('items')
            ->get();

        $orderData = $orders->map(function ($order) {
            // Calculate total amount
            $totalAmount = $order->items->sum(function ($item) {
                return $item->price * $item->quantity;
            });

            // Get the last added cart item timestamp
            $lastAddedToCart = $order->items()
                ->orderByDesc('created_at')
                ->first()
                ->created_at ?? null;

            // Check if the order is completed
            $completedOrderExists = $order->status === 'completed';

            return [
                'order_id' => $order->id,
                'customer_name' => $order->customer->name,
                'total_amount' => $totalAmount,
                'items_count' => $order->items_count, // Used eager-loaded count
                'last_added_to_cart' => $lastAddedToCart,
                'completed_order_exists' => $completedOrderExists,
                'completed_at' => $order->completed_at, // Assuming there's a completed_at column
                'created_at' => $order->created_at,
            ];
        });

        // Sort orders by completed_at using Laravel collections
        $sortedOrderData = $orderData->sortByDesc('completed_at')->values();

        return view('orders.index', ['orders' => $sortedOrderData]);
    }
}
