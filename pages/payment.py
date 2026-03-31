import reflex as rx
from components.navbar import navbar
from state.cart_state import CartState
from state.user_state import UserState

# ============================================================
# 💳 PAYMENT PAGE — Razorpay JS SDK Integration
# ============================================================
# Yahan Razorpay ka official JavaScript SDK use kiya hai.
# Jab user "Pay Now" button dabata hai, ek popup khulta hai
# jisme aapka naam aur amount automatically aa jaata hai.
# ============================================================

@rx.page(route="/payment", title="Checkout")
def payment() -> rx.Component:
    """
    Payment page:
    - Order summary dikhata hai (subtotal, tax, total)
    - Razorpay popup opens karta hai with aapka naam
    - Payment directly aapke Razorpay account mein jaata hai
    """
    return rx.box(

        # ✅ Step 1: Razorpay JS SDK load karo (zaroori hai)
        rx.script(src="https://checkout.razorpay.com/v1/checkout.js"),

        # ✅ Step 2: Payment function define karo
        # Yeh script Razorpay checkout popup open karta hai
        rx.script("""
            function openRazorpay(totalPayable) {

                // ⬇️ Yahan apna Razorpay Key ID daalo
                var options = {
                    "key": "rzp_test_SXXXTKxjUQWCkS",   // ✅ Your Razorpay Key

                    // Amount PAISE mein hota hai (1 rupee = 100 paise)
                    "amount": Math.round(totalPayable * 100),

                    "currency": "INR",

                    // ✏️ Yeh naam Razorpay popup ke upar dikhai deta hai
                    "name": "Surya Prakash Gupta",   // ✅ Your Name

                    "description": "ShopSmart AI Purchase",

                    // Razorpay page ka color theme
                    "theme": {
                        "color": "#3B82F6"
                    },

                    // Jab payment successful ho
                    "handler": function(response) {
                        alert("✅ Payment Successful!\\nPayment ID: " + response.razorpay_payment_id);
                        // Optional: yahan /order-success page par redirect kar sakte ho
                        window.location.href = "/";
                    },

                    // Agar user popup band kare
                    "modal": {
                        "ondismiss": function() {
                            console.log("Payment window closed by user.");
                        }
                    }
                };

                // Razorpay object banao aur popup kholo
                var rzp = new Razorpay(options);
                rzp.open();
            }
        """),

        navbar(),

        rx.container(
            rx.vstack(
                rx.heading(
                    "Order Summary",
                    size="8",
                    margin_top="2rem",
                    margin_bottom="1rem",
                ),

                rx.grid(

                    # ── Left Column: Shipping & Security ──────────────────
                    rx.vstack(

                        # Security Card
                        rx.card(
                            rx.vstack(
                                rx.hstack(
                                    rx.icon(tag="shield-check", size=24, color="blue"),
                                    rx.heading("Secure Checkout", size="4"),
                                    spacing="2",
                                ),
                                rx.divider(),
                                rx.text(
                                    "Your payment is 100% secure and encrypted.",
                                    size="2",
                                    color="gray",
                                ),
                                rx.text(
                                    "Powered by Razorpay Payment Gateway.",
                                    size="2",
                                    color="gray",
                                ),
                                rx.badge("Test Mode Active", color_scheme="orange"),
                                width="100%",
                                align_items="start",
                                spacing="4",
                            ),
                            padding="1.5rem",
                            width="100%",
                            shadow="md",
                        ),

                        # Shipping Info Card
                        rx.card(
                            rx.vstack(
                                rx.heading("Shipping Information", size="4"),
                                rx.divider(),
                                rx.text(UserState.customer_display_name, weight="bold"),
                                rx.text(
                                    "Standard Delivery (3-5 business days)",
                                    size="2",
                                ),
                                rx.text(
                                    "Free Shipping on this order",
                                    size="2",
                                    color="green",
                                ),
                                width="100%",
                                align_items="start",
                                spacing="4",
                            ),
                            padding="1.5rem",
                            width="100%",
                            shadow="md",
                            margin_top="1rem",
                        ),

                        width="100%",
                    ),

                    # ── Right Column: Price Summary + Pay Button ───────────
                    rx.card(
                        rx.vstack(
                            rx.heading(
                                "Price Summary",
                                size="4",
                                margin_bottom="1rem",
                            ),

                            # Subtotal row
                            rx.hstack(
                                rx.text("Subtotal", color="gray"),
                                rx.spacer(),
                                rx.text("₹", CartState.total_price),
                                width="100%",
                            ),

                            # Tax row
                            rx.hstack(
                                rx.text("Tax (GST 18%)", color="gray"),
                                rx.spacer(),
                                rx.text("₹", CartState.tax_amount),
                                width="100%",
                            ),

                            # Delivery row
                            rx.hstack(
                                rx.text("Delivery Charges", color="gray"),
                                rx.spacer(),
                                rx.text("FREE", color="green"),
                                width="100%",
                            ),

                            rx.divider(margin_y="1rem"),

                            # Total Payable row
                            rx.hstack(
                                rx.text("Total Payable", size="5", weight="bold"),
                                rx.spacer(),
                                rx.text(
                                    "₹",
                                    CartState.total_payable,
                                    size="5",
                                    weight="bold",
                                    color="blue",
                                ),
                                width="100%",
                            ),

                            # Info box
                            rx.callout(
                                rx.hstack(
                                    rx.icon(tag="info", size=16),
                                    rx.text(
                                        "Click 'Pay Now' to open Razorpay secure payment popup.",
                                        size="2",
                                    ),
                                    spacing="2",
                                    align="center",
                                ),
                                color_scheme="blue",
                                variant="surface",
                                margin_top="1rem",
                                width="100%",
                            ),

                            # ✅ PAY NOW BUTTON
                            # on_click = JavaScript function call karta hai
                            # CartState.total_payable = actual amount state se aata hai
                            rx.button(
                                rx.icon(tag="credit-card", size=18),
                                "Pay Now with Razorpay",
                                color_scheme="blue",
                                size="4",
                                width="100%",
                                margin_top="1rem",
                                on_click=rx.call_script(
                                    f"openRazorpay({CartState.total_payable})"
                                ),
                            ),

                            rx.text(
                                "A secure Razorpay popup will open — no redirect needed.",
                                size="1",
                                color="gray",
                                text_align="center",
                                margin_top="0.5rem",
                                width="100%",
                            ),

                            width="100%",
                            align_items="start",
                        ),
                        padding="2rem",
                        width="100%",
                        shadow="lg",
                        background_color="#fff",
                    ),

                    columns="2",
                    spacing="6",
                    width="100%",
                    margin_top="1rem",
                ),

                width="100%",
                align_items="center",
            ),
            size="3",
        ),

        background_color="#94dfe4",
        min_height="100vh",
    )