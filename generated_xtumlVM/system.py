#!/usr/bin/env python3
"""
smart_vending_qris - Executable System
==========================================
Domain: smart_vending_qris

Generated from xtUML Model - Fully Executable System
Run: python system.py
"""

from datetime import datetime, date, timedelta
from typing import Dict, List, Any, Optional
import random
import string
import os

# =============================================================================
# DATA STORAGE
# =============================================================================

VENDINGMACHINE_DATA: Dict[int, Dict] = {}
PRODUCT_DATA: Dict[int, Dict] = {}
PAYMENT_DATA: Dict[int, Dict] = {}
TRANSACTION_DATA: Dict[int, Dict] = {}
TOUCHSCREENINTERFACE_DATA: Dict[int, Dict] = {}
DISPLAY_DATA: Dict[int, Dict] = {}
KEYPAD_DATA: Dict[int, Dict] = {}
QRSCANNER_DATA: Dict[int, Dict] = {}
DISPENSER_DATA: Dict[int, Dict] = {}
QRISSERVICE_DATA: Dict[int, Dict] = {}
INVENTORYSERVICE_DATA: Dict[int, Dict] = {}
EVENTDISPATCHER_DATA: Dict[int, Dict] = {}
CONTROLLERMANAGER_DATA: Dict[int, Dict] = {}
ERRORHANDLER_DATA: Dict[int, Dict] = {}

ID_COUNTERS: Dict[str, int] = {
    'VendingMachine': 0,
    'Product': 0,
    'Payment': 0,
    'Transaction': 0,
    'TouchscreenInterface': 0,
    'Display': 0,
    'Keypad': 0,
    'QRScanner': 0,
    'Dispenser': 0,
    'QRISService': 0,
    'InventoryService': 0,
    'EventDispatcher': 0,
    'ControllerManager': 0,
    'ErrorHandler': 0,
}

TRANSACTION_LOG: List[Dict] = []
RECEIPT_COUNTER = 0

# =============================================================================
# HELPER FUNCTIONS
# =============================================================================

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def generate_id(class_name: str) -> int:
    ID_COUNTERS[class_name] += 1
    return ID_COUNTERS[class_name]

def generate_receipt_number() -> str:
    global RECEIPT_COUNTER
    RECEIPT_COUNTER += 1
    return f"RCP-{datetime.now().strftime('%Y%m%d%H%M%S')}-{RECEIPT_COUNTER:04d}"

def format_currency(amount: float) -> str:
    return f"Rp{amount:,.0f}"

def print_separator(char='=', length=50):
    print(char * length)

def print_header(title: str):
    print_separator()
    print(f"  {title}")
    print_separator()

def get_input(prompt: str, input_type=str, default=None):
    """Get user input with type conversion."""
    while True:
        try:
            hint = f" [{default}]" if default is not None else ""
            value = input(f"{prompt}{hint}: ").strip()
            if value == "" and default is not None:
                return default
            if value == "":
                continue
            if input_type == int:
                return int(value)
            elif input_type == float:
                return float(value)
            elif input_type == bool:
                return value.lower() in ('y', 'yes', 'ya', '1', 'true')
            return value
        except ValueError:
            print(f"  Input tidak valid, harus {input_type.__name__}")
        except KeyboardInterrupt:
            print()
            return default

def log_transaction(action: str, details: Dict, amount: float = 0):
    """Log a transaction."""
    TRANSACTION_LOG.append({
        'id': len(TRANSACTION_LOG) + 1,
        'timestamp': datetime.now(),
        'action': action,
        'details': details,
        'amount': amount
    })

# =============================================================================
# DATA CLASSES & CRUD OPERATIONS
# =============================================================================

# --- VendingMachine ---

def create_vendingmachine(currentState="Idle", selectedProductCode="", balance=0.0, paymentId=0, transactionId=0) -> Dict:
    """Create new VendingMachine."""
    new_id = generate_id('VendingMachine')
    data = {
        'id': new_id,
        'currentState': currentState,
        'selectedProductCode': selectedProductCode,
        'balance': balance,
        'paymentId': paymentId,
        'transactionId': transactionId,
        '_state': 'Idle',
        '_created_at': datetime.now(),
    }
    VENDINGMACHINE_DATA[new_id] = data
    return data

def get_vendingmachine(id: int) -> Optional[Dict]:
    """Get VendingMachine by ID."""
    return VENDINGMACHINE_DATA.get(id)

def get_all_vendingmachine() -> List[Dict]:
    """Get all VendingMachine."""
    return list(VENDINGMACHINE_DATA.values())

def update_vendingmachine(id: int, **updates) -> Optional[Dict]:
    """Update VendingMachine."""
    if id in VENDINGMACHINE_DATA:
        VENDINGMACHINE_DATA[id].update(updates)
        return VENDINGMACHINE_DATA[id]
    return None

def delete_vendingmachine(id: int) -> bool:
    """Delete VendingMachine."""
    if id in VENDINGMACHINE_DATA:
        del VENDINGMACHINE_DATA[id]
        return True
    return False

# --- Product ---

def create_product(productCode="", name="", price=0.0, stock=0) -> Dict:
    """Create new Product."""
    new_id = generate_id('Product')
    data = {
        'id': new_id,
        'productCode': productCode,
        'name': name,
        'price': price,
        'stock': stock,
        '_created_at': datetime.now(),
    }
    PRODUCT_DATA[new_id] = data
    return data

def get_product(id: int) -> Optional[Dict]:
    """Get Product by ID."""
    return PRODUCT_DATA.get(id)

def get_all_product() -> List[Dict]:
    """Get all Product."""
    return list(PRODUCT_DATA.values())

def update_product(id: int, **updates) -> Optional[Dict]:
    """Update Product."""
    if id in PRODUCT_DATA:
        PRODUCT_DATA[id].update(updates)
        return PRODUCT_DATA[id]
    return None

def delete_product(id: int) -> bool:
    """Delete Product."""
    if id in PRODUCT_DATA:
        del PRODUCT_DATA[id]
        return True
    return False

# --- Payment ---

def create_payment(paymentId=0, qrisCode="", amount=0.0, status="PENDING", timestamp=None) -> Dict:
    """Create new Payment."""
    new_id = generate_id('Payment')
    data = {
        'id': new_id,
        'paymentId': paymentId,
        'qrisCode': qrisCode,
        'amount': amount,
        'status': status,
        'timestamp': timestamp,
        '_created_at': datetime.now(),
    }
    PAYMENT_DATA[new_id] = data
    return data

def get_payment(id: int) -> Optional[Dict]:
    """Get Payment by ID."""
    return PAYMENT_DATA.get(id)

def get_all_payment() -> List[Dict]:
    """Get all Payment."""
    return list(PAYMENT_DATA.values())

def update_payment(id: int, **updates) -> Optional[Dict]:
    """Update Payment."""
    if id in PAYMENT_DATA:
        PAYMENT_DATA[id].update(updates)
        return PAYMENT_DATA[id]
    return None

def delete_payment(id: int) -> bool:
    """Delete Payment."""
    if id in PAYMENT_DATA:
        del PAYMENT_DATA[id]
        return True
    return False

# --- Transaction ---

def create_transaction(transactionId=0, productName="", amount=0.0, paymentStatus="", transactionTime=None) -> Dict:
    """Create new Transaction."""
    new_id = generate_id('Transaction')
    data = {
        'id': new_id,
        'transactionId': transactionId,
        'productName': productName,
        'amount': amount,
        'paymentStatus': paymentStatus,
        'transactionTime': transactionTime,
        '_created_at': datetime.now(),
    }
    TRANSACTION_DATA[new_id] = data
    return data

def get_transaction(id: int) -> Optional[Dict]:
    """Get Transaction by ID."""
    return TRANSACTION_DATA.get(id)

def get_all_transaction() -> List[Dict]:
    """Get all Transaction."""
    return list(TRANSACTION_DATA.values())

def update_transaction(id: int, **updates) -> Optional[Dict]:
    """Update Transaction."""
    if id in TRANSACTION_DATA:
        TRANSACTION_DATA[id].update(updates)
        return TRANSACTION_DATA[id]
    return None

def delete_transaction(id: int) -> bool:
    """Delete Transaction."""
    if id in TRANSACTION_DATA:
        del TRANSACTION_DATA[id]
        return True
    return False

# --- TouchscreenInterface ---

def create_touchscreeninterface() -> Dict:
    """Create new TouchscreenInterface."""
    new_id = generate_id('TouchscreenInterface')
    data = {
        'id': new_id,
        '_created_at': datetime.now(),
    }
    TOUCHSCREENINTERFACE_DATA[new_id] = data
    return data

def get_touchscreeninterface(id: int) -> Optional[Dict]:
    """Get TouchscreenInterface by ID."""
    return TOUCHSCREENINTERFACE_DATA.get(id)

def get_all_touchscreeninterface() -> List[Dict]:
    """Get all TouchscreenInterface."""
    return list(TOUCHSCREENINTERFACE_DATA.values())

def update_touchscreeninterface(id: int, **updates) -> Optional[Dict]:
    """Update TouchscreenInterface."""
    if id in TOUCHSCREENINTERFACE_DATA:
        TOUCHSCREENINTERFACE_DATA[id].update(updates)
        return TOUCHSCREENINTERFACE_DATA[id]
    return None

def delete_touchscreeninterface(id: int) -> bool:
    """Delete TouchscreenInterface."""
    if id in TOUCHSCREENINTERFACE_DATA:
        del TOUCHSCREENINTERFACE_DATA[id]
        return True
    return False

# --- Display ---

def create_display(lastMessage="") -> Dict:
    """Create new Display."""
    new_id = generate_id('Display')
    data = {
        'id': new_id,
        'lastMessage': lastMessage,
        '_created_at': datetime.now(),
    }
    DISPLAY_DATA[new_id] = data
    return data

def get_display(id: int) -> Optional[Dict]:
    """Get Display by ID."""
    return DISPLAY_DATA.get(id)

def get_all_display() -> List[Dict]:
    """Get all Display."""
    return list(DISPLAY_DATA.values())

def update_display(id: int, **updates) -> Optional[Dict]:
    """Update Display."""
    if id in DISPLAY_DATA:
        DISPLAY_DATA[id].update(updates)
        return DISPLAY_DATA[id]
    return None

def delete_display(id: int) -> bool:
    """Delete Display."""
    if id in DISPLAY_DATA:
        del DISPLAY_DATA[id]
        return True
    return False

# --- Keypad ---

def create_keypad(inputBuffer="") -> Dict:
    """Create new Keypad."""
    new_id = generate_id('Keypad')
    data = {
        'id': new_id,
        'inputBuffer': inputBuffer,
        '_created_at': datetime.now(),
    }
    KEYPAD_DATA[new_id] = data
    return data

def get_keypad(id: int) -> Optional[Dict]:
    """Get Keypad by ID."""
    return KEYPAD_DATA.get(id)

def get_all_keypad() -> List[Dict]:
    """Get all Keypad."""
    return list(KEYPAD_DATA.values())

def update_keypad(id: int, **updates) -> Optional[Dict]:
    """Update Keypad."""
    if id in KEYPAD_DATA:
        KEYPAD_DATA[id].update(updates)
        return KEYPAD_DATA[id]
    return None

def delete_keypad(id: int) -> bool:
    """Delete Keypad."""
    if id in KEYPAD_DATA:
        del KEYPAD_DATA[id]
        return True
    return False

# --- QRScanner ---

def create_qrscanner(scanResult="") -> Dict:
    """Create new QRScanner."""
    new_id = generate_id('QRScanner')
    data = {
        'id': new_id,
        'scanResult': scanResult,
        '_created_at': datetime.now(),
    }
    QRSCANNER_DATA[new_id] = data
    return data

def get_qrscanner(id: int) -> Optional[Dict]:
    """Get QRScanner by ID."""
    return QRSCANNER_DATA.get(id)

def get_all_qrscanner() -> List[Dict]:
    """Get all QRScanner."""
    return list(QRSCANNER_DATA.values())

def update_qrscanner(id: int, **updates) -> Optional[Dict]:
    """Update QRScanner."""
    if id in QRSCANNER_DATA:
        QRSCANNER_DATA[id].update(updates)
        return QRSCANNER_DATA[id]
    return None

def delete_qrscanner(id: int) -> bool:
    """Delete QRScanner."""
    if id in QRSCANNER_DATA:
        del QRSCANNER_DATA[id]
        return True
    return False

# --- Dispenser ---

def create_dispenser(motorState="IDLE") -> Dict:
    """Create new Dispenser."""
    new_id = generate_id('Dispenser')
    data = {
        'id': new_id,
        'motorState': motorState,
        '_created_at': datetime.now(),
    }
    DISPENSER_DATA[new_id] = data
    return data

def get_dispenser(id: int) -> Optional[Dict]:
    """Get Dispenser by ID."""
    return DISPENSER_DATA.get(id)

def get_all_dispenser() -> List[Dict]:
    """Get all Dispenser."""
    return list(DISPENSER_DATA.values())

def update_dispenser(id: int, **updates) -> Optional[Dict]:
    """Update Dispenser."""
    if id in DISPENSER_DATA:
        DISPENSER_DATA[id].update(updates)
        return DISPENSER_DATA[id]
    return None

def delete_dispenser(id: int) -> bool:
    """Delete Dispenser."""
    if id in DISPENSER_DATA:
        del DISPENSER_DATA[id]
        return True
    return False

# --- QRISService ---

def create_qrisservice(apiEndpoint="", merchantId="") -> Dict:
    """Create new QRISService."""
    new_id = generate_id('QRISService')
    data = {
        'id': new_id,
        'apiEndpoint': apiEndpoint,
        'merchantId': merchantId,
        '_created_at': datetime.now(),
    }
    QRISSERVICE_DATA[new_id] = data
    return data

def get_qrisservice(id: int) -> Optional[Dict]:
    """Get QRISService by ID."""
    return QRISSERVICE_DATA.get(id)

def get_all_qrisservice() -> List[Dict]:
    """Get all QRISService."""
    return list(QRISSERVICE_DATA.values())

def update_qrisservice(id: int, **updates) -> Optional[Dict]:
    """Update QRISService."""
    if id in QRISSERVICE_DATA:
        QRISSERVICE_DATA[id].update(updates)
        return QRISSERVICE_DATA[id]
    return None

def delete_qrisservice(id: int) -> bool:
    """Delete QRISService."""
    if id in QRISSERVICE_DATA:
        del QRISSERVICE_DATA[id]
        return True
    return False

# --- InventoryService ---

def create_inventoryservice(endpoint="", machineId="") -> Dict:
    """Create new InventoryService."""
    new_id = generate_id('InventoryService')
    data = {
        'id': new_id,
        'endpoint': endpoint,
        'machineId': machineId,
        '_created_at': datetime.now(),
    }
    INVENTORYSERVICE_DATA[new_id] = data
    return data

def get_inventoryservice(id: int) -> Optional[Dict]:
    """Get InventoryService by ID."""
    return INVENTORYSERVICE_DATA.get(id)

def get_all_inventoryservice() -> List[Dict]:
    """Get all InventoryService."""
    return list(INVENTORYSERVICE_DATA.values())

def update_inventoryservice(id: int, **updates) -> Optional[Dict]:
    """Update InventoryService."""
    if id in INVENTORYSERVICE_DATA:
        INVENTORYSERVICE_DATA[id].update(updates)
        return INVENTORYSERVICE_DATA[id]
    return None

def delete_inventoryservice(id: int) -> bool:
    """Delete InventoryService."""
    if id in INVENTORYSERVICE_DATA:
        del INVENTORYSERVICE_DATA[id]
        return True
    return False

# --- EventDispatcher ---

def create_eventdispatcher() -> Dict:
    """Create new EventDispatcher."""
    new_id = generate_id('EventDispatcher')
    data = {
        'id': new_id,
        '_created_at': datetime.now(),
    }
    EVENTDISPATCHER_DATA[new_id] = data
    return data

def get_eventdispatcher(id: int) -> Optional[Dict]:
    """Get EventDispatcher by ID."""
    return EVENTDISPATCHER_DATA.get(id)

def get_all_eventdispatcher() -> List[Dict]:
    """Get all EventDispatcher."""
    return list(EVENTDISPATCHER_DATA.values())

def update_eventdispatcher(id: int, **updates) -> Optional[Dict]:
    """Update EventDispatcher."""
    if id in EVENTDISPATCHER_DATA:
        EVENTDISPATCHER_DATA[id].update(updates)
        return EVENTDISPATCHER_DATA[id]
    return None

def delete_eventdispatcher(id: int) -> bool:
    """Delete EventDispatcher."""
    if id in EVENTDISPATCHER_DATA:
        del EVENTDISPATCHER_DATA[id]
        return True
    return False

# --- ControllerManager ---

def create_controllermanager() -> Dict:
    """Create new ControllerManager."""
    new_id = generate_id('ControllerManager')
    data = {
        'id': new_id,
        '_created_at': datetime.now(),
    }
    CONTROLLERMANAGER_DATA[new_id] = data
    return data

def get_controllermanager(id: int) -> Optional[Dict]:
    """Get ControllerManager by ID."""
    return CONTROLLERMANAGER_DATA.get(id)

def get_all_controllermanager() -> List[Dict]:
    """Get all ControllerManager."""
    return list(CONTROLLERMANAGER_DATA.values())

def update_controllermanager(id: int, **updates) -> Optional[Dict]:
    """Update ControllerManager."""
    if id in CONTROLLERMANAGER_DATA:
        CONTROLLERMANAGER_DATA[id].update(updates)
        return CONTROLLERMANAGER_DATA[id]
    return None

def delete_controllermanager(id: int) -> bool:
    """Delete ControllerManager."""
    if id in CONTROLLERMANAGER_DATA:
        del CONTROLLERMANAGER_DATA[id]
        return True
    return False

# --- ErrorHandler ---

def create_errorhandler() -> Dict:
    """Create new ErrorHandler."""
    new_id = generate_id('ErrorHandler')
    data = {
        'id': new_id,
        '_created_at': datetime.now(),
    }
    ERRORHANDLER_DATA[new_id] = data
    return data

def get_errorhandler(id: int) -> Optional[Dict]:
    """Get ErrorHandler by ID."""
    return ERRORHANDLER_DATA.get(id)

def get_all_errorhandler() -> List[Dict]:
    """Get all ErrorHandler."""
    return list(ERRORHANDLER_DATA.values())

def update_errorhandler(id: int, **updates) -> Optional[Dict]:
    """Update ErrorHandler."""
    if id in ERRORHANDLER_DATA:
        ERRORHANDLER_DATA[id].update(updates)
        return ERRORHANDLER_DATA[id]
    return None

def delete_errorhandler(id: int) -> bool:
    """Delete ErrorHandler."""
    if id in ERRORHANDLER_DATA:
        del ERRORHANDLER_DATA[id]
        return True
    return False


# =============================================================================
# RECEIPT PRINTING
# =============================================================================

def print_receipt(title: str, items: List[Dict], total: float, paid: float = 0, extra_info: Dict = None):
    """Print a formatted receipt."""
    width = 48
    receipt_no = generate_receipt_number()
    now = datetime.now()
    
    print()
    print("=" * width)
    print(title.center(width))
    print("=" * width)
    print(f"No. Resi   : {receipt_no}")
    print(f"Tanggal    : {now.strftime('%d-%m-%Y')}")
    print(f"Waktu      : {now.strftime('%H:%M:%S')}")
    
    if extra_info:
        print("-" * width)
        for key, value in extra_info.items():
            print(f"{key}: {value}")
    
    print("-" * width)
    print("ITEM")
    print("-" * width)
    
    for item in items:
        name = item.get('name', 'Item')
        qty = item.get('qty', 1)
        price = item.get('price', 0)
        subtotal = qty * price
        print(f"  {name}")
        print(f"    {qty} x {format_currency(price)} = {format_currency(subtotal)}")
    
    print("-" * width)
    print(f"{'TOTAL':<30} {format_currency(total):>16}")
    
    if paid > 0:
        print(f"{'BAYAR':<30} {format_currency(paid):>16}")
        change = paid - total
        print(f"{'KEMBALI':<30} {format_currency(change):>16}")
    
    print("=" * width)
    print("TERIMA KASIH".center(width))
    print("=" * width)
    print()
    
    return receipt_no

# =============================================================================
# PRODUCT MANAGEMENT
# =============================================================================

def show_products():
    """Display all available products."""
    products = get_all_product()
    if not products:
        print("\n  Belum ada produk. Silakan tambah produk terlebih dahulu.")
        return
    
    print("\n  === DAFTAR PRODUK ===")
    print(f"  {'ID':<5} {'Nama':<20} {'Harga':<15} {'Stok':<10}")
    print("  " + "-" * 50)
    for p in products:
        name = p.get('name', p.get('name', f"Produk #{p['id']}"))
        price = p.get('price', p.get('price', 0))
        stock = p.get('stock', p.get('stock', 0))
        print(f"  {p['id']:<5} {name:<20} {format_currency(price):<15} {stock:<10}")
    print()

def add_product():
    """Add a new product."""
    print("\n  === TAMBAH PRODUK ===")
    name = get_input("  Nama produk", str)
    price = get_input("  Harga", float, 0)
    stock = get_input("  Stok", int, 0)
    
    product = create_product(name=name, price=price, stock=stock)
    print(f"\n  ✓ Produk '{name}' berhasil ditambahkan dengan ID: {product['id']}")
    log_transaction('ADD_PRODUCT', {'name': name, 'price': price, 'stock': stock})

def update_stock():
    """Update product stock."""
    show_products()
    product_id = get_input("  ID Produk yang akan diupdate", int, 0)
    if product_id == 0:
        return
    
    product = get_product(product_id)
    if not product:
        print("  Produk tidak ditemukan!")
        return
    
    current_stock = product.get('stock', product.get('stock', 0))
    print(f"  Stok saat ini: {current_stock}")
    new_stock = get_input("  Stok baru", int, current_stock)
    
    update_product(product_id, stock=new_stock)
    print(f"  ✓ Stok berhasil diupdate menjadi {new_stock}")


# =============================================================================
# TRANSACTION SYSTEM
# =============================================================================

# Current transaction state
CURRENT_TRANSACTION = {
    'items': [],
    'total': 0,
    'status': None
}

def start_transaction():
    """Start a new transaction."""
    global CURRENT_TRANSACTION
    CURRENT_TRANSACTION = {
        'items': [],
        'total': 0,
        'status': 'OPEN'
    }
    print("\n  ✓ Transaksi baru dimulai")

def add_item_to_transaction():
    """Add item to current transaction."""
    if CURRENT_TRANSACTION['status'] != 'OPEN':
        print("\n  Belum ada transaksi aktif. Mulai transaksi baru terlebih dahulu.")
        return
    
    show_products()
    product_id = get_input("  ID Produk", int, 0)
    if product_id == 0:
        return
    
    product = get_product(product_id)
    if not product:
        print("  Produk tidak ditemukan!")
        return
    
    name = product.get('name', product.get('name', f"Produk #{product_id}"))
    price = product.get('price', product.get('price', 0))
    stock = product.get('stock', product.get('stock', 0))
    
    qty = get_input(f"  Jumlah (stok: {stock})", int, 1)
    if qty > stock:
        print(f"  Stok tidak cukup! Tersedia: {stock}")
        return
    
    # Add to transaction
    CURRENT_TRANSACTION['items'].append({
        'product_id': product_id,
        'name': name,
        'qty': qty,
        'price': price
    })
    CURRENT_TRANSACTION['total'] += qty * price
    
    # Reduce stock
    update_product(product_id, stock=stock - qty)
    
    print(f"  ✓ {name} x{qty} ditambahkan")
    print(f"  Total sementara: {format_currency(CURRENT_TRANSACTION['total'])}")

def show_current_transaction():
    """Show current transaction."""
    if CURRENT_TRANSACTION['status'] != 'OPEN':
        print("\n  Tidak ada transaksi aktif.")
        return
    
    print("\n  === TRANSAKSI SAAT INI ===")
    if not CURRENT_TRANSACTION['items']:
        print("  (Belum ada item)")
    else:
        for i, item in enumerate(CURRENT_TRANSACTION['items'], 1):
            subtotal = item['qty'] * item['price']
            print(f"  {i}. {item['name']} x{item['qty']} @ {format_currency(item['price'])} = {format_currency(subtotal)}")
        print(f"\n  TOTAL: {format_currency(CURRENT_TRANSACTION['total'])}")

def finish_transaction():
    """Complete the transaction with payment."""
    if CURRENT_TRANSACTION['status'] != 'OPEN':
        print("\n  Tidak ada transaksi aktif.")
        return
    
    if not CURRENT_TRANSACTION['items']:
        print("\n  Transaksi kosong. Tambahkan item terlebih dahulu.")
        return
    
    show_current_transaction()
    
    total = CURRENT_TRANSACTION['total']
    print(f"\n  Total yang harus dibayar: {format_currency(total)}")
    
    paid = get_input("  Jumlah pembayaran", float, total)
    
    if paid < total:
        print(f"\n  Pembayaran kurang! Kurang: {format_currency(total - paid)}")
        return
    
    # Print receipt
    print_receipt(
        "STRUK PEMBELIAN",
        CURRENT_TRANSACTION['items'],
        total,
        paid,
        {'Kasir': 'System'}
    )
    
    # Log transaction
    log_transaction('SALE', {
        'items': len(CURRENT_TRANSACTION['items']),
        'total': total,
        'paid': paid,
        'change': paid - total
    }, total)
    
    # Reset transaction
    CURRENT_TRANSACTION['status'] = 'COMPLETED'
    print("  ✓ Transaksi selesai!")

def cancel_transaction():
    """Cancel current transaction."""
    global CURRENT_TRANSACTION
    
    if CURRENT_TRANSACTION['status'] != 'OPEN':
        print("\n  Tidak ada transaksi aktif.")
        return
    
    # Return stock
    for item in CURRENT_TRANSACTION['items']:
        product = get_product(item.get('product_id'))
        if product:
            current_stock = product.get('stock', product.get('stock', 0))
            update_product(item['product_id'], stock=current_stock + item['qty'])
    
    CURRENT_TRANSACTION = {'items': [], 'total': 0, 'status': None}
    print("\n  ✓ Transaksi dibatalkan")



# =============================================================================
# VENDING MACHINE SYSTEM
# =============================================================================

VENDING_STATE = {
    'current_state': 'Idle',
    'balance': 0,
    'selected_product': None
}

def show_vending_products():
    """Show products in vending machine."""
    products = get_all_product()
    
    print("\n  ╔════════════════════════════════════════╗")
    print("  ║       VENDING MACHINE                  ║")
    print("  ╠════════════════════════════════════════╣")
    
    if not products:
        print("  ║  (Tidak ada produk)                    ║")
    else:
        for p in products:
            code = f"P{p['id']:02d}"
            name = p.get('name', p.get('name', ''))[:15]
            price = p.get('price', p.get('price', 0))
            stock = p.get('stock', p.get('stock', 0))
            status = "✓" if stock > 0 else "✗"
            print(f"  ║  [{code}] {name:<15} {format_currency(price):<10} {status}  ║")
    
    print("  ╠════════════════════════════════════════╣")
    print(f"  ║  Saldo: {format_currency(VENDING_STATE['balance']):<25}    ║")
    print(f"  ║  Status: {VENDING_STATE['current_state']:<24}   ║")
    print("  ╚════════════════════════════════════════╝")

def insert_money():
    """Insert money into vending machine."""
    amount = get_input("  Masukkan uang (Rp)", int, 0)
    if amount > 0:
        VENDING_STATE['balance'] += amount
        VENDING_STATE['current_state'] = 'HasMoney'
        print(f"  ✓ Uang masuk: {format_currency(amount)}")
        print(f"  Saldo sekarang: {format_currency(VENDING_STATE['balance'])}")

def select_product():
    """Select a product."""
    if VENDING_STATE['balance'] == 0:
        print("  Masukkan uang terlebih dahulu!")
        return
    
    show_vending_products()
    product_id = get_input("  Pilih produk (ID)", int, 0)
    if product_id == 0:
        return
    
    product = get_product(product_id)
    if not product:
        print("  Produk tidak ditemukan!")
        return
    
    name = product.get('name', product.get('name', ''))
    price = product.get('price', product.get('price', 0))
    stock = product.get('stock', product.get('stock', 0))
    
    if stock <= 0:
        print("  Maaf, stok habis!")
        VENDING_STATE['current_state'] = 'OutOfStock'
        return
    
    if VENDING_STATE['balance'] < price:
        shortage = price - VENDING_STATE['balance']
        print(f"  Saldo tidak cukup! Kurang: {format_currency(shortage)}")
        VENDING_STATE['current_state'] = 'InsufficientBalance'
        return
    
    # Dispense product
    VENDING_STATE['current_state'] = 'Dispensing'
    print(f"\n  Mengeluarkan {name}...")
    
    # Update stock
    update_product(product_id, stock=stock - 1)
    
    # Calculate change
    change = VENDING_STATE['balance'] - price
    
    print(f"  ✓ {name} berhasil dikeluarkan!")
    
    if change > 0:
        print(f"  Kembalian: {format_currency(change)}")
    
    # Print receipt
    print_receipt(
        "STRUK VENDING MACHINE",
        [{'name': name, 'qty': 1, 'price': price}],
        price,
        VENDING_STATE['balance']
    )
    
    log_transaction('VENDING_SALE', {'product': name, 'price': price}, price)
    
    # Reset state
    VENDING_STATE['balance'] = 0
    VENDING_STATE['current_state'] = 'Idle'
    VENDING_STATE['selected_product'] = None

def cancel_and_refund():
    """Cancel and return money."""
    if VENDING_STATE['balance'] > 0:
        print(f"  Mengembalikan uang: {format_currency(VENDING_STATE['balance'])}")
        VENDING_STATE['balance'] = 0
    VENDING_STATE['current_state'] = 'Idle'
    print("  ✓ Transaksi dibatalkan")


# =============================================================================
# TRANSACTION HISTORY
# =============================================================================

def show_transaction_history():
    """Show transaction history."""
    print("\n  === RIWAYAT TRANSAKSI ===")
    
    if not TRANSACTION_LOG:
        print("  Belum ada transaksi.")
        return
    
    total_revenue = 0
    for t in TRANSACTION_LOG[-10:]:  # Last 10
        timestamp = t['timestamp'].strftime('%d-%m %H:%M')
        action = t['action']
        amount = t['amount']
        total_revenue += amount
        amount_str = format_currency(amount) if amount > 0 else "-"
        print(f"  [{timestamp}] {action}: {amount_str}")
    
    print(f"\n  Total Pendapatan: {format_currency(total_revenue)}")

# =============================================================================
# MAIN MENU
# =============================================================================

def main_menu():
    """Main menu for vending machine."""
    while True:
        clear_screen()
        print_header("VENDING MACHINE")
        show_vending_products()
        
        print("\n  [1] Masukkan Uang")
        print("  [2] Pilih Produk")
        print("  [3] Batal / Kembalikan Uang")
        print("  [4] Tambah Produk (Admin)")
        print("  [5] Isi Stok (Admin)")
        print("  [6] Riwayat Transaksi")
        print("  [0] Keluar")
        
        choice = get_input("\n  Pilihan", int, 0)
        
        if choice == 0:
            break
        elif choice == 1:
            insert_money()
            input("\n  Tekan ENTER...")
        elif choice == 2:
            select_product()
            input("\n  Tekan ENTER...")
        elif choice == 3:
            cancel_and_refund()
            input("\n  Tekan ENTER...")
        elif choice == 4:
            add_product()
            input("\n  Tekan ENTER...")
        elif choice == 5:
            update_stock()
            input("\n  Tekan ENTER...")
        elif choice == 6:
            show_transaction_history()
            input("\n  Tekan ENTER...")


# =============================================================================
# ENTRY POINT
# =============================================================================

def init_sample_data():
    """Initialize sample data."""
    # Sample products
    sample_products = [
        ('Aqua 600ml', 5000, 20),
        ('Coca Cola', 8000, 15),
        ('Teh Botol', 6000, 18),
        ('Kopi ABC', 7000, 12),
        ('Snack Chitato', 10000, 10),
    ]
    for name, price, stock in sample_products:
        create_product(name=name, price=price, stock=stock)
    print(f"  ✓ {len(sample_products)} produk sample ditambahkan")

if __name__ == "__main__":
    clear_screen()
    print_header("smart_vending_qris")
    print("  Selamat datang!")
    
    init_data = get_input("\n  Muat data sample? (y/n)", str, "y")
    if init_data.lower() in ('y', 'ya', 'yes'):
        init_sample_data()
    
    input("\n  Tekan ENTER untuk mulai...")
    
    try:
        main_menu()
    except KeyboardInterrupt:
        pass
    
    print("\n  Terima kasih! Sampai jumpa.\n")
