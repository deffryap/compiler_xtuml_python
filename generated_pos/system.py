#!/usr/bin/env python3
"""
PointOfSaleSystem - Executable System
==========================================
Domain: PointOfSale
Description: POS system for retail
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

CASHIER_DATA: Dict[int, Dict] = {}
TRANSACTION_DATA: Dict[int, Dict] = {}
TRANSACTIONITEM_DATA: Dict[int, Dict] = {}
PRODUCT_DATA: Dict[int, Dict] = {}
USER_DATA: Dict[int, Dict] = {}
ROLE_DATA: Dict[int, Dict] = {}
SESSION_DATA: Dict[int, Dict] = {}
PURCHASEORDER_DATA: Dict[int, Dict] = {}
SUPPLIER_DATA: Dict[int, Dict] = {}

ID_COUNTERS: Dict[str, int] = {
    'Cashier': 0,
    'Transaction': 0,
    'TransactionItem': 0,
    'Product': 0,
    'User': 0,
    'Role': 0,
    'Session': 0,
    'PurchaseOrder': 0,
    'Supplier': 0,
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

# --- Cashier ---

def create_cashier(userId=0, cashierName="") -> Dict:
    """Create new Cashier."""
    new_id = generate_id('Cashier')
    data = {
        'id': new_id,
        'userId': userId,
        'cashierName': cashierName,
        '_created_at': datetime.now(),
    }
    CASHIER_DATA[new_id] = data
    return data

def get_cashier(id: int) -> Optional[Dict]:
    """Get Cashier by ID."""
    return CASHIER_DATA.get(id)

def get_all_cashier() -> List[Dict]:
    """Get all Cashier."""
    return list(CASHIER_DATA.values())

def update_cashier(id: int, **updates) -> Optional[Dict]:
    """Update Cashier."""
    if id in CASHIER_DATA:
        CASHIER_DATA[id].update(updates)
        return CASHIER_DATA[id]
    return None

def delete_cashier(id: int) -> bool:
    """Delete Cashier."""
    if id in CASHIER_DATA:
        del CASHIER_DATA[id]
        return True
    return False

# --- Transaction ---

def create_transaction(cashierId=0, receiptNumber="", amountPaid=0, change=0, status="", createdAt=None) -> Dict:
    """Create new Transaction."""
    new_id = generate_id('Transaction')
    data = {
        'id': new_id,
        'cashierId': cashierId,
        'receiptNumber': receiptNumber,
        'amountPaid': amountPaid,
        'change': change,
        'status': status,
        'createdAt': createdAt,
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

# --- TransactionItem ---

def create_transactionitem(transactionId=0, productId=0, priceAtSale=0, amount=0) -> Dict:
    """Create new TransactionItem."""
    new_id = generate_id('TransactionItem')
    data = {
        'id': new_id,
        'transactionId': transactionId,
        'productId': productId,
        'priceAtSale': priceAtSale,
        'amount': amount,
        '_created_at': datetime.now(),
    }
    TRANSACTIONITEM_DATA[new_id] = data
    return data

def get_transactionitem(id: int) -> Optional[Dict]:
    """Get TransactionItem by ID."""
    return TRANSACTIONITEM_DATA.get(id)

def get_all_transactionitem() -> List[Dict]:
    """Get all TransactionItem."""
    return list(TRANSACTIONITEM_DATA.values())

def update_transactionitem(id: int, **updates) -> Optional[Dict]:
    """Update TransactionItem."""
    if id in TRANSACTIONITEM_DATA:
        TRANSACTIONITEM_DATA[id].update(updates)
        return TRANSACTIONITEM_DATA[id]
    return None

def delete_transactionitem(id: int) -> bool:
    """Delete TransactionItem."""
    if id in TRANSACTIONITEM_DATA:
        del TRANSACTIONITEM_DATA[id]
        return True
    return False

# --- Product ---

def create_product(productName="", price=0, stock=0) -> Dict:
    """Create new Product."""
    new_id = generate_id('Product')
    data = {
        'id': new_id,
        'productName': productName,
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

# --- User ---

def create_user(userId=0, username="", passwordHash="", roleId=0) -> Dict:
    """Create new User."""
    new_id = generate_id('User')
    data = {
        'id': new_id,
        'userId': userId,
        'username': username,
        'passwordHash': passwordHash,
        'roleId': roleId,
        '_created_at': datetime.now(),
    }
    USER_DATA[new_id] = data
    return data

def get_user(id: int) -> Optional[Dict]:
    """Get User by ID."""
    return USER_DATA.get(id)

def get_all_user() -> List[Dict]:
    """Get all User."""
    return list(USER_DATA.values())

def update_user(id: int, **updates) -> Optional[Dict]:
    """Update User."""
    if id in USER_DATA:
        USER_DATA[id].update(updates)
        return USER_DATA[id]
    return None

def delete_user(id: int) -> bool:
    """Delete User."""
    if id in USER_DATA:
        del USER_DATA[id]
        return True
    return False

# --- Role ---

def create_role(rolename="", permission=None) -> Dict:
    """Create new Role."""
    new_id = generate_id('Role')
    data = {
        'id': new_id,
        'rolename': rolename,
        'permission': permission,
        '_created_at': datetime.now(),
    }
    ROLE_DATA[new_id] = data
    return data

def get_role(id: int) -> Optional[Dict]:
    """Get Role by ID."""
    return ROLE_DATA.get(id)

def get_all_role() -> List[Dict]:
    """Get all Role."""
    return list(ROLE_DATA.values())

def update_role(id: int, **updates) -> Optional[Dict]:
    """Update Role."""
    if id in ROLE_DATA:
        ROLE_DATA[id].update(updates)
        return ROLE_DATA[id]
    return None

def delete_role(id: int) -> bool:
    """Delete Role."""
    if id in ROLE_DATA:
        del ROLE_DATA[id]
        return True
    return False

# --- Session ---

def create_session(userId=0, expireDate=None) -> Dict:
    """Create new Session."""
    new_id = generate_id('Session')
    data = {
        'id': new_id,
        'userId': userId,
        'expireDate': expireDate,
        '_created_at': datetime.now(),
    }
    SESSION_DATA[new_id] = data
    return data

def get_session(id: int) -> Optional[Dict]:
    """Get Session by ID."""
    return SESSION_DATA.get(id)

def get_all_session() -> List[Dict]:
    """Get all Session."""
    return list(SESSION_DATA.values())

def update_session(id: int, **updates) -> Optional[Dict]:
    """Update Session."""
    if id in SESSION_DATA:
        SESSION_DATA[id].update(updates)
        return SESSION_DATA[id]
    return None

def delete_session(id: int) -> bool:
    """Delete Session."""
    if id in SESSION_DATA:
        del SESSION_DATA[id]
        return True
    return False

# --- PurchaseOrder ---

def create_purchaseorder(supplierId=0, orderDate=None, status=None, total=0) -> Dict:
    """Create new PurchaseOrder."""
    new_id = generate_id('PurchaseOrder')
    data = {
        'id': new_id,
        'supplierId': supplierId,
        'orderDate': orderDate,
        'status': status,
        'total': total,
        '_created_at': datetime.now(),
    }
    PURCHASEORDER_DATA[new_id] = data
    return data

def get_purchaseorder(id: int) -> Optional[Dict]:
    """Get PurchaseOrder by ID."""
    return PURCHASEORDER_DATA.get(id)

def get_all_purchaseorder() -> List[Dict]:
    """Get all PurchaseOrder."""
    return list(PURCHASEORDER_DATA.values())

def update_purchaseorder(id: int, **updates) -> Optional[Dict]:
    """Update PurchaseOrder."""
    if id in PURCHASEORDER_DATA:
        PURCHASEORDER_DATA[id].update(updates)
        return PURCHASEORDER_DATA[id]
    return None

def delete_purchaseorder(id: int) -> bool:
    """Delete PurchaseOrder."""
    if id in PURCHASEORDER_DATA:
        del PURCHASEORDER_DATA[id]
        return True
    return False

# --- Supplier ---

def create_supplier(supplierName="", contact="") -> Dict:
    """Create new Supplier."""
    new_id = generate_id('Supplier')
    data = {
        'id': new_id,
        'supplierName': supplierName,
        'contact': contact,
        '_created_at': datetime.now(),
    }
    SUPPLIER_DATA[new_id] = data
    return data

def get_supplier(id: int) -> Optional[Dict]:
    """Get Supplier by ID."""
    return SUPPLIER_DATA.get(id)

def get_all_supplier() -> List[Dict]:
    """Get all Supplier."""
    return list(SUPPLIER_DATA.values())

def update_supplier(id: int, **updates) -> Optional[Dict]:
    """Update Supplier."""
    if id in SUPPLIER_DATA:
        SUPPLIER_DATA[id].update(updates)
        return SUPPLIER_DATA[id]
    return None

def delete_supplier(id: int) -> bool:
    """Delete Supplier."""
    if id in SUPPLIER_DATA:
        del SUPPLIER_DATA[id]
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
        name = p.get('productName', p.get('name', f"Produk #{p['id']}"))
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
    
    product = create_product(productName=name, price=price, stock=stock)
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
    
    name = product.get('productName', product.get('name', f"Produk #{product_id}"))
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
    """Main menu for POS/general transaction system."""
    while True:
        clear_screen()
        print_header("PointOfSaleSystem")
        print("  POS system for retail")
        
        print("\n  === TRANSAKSI ===")
        print("  [1] Mulai Transaksi Baru")
        print("  [2] Tambah Item")
        print("  [3] Lihat Transaksi")
        print("  [4] Bayar / Selesaikan")
        print("  [5] Batal Transaksi")
        
        print("\n  === PRODUK ===")
        print("  [6] Lihat Produk")
        print("  [7] Tambah Produk")
        print("  [8] Update Stok")
        
        print("\n  === LAPORAN ===")
        print("  [9] Riwayat Transaksi")
        print("  [0] Keluar")
        
        choice = get_input("\n  Pilihan", int, 0)
        
        if choice == 0:
            break
        elif choice == 1:
            start_transaction()
            input("\n  Tekan ENTER...")
        elif choice == 2:
            add_item_to_transaction()
            input("\n  Tekan ENTER...")
        elif choice == 3:
            show_current_transaction()
            input("\n  Tekan ENTER...")
        elif choice == 4:
            finish_transaction()
            input("\n  Tekan ENTER...")
        elif choice == 5:
            cancel_transaction()
            input("\n  Tekan ENTER...")
        elif choice == 6:
            show_products()
            input("\n  Tekan ENTER...")
        elif choice == 7:
            add_product()
            input("\n  Tekan ENTER...")
        elif choice == 8:
            update_stock()
            input("\n  Tekan ENTER...")
        elif choice == 9:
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
        create_product(productName=name, price=price, stock=stock)
    print(f"  ✓ {len(sample_products)} produk sample ditambahkan")

if __name__ == "__main__":
    clear_screen()
    print_header("PointOfSaleSystem")
    print("  Selamat datang!")
    print("  POS system for retail")
    
    init_data = get_input("\n  Muat data sample? (y/n)", str, "y")
    if init_data.lower() in ('y', 'ya', 'yes'):
        init_sample_data()
    
    input("\n  Tekan ENTER untuk mulai...")
    
    try:
        main_menu()
    except KeyboardInterrupt:
        pass
    
    print("\n  Terima kasih! Sampai jumpa.\n")
