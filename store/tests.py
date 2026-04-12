from django.test import TestCase
from django.contrib.auth.models import User
from .models import Customer, Product, Order, OrderItem

class OrderItemModelTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.customer = Customer.objects.create(
            user=self.user,
            name='Test Customer',
            email='test@example.com'
        )
        self.product = Product.objects.create(
            name='Test Product',
            price=10.00,
            digital=False
        )
        self.order = Order.objects.create(
            customer=self.customer,
            complete=False
        )

    def test_get_total_with_positive_quantity(self):
        order_item = OrderItem.objects.create(
            product=self.product,
            order=self.order,
            quantity=3
        )
        self.assertEqual(order_item.get_total, 30.00)

    def test_get_total_with_zero_quantity(self):
        order_item = OrderItem.objects.create(
            product=self.product,
            order=self.order,
            quantity=0
        )
        self.assertEqual(order_item.get_total, 0.00)

    def test_get_total_with_different_price(self):
        expensive_product = Product.objects.create(
            name='Expensive Product',
            price=25.50,
            digital=False
        )
        order_item = OrderItem.objects.create(
            product=expensive_product,
            order=self.order,
            quantity=2
        )
        self.assertEqual(order_item.get_total, 51.00)


class OrderModelTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.customer = Customer.objects.create(
            user=self.user,
            name='Test Customer',
            email='test@example.com'
        )
        self.product1 = Product.objects.create(
            name='Product 1',
            price=10.00,
            digital=False
        )
        self.product2 = Product.objects.create(
            name='Product 2',
            price=15.00,
            digital=False
        )
        self.order = Order.objects.create(
            customer=self.customer,
            complete=False
        )

    def test_get_cart_total_with_multiple_items(self):
        OrderItem.objects.create(
            product=self.product1,
            order=self.order,
            quantity=2
        )
        OrderItem.objects.create(
            product=self.product2,
            order=self.order,
            quantity=1
        )
        self.assertEqual(self.order.get_cart_total, 35.00)

    def test_get_cart_total_with_no_items(self):
        self.assertEqual(self.order.get_cart_total, 0)

    def test_get_cart_total_with_single_item(self):
        OrderItem.objects.create(
            product=self.product1,
            order=self.order,
            quantity=5
        )
        self.assertEqual(self.order.get_cart_total, 50.00)

    def test_get_cart_items_with_multiple_items(self):
        OrderItem.objects.create(
            product=self.product1,
            order=self.order,
            quantity=2
        )
        OrderItem.objects.create(
            product=self.product2,
            order=self.order,
            quantity=3
        )
        self.assertEqual(self.order.get_cart_items, 5)

    def test_get_cart_items_with_no_items(self):
        self.assertEqual(self.order.get_cart_items, 0)

    def test_get_cart_items_with_single_item(self):
        OrderItem.objects.create(
            product=self.product1,
            order=self.order,
            quantity=7
        )
        self.assertEqual(self.order.get_cart_items, 7)

    def test_shipping_with_physical_product(self):
        OrderItem.objects.create(
            product=self.product1,
            order=self.order,
            quantity=1
        )
        self.assertTrue(self.order.shipping)

    def test_shipping_with_digital_product_only(self):
        digital_product = Product.objects.create(
            name='Digital Product',
            price=20.00,
            digital=True
        )
        OrderItem.objects.create(
            product=digital_product,
            order=self.order,
            quantity=1
        )
        self.assertFalse(self.order.shipping)

    def test_shipping_with_mixed_products(self):
        digital_product = Product.objects.create(
            name='Digital Product',
            price=20.00,
            digital=True
        )
        OrderItem.objects.create(
            product=digital_product,
            order=self.order,
            quantity=1
        )
        OrderItem.objects.create(
            product=self.product1,
            order=self.order,
            quantity=1
        )
        self.assertTrue(self.order.shipping)

    def test_shipping_with_no_items(self):
        self.assertFalse(self.order.shipping)
