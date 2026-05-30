#!/usr/bin/env python
import os
import sys

# Boot django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'delivery_system.settings')
try:
    import django
    django.setup()
except Exception as e:
    print(f"Error setting up Django framework setup: {e}")
    sys.exit(1)

from django.utils import timezone
from core.models import CigaretteBrand, RetailClient, Driver, Order, OrderItem, Delivery, DeliveryLog
from datetime import datetime, date

def parse_iso_datetime(iso_str):
    if not iso_str:
        return None
    try:
        # replace Z prefix with utc timezone spec to let python parsing handle correctly
        iso_str = iso_str.replace('Z', '+00:00')
        return datetime.fromisoformat(iso_str)
    except Exception as e:
        print(f"Failed parsing timestamp '{iso_str}': {e}. Using timezone.now() instead.")
        return timezone.now()

def parse_date(date_str):
    if not date_str:
        return date.today()
    try:
        return datetime.strptime(date_str, "%Y-%m-%d").date()
    except Exception:
        return date.today()

def seed_database():
    print("--------------------------------------------------")
    print("🚀 STARTING CIGDELIVER DAVAO SYSTEM SEED PROCESS")
    print("--------------------------------------------------")
    
    # 1. Clear database tables cleanly
    print("Wiping old objects...")
    DeliveryLog.objects.all().delete()
    Delivery.objects.all().delete()
    OrderItem.objects.all().delete()
    Order.objects.all().delete()
    Driver.objects.all().delete()
    RetailClient.objects.all().delete()
    CigaretteBrand.objects.all().delete()
    
    # 2. Add Cigarette Brands
    print("Seeding Cigarette Brands...")
    brands_data = [
        {
            'id': 'brand-1',
            'name': 'Marlboro Red 20s',
            'sku': 'MRL-RED-20',
            'pack_size': 20,
            'packs_per_carton': 10,
            'price_per_carton': 580,
            'price_per_pack': 58,
            'stock_cartons': 45,
            'is_active': True,
        },
        {
            'id': 'brand-2',
            'name': 'Marlboro Lights 20s',
            'sku': 'MRL-LGT-20',
            'pack_size': 20,
            'packs_per_carton': 10,
            'price_per_carton': 570,
            'price_per_pack': 57,
            'stock_cartons': 32,
            'is_active': True,
        },
        {
            'id': 'brand-3',
            'name': 'Philip Morris Blue 20s',
            'sku': 'PHM-BLU-20',
            'pack_size': 20,
            'packs_per_carton': 10,
            'price_per_carton': 520,
            'price_per_pack': 52,
            'stock_cartons': 18,
            'is_active': True,
        },
        {
            'id': 'brand-4',
            'name': 'Winston Red 20s',
            'sku': 'WIN-RED-20',
            'pack_size': 20,
            'packs_per_carton': 10,
            'price_per_carton': 490,
            'price_per_pack': 49,
            'stock_cartons': 60,
            'is_active': True,
        },
        {
            'id': 'brand-5',
            'name': 'Fortune Blue 20s',
            'sku': 'FRT-BLU-20',
            'pack_size': 20,
            'packs_per_carton': 10,
            'price_per_carton': 320,
            'price_per_pack': 32,
            'stock_cartons': 80,
            'is_active': True,
        },
        {
            'id': 'brand-6',
            'name': 'Fortune Menthol 20s',
            'sku': 'FRT-MNT-20',
            'pack_size': 20,
            'packs_per_carton': 10,
            'price_per_carton': 320,
            'price_per_pack': 32,
            'stock_cartons': 15,
            'is_active': True,
        },
        {
            'id': 'brand-7',
            'name': 'Camel Filters 20s',
            'sku': 'CML-FLT-20',
            'pack_size': 20,
            'packs_per_carton': 10,
            'price_per_carton': 510,
            'price_per_pack': 51,
            'stock_cartons': 28,
            'is_active': True,
        },
        {
            'id': 'brand-8',
            'name': 'Hope Luxury 20s',
            'sku': 'HOP-LUX-20',
            'pack_size': 20,
            'packs_per_carton': 10,
            'price_per_carton': 280,
            'price_per_pack': 28,
            'stock_cartons': 9,
            'is_active': True,
        },
        {
            'id': 'brand-9',
            'name': 'Mighty Red 20s',
            'sku': 'MGT-RED-20',
            'pack_size': 20,
            'packs_per_carton': 10,
            'price_per_carton': 260,
            'price_per_pack': 26,
            'stock_cartons': 55,
            'is_active': True,
        },
        {
            'id': 'brand-10',
            'name': 'Champion Menthol 20s',
            'sku': 'CHP-MNT-20',
            'pack_size': 20,
            'packs_per_carton': 10,
            'price_per_carton': 240,
            'price_per_pack': 24,
            'stock_cartons': 70,
            'is_active': True,
        }
    ]
    for b in brands_data:
        CigaretteBrand.objects.create(**b)

    # 3. Add Clients
    print("Seeding Clients...")
    clients_data = [
        {
            'id': 'client-1',
            'business_name': 'Dela Cruz Store',
            'owner_name': 'Maria Dela Cruz',
            'phone': '0917-123-4567',
            'email': 'maria.dc@gmail.com',
            'address': 'Brgy. Poblacion, Davao City',
            'city': 'Davao City',
            'client_type': 'SARI_SARI',
            'credit_limit': 15000,
            'is_active': True,
        },
        {
            'id': 'client-2',
            'business_name': 'SM Minimart Buhangin',
            'owner_name': 'John Smith',
            'phone': '0920-987-6543',
            'email': 'buhangin.minimart@sm.com.ph',
            'address': 'Buhangin, Davao City',
            'city': 'Davao City',
            'client_type': 'CONVENIENCE',
            'credit_limit': 100000,
            'is_active': True,
        },
        {
            'id': 'client-3',
            'business_name': 'Reyes Tobacco Shop',
            'owner_name': 'Pedro Reyes',
            'phone': '0918-444-5555',
            'email': 'preyes.tobacco@yahoo.com',
            'address': 'Toril, Davao City',
            'city': 'Davao City',
            'client_type': 'TOBACCO_SHOP',
            'credit_limit': 50000,
            'is_active': True,
        },
        {
            'id': 'client-4',
            'business_name': "Juan's Wholesale",
            'owner_name': 'Juan Ponce',
            'phone': '0909-777-8888',
            'email': 'juan.ponce@gmail.com',
            'address': 'Bankerohan, Davao City',
            'city': 'Davao City',
            'client_type': 'WHOLESALE',
            'credit_limit': 250000,
            'is_active': True,
        },
        {
            'id': 'client-5',
            'business_name': "Aling Nena's Store",
            'owner_name': 'Nena Gonzales',
            'phone': '0945-333-2222',
            'email': '',
            'address': 'Agdao, Davao City',
            'city': 'Davao City',
            'client_type': 'SARI_SARI',
            'credit_limit': 10000,
            'is_active': True,
        },
        {
            'id': 'client-6',
            'business_name': '7-Eleven Lanang',
            'owner_name': 'Branch Manager',
            'phone': '0999-555-4444',
            'email': 'branch711.lanang@7eleven.com.ph',
            'address': 'Lanang, Davao City',
            'city': 'Davao City',
            'client_type': 'CONVENIENCE',
            'credit_limit': 80000,
            'is_active': True,
        },
        {
            'id': 'client-7',
            'business_name': 'Tabako ni Pedro',
            'owner_name': 'Pedro Penduko',
            'phone': '0932-666-7777',
            'email': 'pedro.penduko@gmail.com',
            'address': 'Matina, Davao City',
            'city': 'Davao City',
            'client_type': 'TOBACCO_SHOP',
            'credit_limit': 30000,
            'is_active': True,
        },
        {
            'id': 'client-8',
            'business_name': 'Gonzales Wholesale',
            'owner_name': 'Arthur Gonzales',
            'phone': '0915-888-9999',
            'email': 'arthur.g@gonzalescorp.com',
            'address': 'Uyanguren, Davao City',
            'city': 'Davao City',
            'client_type': 'WHOLESALE',
            'credit_limit': 350000,
            'is_active': True,
        }
    ]
    for c in clients_data:
        RetailClient.objects.create(**c)

    # 4. Add Drivers
    print("Seeding Drivers...")
    drivers_data = [
        {
            'id': 'driver-1',
            'full_name': 'Jose Reyes',
            'phone': '0908-111-2222',
            'license_number': 'N01-12-345678',
            'vehicle_type': 'MOTORCYCLE',
            'vehicle_plate': 'MC-12345',
            'max_cartons': 15,
            'is_available': True,
        },
        {
            'id': 'driver-2',
            'full_name': 'Mark Santos',
            'phone': '0919-222-3333',
            'license_number': 'N02-08-987654',
            'vehicle_type': 'MULTICAB',
            'vehicle_plate': 'MCB-9876',
            'max_cartons': 40,
            'is_available': True,
        },
        {
            'id': 'driver-3',
            'full_name': 'Carlos Rivera',
            'phone': '0922-333-4444',
            'license_number': 'N03-15-555666',
            'vehicle_type': 'VAN',
            'vehicle_plate': 'VAN-5555',
            'max_cartons': 80,
            'is_available': True,
        },
        {
            'id': 'driver-4',
            'full_name': 'Allan Bautista',
            'phone': '0917-444-5555',
            'license_number': 'N04-20-777888',
            'vehicle_type': 'MULTICAB',
            'vehicle_plate': 'MCB-7777',
            'max_cartons': 40,
            'is_available': True,
        },
        {
            'id': 'driver-5',
            'full_name': 'Danny Flores',
            'phone': '0945-555-6666',
            'license_number': 'N05-25-111222',
            'vehicle_type': 'TRUCK',
            'vehicle_plate': 'TRK-1111',
            'max_cartons': 150,
            'is_available': True,
        }
    ]
    for d in drivers_data:
        Driver.objects.create(**d)

    # 5. Add Orders
    print("Seeding Orders...")
    orders_data = [
        {
            'id': 'order-1',
            'order_number': 'ORD-A1B2C3',
            'client_id': 'client-1',
            'order_date': '2026-05-28',
            'status': 'COMPLETED',
            'notes': 'Deliver early in the morning please.',
        },
        {
            'id': 'order-2',
            'order_number': 'ORD-7FA91B',
            'client_id': 'client-3',
            'order_date': '2026-05-28',
            'status': 'COMPLETED',
            'notes': 'Deliver to back entrance.',
        },
        {
            'id': 'order-3',
            'order_number': 'ORD-2EE62C',
            'client_id': 'client-5',
            'order_date': '2026-05-28',
            'status': 'COMPLETED',
            'notes': '',
        },
        {
            'id': 'order-4',
            'order_number': 'ORD-10F7BA',
            'client_id': 'client-2',
            'order_date': '2026-05-29',
            'status': 'SCHEDULED',
            'notes': 'Urgent stocking needed.',
        },
        {
            'id': 'order-5',
            'order_number': 'ORD-55AA98',
            'client_id': 'client-4',
            'order_date': '2026-05-29',
            'status': 'SCHEDULED',
            'notes': 'Bulk purchase discount applied',
        },
        {
            'id': 'order-6',
            'order_number': 'ORD-98CE3D',
            'client_id': 'client-6',
            'order_date': '2026-05-29',
            'status': 'SCHEDULED',
            'notes': 'Match price per carton agreement.',
        },
        {
            'id': 'order-7',
            'order_number': 'ORD-D1B994',
            'client_id': 'client-7',
            'order_date': '2026-05-29',
            'status': 'SCHEDULED',
            'notes': '',
        },
        {
            'id': 'order-8',
            'order_number': 'ORD-C2E4A9',
            'client_id': 'client-8',
            'order_date': '2026-05-29',
            'status': 'CONFIRMED',
            'notes': 'Please assign Van or Truck due to bulk volume.',
        },
        {
            'id': 'order-9',
            'order_number': 'ORD-893BFD',
            'client_id': 'client-1',
            'order_date': '2026-05-29',
            'status': 'CONFIRMED',
            'notes': 'Reorder of standard packs.',
        },
        {
            'id': 'order-10',
            'order_number': 'ORD-FF9900',
            'client_id': 'client-1',
            'order_date': '2026-05-30',
            'status': 'SCHEDULED',
            'notes': 'Advance scheduling.',
        },
        {
            'id': 'order-11',
            'order_number': 'ORD-1122AA',
            'client_id': 'client-2',
            'order_date': '2026-05-30',
            'status': 'SCHEDULED',
            'notes': '',
        },
        {
            'id': 'order-12',
            'order_number': 'ORD-BB33CC',
            'client_id': 'client-4',
            'order_date': '2026-05-30',
            'status': 'SCHEDULED',
            'notes': 'Weekend stocking request.',
        },
        {
            'id': 'order-13',
            'order_number': 'ORD-EE44DD',
            'client_id': 'client-5',
            'order_date': '2026-05-30',
            'status': 'SCHEDULED',
            'notes': '',
        },
        {
            'id': 'order-14',
            'order_number': 'ORD-8811AA',
            'client_id': 'client-3',
            'order_date': '2026-05-29',
            'status': 'CONFIRMED',
            'notes': '',
        },
        {
            'id': 'order-15',
            'order_number': 'ORD-CC00EE',
            'client_id': 'client-7',
            'order_date': '2026-05-29',
            'status': 'CONFIRMED',
            'notes': 'Urgent, requested for tomorrow earliest slot.',
        },
        {
            'id': 'order-16',
            'order_number': 'ORD-DRAFT1',
            'client_id': 'client-2',
            'order_date': '2026-05-29',
            'status': 'DRAFT',
            'notes': 'Client still negotiating quantities.',
        },
        {
            'id': 'order-17',
            'order_number': 'ORD-PEND01',
            'client_id': 'client-4',
            'order_date': '2026-05-29',
            'status': 'PENDING',
            'notes': 'Check credit threshold before confirmation.',
        },
        {
            'id': 'order-18',
            'order_number': 'ORD-PEND02',
            'client_id': 'client-6',
            'order_date': '2026-05-29',
            'status': 'PENDING',
            'notes': '',
        },
        {
            'id': 'order-19',
            'order_number': 'ORD-CANC01',
            'client_id': 'client-1',
            'order_date': '2026-05-28',
            'status': 'CANCELLED',
            'notes': 'Duplicate order, client cancelled phone call.',
        },
        {
            'id': 'order-20',
            'order_number': 'ORD-DRAFT2',
            'client_id': 'client-8',
            'order_date': '2026-05-29',
            'status': 'DRAFT',
            'notes': 'Awaiting stock levels check.',
        }
    ]
    for o in orders_data:
        o['order_date'] = parse_date(o['order_date'])
        Order.objects.create(**o)

    # 6. Add Order Items
    print("Seeding Order Items...")
    items_data = [
        { 'id': 'item-1', 'order_id': 'order-1', 'brand_id': 'brand-1', 'quantity_cartons': 3, 'unit_price': 580, 'subtotal': 1740 },
        { 'id': 'item-2', 'order_id': 'order-1', 'brand_id': 'brand-3', 'quantity_cartons': 2, 'unit_price': 520, 'subtotal': 1040 },
        { 'id': 'item-3', 'order_id': 'order-2', 'brand_id': 'brand-2', 'quantity_cartons': 5, 'unit_price': 570, 'subtotal': 2850 },
        { 'id': 'item-4', 'order_id': 'order-2', 'brand_id': 'brand-4', 'quantity_cartons': 10, 'unit_price': 490, 'subtotal': 4900 },
        { 'id': 'item-5', 'order_id': 'order-3', 'brand_id': 'brand-5', 'quantity_cartons': 8, 'unit_price': 320, 'subtotal': 2560 },
        { 'id': 'item-6', 'order_id': 'order-3', 'brand_id': 'brand-6', 'quantity_cartons': 3, 'unit_price': 320, 'subtotal': 960 },
        { 'id': 'item-7', 'order_id': 'order-4', 'brand_id': 'brand-1', 'quantity_cartons': 5, 'unit_price': 580, 'subtotal': 2900 },
        { 'id': 'item-8', 'order_id': 'order-4', 'brand_id': 'brand-2', 'quantity_cartons': 5, 'unit_price': 570, 'subtotal': 2850 },
        { 'id': 'item-9', 'order_id': 'order-5', 'brand_id': 'brand-4', 'quantity_cartons': 25, 'unit_price': 490, 'subtotal': 12250 },
        { 'id': 'item-10', 'order_id': 'order-5', 'brand_id': 'brand-9', 'quantity_cartons': 30, 'unit_price': 260, 'subtotal': 7800 },
        { 'id': 'item-11', 'order_id': 'order-6', 'brand_id': 'brand-10', 'quantity_cartons': 8, 'unit_price': 240, 'subtotal': 1920 },
        { 'id': 'item-12', 'order_id': 'order-6', 'brand_id': 'brand-2', 'quantity_cartons': 4, 'unit_price': 570, 'subtotal': 2280 },
        { 'id': 'item-13', 'order_id': 'order-7', 'brand_id': 'brand-3', 'quantity_cartons': 12, 'unit_price': 520, 'subtotal': 6240 },
        { 'id': 'item-14', 'order_id': 'order-8', 'brand_id': 'brand-1', 'quantity_cartons': 50, 'unit_price': 580, 'subtotal': 29000 },
        { 'id': 'item-15', 'order_id': 'order-8', 'brand_id': 'brand-7', 'quantity_cartons': 20, 'unit_price': 510, 'subtotal': 10200 },
        { 'id': 'item-16', 'order_id': 'order-9', 'brand_id': 'brand-9', 'quantity_cartons': 10, 'unit_price': 260, 'subtotal': 2600 },
        { 'id': 'item-17', 'order_id': 'order-10', 'brand_id': 'brand-1', 'quantity_cartons': 4, 'unit_price': 580, 'subtotal': 2320 },
        { 'id': 'item-18', 'order_id': 'order-11', 'brand_id': 'brand-2', 'quantity_cartons': 12, 'unit_price': 570, 'subtotal': 6840 },
        { 'id': 'item-19', 'order_id': 'order-12', 'brand_id': 'brand-4', 'quantity_cartons': 30, 'unit_price': 490, 'subtotal': 14700 },
        { 'id': 'item-20', 'order_id': 'order-13', 'brand_id': 'brand-5', 'quantity_cartons': 8, 'unit_price': 320, 'subtotal': 2560 },
        { 'id': 'item-21', 'order_id': 'order-14', 'brand_id': 'brand-6', 'quantity_cartons': 2, 'unit_price': 320, 'subtotal': 640 },
        { 'id': 'item-22', 'order_id': 'order-15', 'brand_id': 'brand-8', 'quantity_cartons': 5, 'unit_price': 280, 'subtotal': 1400 },
        { 'id': 'item-23', 'order_id': 'order-16', 'brand_id': 'brand-2', 'quantity_cartons': 10, 'unit_price': 570, 'subtotal': 5700 },
        { 'id': 'item-24', 'order_id': 'order-17', 'brand_id': 'brand-4', 'quantity_cartons': 15, 'unit_price': 490, 'subtotal': 7350 },
        { 'id': 'item-25', 'order_id': 'order-18', 'brand_id': 'brand-6', 'quantity_cartons': 4, 'unit_price': 320, 'subtotal': 1280 },
        { 'id': 'item-26', 'order_id': 'order-19', 'brand_id': 'brand-1', 'quantity_cartons': 2, 'unit_price': 580, 'subtotal': 1160 },
        { 'id': 'item-27', 'order_id': 'order-20', 'brand_id': 'brand-8', 'quantity_cartons': 1, 'unit_price': 280, 'subtotal': 280 }
    ]
    for it in items_data:
        OrderItem.objects.create(**it)

    # 7. Add Deliveries
    print("Seeding Deliveries...")
    deliveries_data = [
        {
            'id': 'delivery-1',
            'delivery_number': 'DLV-D9F12A',
            'order_id': 'order-1',
            'driver_id': 'driver-1',
            'scheduled_date': '2026-05-28',
            'scheduled_time': '08:00',
            'actual_delivery_time': '2026-05-28T08:35:00Z',
            'status': 'DELIVERED',
            'priority': 'NORMAL',
            'delivery_notes': 'Completed without issues.',
        },
        {
            'id': 'delivery-2',
            'delivery_number': 'DLV-E23B15',
            'order_id': 'order-2',
            'driver_id': 'driver-2',
            'scheduled_date': '2026-05-28',
            'scheduled_time': '09:00',
            'actual_delivery_time': '2026-05-28T09:40:00Z',
            'status': 'DELIVERED',
            'priority': 'NORMAL',
            'delivery_notes': 'Back entrance delivery successful.',
        },
        {
            'id': 'delivery-3',
            'delivery_number': 'DLV-F00CB1',
            'order_id': 'order-3',
            'driver_id': 'driver-4',
            'scheduled_date': '2026-05-28',
            'scheduled_time': '14:00',
            'actual_delivery_time': '2026-05-28T14:30:00Z',
            'status': 'DELIVERED',
            'priority': 'LOW',
            'delivery_notes': '',
        },
        {
            'id': 'delivery-4',
            'delivery_number': 'DLV-31AA0D',
            'order_id': 'order-4',
            'driver_id': 'driver-1',
            'scheduled_date': '2026-05-29',
            'scheduled_time': '08:00',
            'status': 'IN_TRANSIT',
            'priority': 'HIGH',
            'delivery_notes': 'Client requested arrival before 9 AM opening.',
        },
        {
            'id': 'delivery-5',
            'delivery_number': 'DLV-7C2BEA',
            'order_id': 'order-5',
            'driver_id': 'driver-3',
            'scheduled_date': '2026-05-29',
            'scheduled_time': '09:00',
            'status': 'ASSIGNED',
            'priority': 'NORMAL',
            'delivery_notes': 'Needs help unloading due to heavier weight.',
        },
        {
            'id': 'delivery-6',
            'delivery_number': 'DLV-901BFC',
            'order_id': 'order-6',
            'driver_id': 'driver-2',
            'scheduled_date': '2026-05-29',
            'scheduled_time': '13:00',
            'status': 'ASSIGNED',
            'priority': 'NORMAL',
            'delivery_notes': '',
        },
        {
            'id': 'delivery-7',
            'delivery_number': 'DLV-BD4189',
            'order_id': 'order-7',
            'driver_id': None,
            'scheduled_date': '2026-05-29',
            'scheduled_time': '15:00',
            'status': 'PENDING',
            'priority': 'NORMAL',
            'delivery_notes': 'Awaiting driver allocation.',
        },
        {
            'id': 'delivery-8',
            'delivery_number': 'DLV-EEF012',
            'order_id': 'order-10',
            'driver_id': 'driver-1',
            'scheduled_date': '2026-05-30',
            'scheduled_time': '09:00',
            'status': 'ASSIGNED',
            'priority': 'NORMAL',
            'delivery_notes': '',
        },
        {
            'id': 'delivery-9',
            'delivery_number': 'DLV-11A0D4',
            'order_id': 'order-11',
            'driver_id': 'driver-4',
            'scheduled_date': '2026-05-30',
            'scheduled_time': '10:00',
            'status': 'ASSIGNED',
            'priority': 'NORMAL',
            'delivery_notes': '',
        },
        {
            'id': 'delivery-10',
            'delivery_number': 'DLV-CCB033',
            'order_id': 'order-12',
            'driver_id': 'driver-3',
            'scheduled_date': '2026-05-30',
            'scheduled_time': '11:00',
            'status': 'ASSIGNED',
            'priority': 'NORMAL',
            'delivery_notes': 'Weekend peak deliveries.',
        },
        {
            'id': 'delivery-11',
            'delivery_number': 'DLV-EED445',
            'order_id': 'order-13',
            'driver_id': None,
            'scheduled_date': '2026-05-30',
            'scheduled_time': '14:00',
            'status': 'PENDING',
            'priority': 'NORMAL',
            'delivery_notes': 'Check driver availability later.',
        },
        {
            'id': 'delivery-12',
            'delivery_number': 'DLV-FAIL01',
            'order_id': 'order-19',
            'driver_id': 'driver-1',
            'scheduled_date': '2026-05-28',
            'scheduled_time': '11:00',
            'status': 'FAILED',
            'priority': 'URGENT',
            'delivery_notes': 'Client cancelled at doorstep due to item discrepancy.',
        },
        {
            'id': 'delivery-13',
            'delivery_number': 'DLV-RESC01',
            'order_id': 'order-6',
            'driver_id': 'driver-2',
            'scheduled_date': '2026-05-30',
            'scheduled_time': '16:00',
            'status': 'RESCHEDULED',
            'priority': 'LOW',
            'delivery_notes': 'Moved due to driver truck failure. Re-assigned to Multicab.',
        },
        {
            'id': 'delivery-14',
            'delivery_number': 'DLV-HIST11',
            'order_id': 'order-3',
            'driver_id': 'driver-5',
            'scheduled_date': '2026-05-28',
            'scheduled_time': '15:00',
            'actual_delivery_time': '2026-05-28T15:22:00Z',
            'status': 'DELIVERED',
            'priority': 'NORMAL',
            'delivery_notes': '',
        },
        {
            'id': 'delivery-15',
            'delivery_number': 'DLV-URGE01',
            'order_id': 'order-10',
            'driver_id': 'driver-5',
            'scheduled_date': '2026-05-30',
            'scheduled_time': '07:00',
            'status': 'ASSIGNED',
            'priority': 'URGENT',
            'delivery_notes': 'Urgent early delivery slot.',
        }
    ]
    for dl in deliveries_data:
        dl['scheduled_date'] = parse_date(dl['scheduled_date'])
        if dl.get('actual_delivery_time'):
            dl['actual_delivery_time'] = parse_iso_datetime(dl['actual_delivery_time'])
        Delivery.objects.create(**dl)

    # 8. Add Delivery Logs
    print("Seeding Delivery Logs...")
    logs_data = [
        # Delivery 1
        { 'id': 'log-1', 'delivery_id': 'delivery-1', 'status': 'PENDING', 'notes': 'Delivery scheduled.', 'timestamp': '2026-05-28T07:20:00Z', 'logged_by': 'system' },
        { 'id': 'log-2', 'delivery_id': 'delivery-1', 'status': 'ASSIGNED', 'notes': 'Assigned to driver Jose Reyes (Motorcycle).', 'timestamp': '2026-05-28T07:30:00Z', 'logged_by': 'admin' },
        { 'id': 'log-3', 'delivery_id': 'delivery-1', 'status': 'DELIVERED', 'notes': 'Delivered and signed by Maria Dela Cruz.', 'timestamp': '2026-05-28T08:35:00Z', 'logged_by': 'driver-1' },
        # Delivery 4
        { 'id': 'log-4', 'delivery_id': 'delivery-4', 'status': 'PENDING', 'notes': 'Delivery prepared.', 'timestamp': '2026-05-29T07:15:00Z', 'logged_by': 'system' },
        { 'id': 'log-5', 'delivery_id': 'delivery-4', 'status': 'ASSIGNED', 'notes': 'Assigned to driver Jose Reyes (Motorcycle).', 'timestamp': '2026-05-29T07:30:00Z', 'logged_by': 'admin' },
        { 'id': 'log-6', 'delivery_id': 'delivery-4', 'status': 'IN_TRANSIT', 'notes': 'Driver departed from Warehouse 1.', 'timestamp': '2026-05-29T08:00:00Z', 'logged_by': 'driver-1' },
        # Delivery 12
        { 'id': 'log-7', 'delivery_id': 'delivery-12', 'status': 'PENDING', 'notes': 'Delivery scheduled.', 'timestamp': '2026-05-28T08:45:00Z', 'logged_by': 'system' },
        { 'id': 'log-8', 'delivery_id': 'delivery-12', 'status': 'ASSIGNED', 'notes': 'Assigned to driver Jose Reyes (Motorcycle).', 'timestamp': '2026-05-28T08:50:00Z', 'logged_by': 'admin' },
        { 'id': 'log-9', 'delivery_id': 'delivery-12', 'status': 'FAILED', 'notes': 'Discrepancy in packet count. Store manager refused to sign.', 'timestamp': '2026-05-28T11:20:00Z', 'logged_by': 'driver-1' },
    ]
    for lg in logs_data:
        lg['timestamp'] = parse_iso_datetime(lg['timestamp'])
        DeliveryLog.objects.create(**lg)

    print("\n--------------------------------------------------")
    print("✨ CIGDELIVER DB SEED PROCESS COMPLETED SUCCESSFULLY")
    print(f"📊 Created:")
    print(f"   - {CigaretteBrand.objects.count()} Cigarette Brands")
    print(f"   - {RetailClient.objects.count()} Retail Clients")
    print(f"   - {Driver.objects.count()} Registered Drivers")
    print(f"   - {Order.objects.count()} B2B Orders ({OrderItem.objects.count()} Line items)")
    print(f"   - {Delivery.objects.count()} Dispatches scheduled")
    print(f"   - {DeliveryLog.objects.count()} Auditing logs successfully entered")
    print("--------------------------------------------------\n")


if __name__ == '__main__':
    seed_database()
