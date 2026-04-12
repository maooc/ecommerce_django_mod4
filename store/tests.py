from django.test import TestCase
from django.contrib.auth.models import User
from store.models import Customer, Product, Order, OrderItem


class OrderItemModelTests(TestCase):
    def setUp(self):
        self.customer = Customer.objects.create(name="测试用户", email="test@example.com")
        self.product = Product.objects.create(name="测试商品", price=99.9)
        self.order = Order.objects.create(customer=self.customer, complete=False)

    def test_get_total(self):
        order_item = OrderItem.objects.create(
            product=self.product,
            order=self.order,
            quantity=3
        )
        self.assertAlmostEqual(order_item.get_total, 299.7, places=2)

    def test_get_total_with_zero_quantity(self):
        order_item = OrderItem.objects.create(
            product=self.product,
            order=self.order,
            quantity=0
        )
        self.assertEqual(order_item.get_total, 0)

    def test_get_total_with_large_quantity(self):
        order_item = OrderItem.objects.create(
            product=self.product,
            order=self.order,
            quantity=100
        )
        self.assertEqual(order_item.get_total, 9990.0)


class OrderModelTests(TestCase):
    def setUp(self):
        self.customer = Customer.objects.create(name="测试用户", email="test@example.com")
        self.product1 = Product.objects.create(name="商品1", price=100.0)
        self.product2 = Product.objects.create(name="商品2", price=50.0)
        self.order = Order.objects.create(customer=self.customer, complete=False)

    def test_get_cart_items_empty_order(self):
        self.assertEqual(self.order.get_cart_items, 0)

    def test_get_cart_items_with_multiple_items(self):
        OrderItem.objects.create(product=self.product1, order=self.order, quantity=2)
        OrderItem.objects.create(product=self.product2, order=self.order, quantity=3)
        self.assertEqual(self.order.get_cart_items, 5)

    def test_get_cart_total_empty_order(self):
        self.assertEqual(self.order.get_cart_total, 0)

    def test_get_cart_total_with_multiple_items(self):
        OrderItem.objects.create(product=self.product1, order=self.order, quantity=2)
        OrderItem.objects.create(product=self.product2, order=self.order, quantity=3)
        expected_total = 100.0 * 2 + 50.0 * 3
        self.assertEqual(self.order.get_cart_total, expected_total)

    def test_shipping_with_no_digital_products(self):
        self.product1.digital = False
        self.product1.save()
        OrderItem.objects.create(product=self.product1, order=self.order, quantity=1)
        self.assertTrue(self.order.shipping)

    def test_shipping_with_all_digital_products(self):
        self.product1.digital = True
        self.product1.save()
        self.product2.digital = True
        self.product2.save()
        OrderItem.objects.create(product=self.product1, order=self.order, quantity=1)
        OrderItem.objects.create(product=self.product2, order=self.order, quantity=1)
        self.assertFalse(self.order.shipping)

    def test_shipping_with_mixed_products(self):
        self.product1.digital = True
        self.product1.save()
        self.product2.digital = False
        self.product2.save()
        OrderItem.objects.create(product=self.product1, order=self.order, quantity=1)
        OrderItem.objects.create(product=self.product2, order=self.order, quantity=1)
        self.assertTrue(self.order.shipping)

    def test_shipping_empty_order(self):
        self.assertFalse(self.order.shipping)


class ProductModelTests(TestCase):
    def test_image_url_with_no_image(self):
        product = Product.objects.create(name="无图商品", price=10.0)
        self.assertEqual(product.imageURL, '')

    def test_str_representation(self):
        product = Product.objects.create(name="测试商品", price=10.0)
        self.assertEqual(str(product), "测试商品")


class CustomerModelTests(TestCase):
    def test_str_representation(self):
        customer = Customer.objects.create(name="张三", email="zhangsan@example.com")
        self.assertEqual(str(customer), "张三")

    def test_customer_with_user(self):
        user = User.objects.create_user(username="testuser", password="testpass123")
        customer = Customer.objects.create(user=user, name="李四", email="lisi@example.com")
        self.assertEqual(customer.user.username, "testuser")
