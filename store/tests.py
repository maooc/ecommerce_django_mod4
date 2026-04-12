from django.test import TestCase
from django.contrib.auth.models import User
from .models import Customer, Product, Order, OrderItem


class OrderModelTests(TestCase):
    def setUp(self):
        # 创建测试用户和客户
        self.user = User.objects.create_user(username='testuser', password='testpass')
        self.customer = Customer.objects.create(user=self.user, name='Test Customer', email='test@example.com')
        
        # 创建测试产品
        self.physical_product = Product.objects.create(name='Physical Item', price=10.0, digital=False)
        self.digital_product = Product.objects.create(name='Digital Item', price=5.0, digital=True)
        
        # 创建订单
        self.order = Order.objects.create(customer=self.customer, complete=False)
    
    def test_get_cart_total_with_single_item(self):
        """测试单个商品的购物车总价计算"""
        OrderItem.objects.create(product=self.physical_product, order=self.order, quantity=2)
        self.assertEqual(self.order.get_cart_total, 20.0)
    
    def test_get_cart_total_with_multiple_items(self):
        """测试多个商品的购物车总价计算"""
        OrderItem.objects.create(product=self.physical_product, order=self.order, quantity=2)
        OrderItem.objects.create(product=self.digital_product, order=self.order, quantity=3)
        self.assertEqual(self.order.get_cart_total, 35.0)
    
    def test_get_cart_total_with_empty_order(self):
        """测试空订单的购物车总价为0"""
        self.assertEqual(self.order.get_cart_total, 0)
    
    def test_get_cart_items_with_single_item(self):
        """测试单个商品的购物车商品数"""
        OrderItem.objects.create(product=self.physical_product, order=self.order, quantity=2)
        self.assertEqual(self.order.get_cart_items, 2)
    
    def test_get_cart_items_with_multiple_items(self):
        """测试多个商品的购物车商品总数"""
        OrderItem.objects.create(product=self.physical_product, order=self.order, quantity=2)
        OrderItem.objects.create(product=self.digital_product, order=self.order, quantity=3)
        self.assertEqual(self.order.get_cart_items, 5)
    
    def test_get_cart_items_with_empty_order(self):
        """测试空订单的商品数为0"""
        self.assertEqual(self.order.get_cart_items, 0)
    
    def test_shipping_with_physical_product(self):
        """测试包含实体商品的订单需要物流"""
        OrderItem.objects.create(product=self.physical_product, order=self.order, quantity=1)
        self.assertTrue(self.order.shipping)
    
    def test_shipping_with_digital_product_only(self):
        """测试仅包含数字商品的订单不需要物流"""
        OrderItem.objects.create(product=self.digital_product, order=self.order, quantity=1)
        self.assertFalse(self.order.shipping)
    
    def test_shipping_with_mixed_products(self):
        """测试同时包含实体和数字商品的订单需要物流"""
        OrderItem.objects.create(product=self.physical_product, order=self.order, quantity=1)
        OrderItem.objects.create(product=self.digital_product, order=self.order, quantity=1)
        self.assertTrue(self.order.shipping)
    
    def test_shipping_with_empty_order(self):
        """测试空订单不需要物流"""
        self.assertFalse(self.order.shipping)


class OrderItemModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username='testuser2', password='testpass')
        self.customer = Customer.objects.create(user=self.user, name='Test Customer 2', email='test2@example.com')
        self.product = Product.objects.create(name='Test Product', price=15.0, digital=False)
        self.order = Order.objects.create(customer=self.customer, complete=False)
    
    def test_get_total_with_quantity_one(self):
        """测试数量为1的商品总价"""
        order_item = OrderItem.objects.create(product=self.product, order=self.order, quantity=1)
        self.assertEqual(order_item.get_total, 15.0)
    
    def test_get_total_with_quantity_multiple(self):
        """测试数量大于1的商品总价"""
        order_item = OrderItem.objects.create(product=self.product, order=self.order, quantity=5)
        self.assertEqual(order_item.get_total, 75.0)
    
    def test_get_total_with_zero_quantity(self):
        """测试数量为0的商品总价为0"""
        order_item = OrderItem.objects.create(product=self.product, order=self.order, quantity=0)
        self.assertEqual(order_item.get_total, 0)
