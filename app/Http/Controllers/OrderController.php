<?php

namespace App\Http\Controllers;

use App\Models\Order;
use App\Models\CartItem;
use Illuminate\Http\Request;

class OrderController extends Controller
{
    public function index()
    {
        /**
         * We can load only customer specific orders and use relationships with item which will reduce unlimited query calling.
         * For that, we will need to setup the Relationships Eloquent with Order, Customer and Item
         * * */
        //So the Order calling should be - 
        $orders = Order::with(['items','customer'])
            ->withCount('items')
            ->get();
        /**
         * We can call the relation as 'customer' with Customer table and 'items' for Item list
         * 
         *  */    
        $orderData = $orders->map(function ($order) {
            //  Firstly we can get the last added cart item
            $lastAddedToCart = $order->items()
                ->orderByDesc('created_at')
                ->first()
                ->created_at ?? null;

            /**
             * then check the order STATUS in this loop if it is completed or pending
             */
            $completedOrderExists = $order->status === 'completed';

            // Calculate total amount
            $totalAmount = $order->items->sum(function ($item) {
                return $item->price * $item->quantity;
            });

            
            return [
                'order_id' => $order->id,
                'customer_name' => $order->customer->name,
                'total_amount' => $totalAmount,
                'items_count' => $order->items_count,  
                'last_added_to_cart' => $lastAddedToCart,
                'completed_order_exists' => $completedOrderExists,
                'completed_at' => $order->completed_at, 
                'created_at' => $order->created_at,
            ];
        });
        
        // Sort orders by completed_at using Laravel collections
        $sortedOrderData = $orderData->sortByDesc('completed_at')->values();

        return view('orders.index', ['orders' => $sortedOrderData]);

        /***
         * KEY NOTES:
         * ---------
         * Instead of calling multiple database queries in loops we can use Eager method to call them in one query. With eager loading and using relationships, we avoid making separate queries inside loops.
         * We can use laravel's map and sortByDesc used to process and sort the data efficiently.
         * A nice idea could be moving all logics to models, services instead of controller which makes the code cleaner and easier to maintain.
         * 
         */

         
         /*
        //OLD CODES

        $orders = Order::all();
        $orderData = [];

        foreach ($orders as $order) {
            $customer = $order->customer;
            $items = $order->items;
            $totalAmount = 0;
            $itemsCount = 0;

            foreach ($items as $item) {
                $product = $item->product;
                $totalAmount += $item->price * $item->quantity;
                $itemsCount++;
            }

            $lastAddedToCart = CartItem::where('order_id', $order->id)
                ->orderByDesc('created_at')
                ->first()
                ->created_at ?? null;

            $completedOrderExists = Order::where('id', $order->id)
                ->where('status', 'completed')
                ->exists();

            $orderData[] = [
                'order_id' => $order->id,
                'customer_name' => $customer->name,
                'total_amount' => $totalAmount,
                'items_count' => $itemsCount,
                'last_added_to_cart' => $lastAddedToCart,
                'completed_order_exists' => $completedOrderExists,
                'created_at' => $order->created_at,
            ];
        }

        usort($orderData, function($a, $b) {
            $aCompletedAt = Order::where('id', $a['order_id'])
                ->where('status', 'completed')
                ->orderByDesc('completed_at')
                ->first()
                ->completed_at ?? null;

            $bCompletedAt = Order::where('id', $b['order_id'])
                ->where('status', 'completed')
                ->orderByDesc('completed_at')
                ->first()
                ->completed_at ?? null;

            return strtotime($bCompletedAt) - strtotime($aCompletedAt);
        });

        return view('orders.index', ['orders' => $orderData]);
        */
    }
}

