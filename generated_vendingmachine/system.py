#!/usr/bin/env python3
"""
VendingMachineSystem - Executable System
==========================================
Domain: VendingLogic
Description: Mengelola logika utama mesin penjual otomatis.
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
SLOTPRODUK_DATA: Dict[int, Dict] = {}
PRODUK_DATA: Dict[int, Dict] = {}

ID_COUNTERS: Dict[str, int] = {
    'VendingMachine': 0,
    'SlotProduk': 0,
    'Produk': 0,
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

def create_vendingmachine(id_mesin="", lokasi="", saldoSaatIni=0, pilihanSlot="") -> Dict:
    """Create new VendingMachine."""
    new_id = generate_id('VendingMachine')
    data = {
        'id': new_id,
        'id_mesin': id_mesin,
        'lokasi': lokasi,
        'saldoSaatIni': saldoSaatIni,
        'pilihanSlot': pilihanSlot,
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

# --- SlotProduk ---

def create_slotproduk(id_slot="", harga=0, stok=0) -> Dict:
    """Create new SlotProduk."""
    new_id = generate_id('SlotProduk')
    data = {
        'id': new_id,
        'id_slot': id_slot,
        'harga': harga,
        'stok': stok,
        '_created_at': datetime.now(),
    }
    SLOTPRODUK_DATA[new_id] = data
    return data

def get_slotproduk(id: int) -> Optional[Dict]:
    """Get SlotProduk by ID."""
    return SLOTPRODUK_DATA.get(id)

def get_all_slotproduk() -> List[Dict]:
    """Get all SlotProduk."""
    return list(SLOTPRODUK_DATA.values())

def update_slotproduk(id: int, **updates) -> Optional[Dict]:
    """Update SlotProduk."""
    if id in SLOTPRODUK_DATA:
        SLOTPRODUK_DATA[id].update(updates)
        return SLOTPRODUK_DATA[id]
    return None

def delete_slotproduk(id: int) -> bool:
    """Delete SlotProduk."""
    if id in SLOTPRODUK_DATA:
        del SLOTPRODUK_DATA[id]
        return True
    return False

# --- Produk ---

def create_produk(id_produk=0, nama="", deskripsi="") -> Dict:
    """Create new Produk."""
    new_id = generate_id('Produk')
    data = {
        'id': new_id,
        'id_produk': id_produk,
        'nama': nama,
        'deskripsi': deskripsi,
        '_created_at': datetime.now(),
    }
    PRODUK_DATA[new_id] = data
    return data

def get_produk(id: int) -> Optional[Dict]:
    """Get Produk by ID."""
    return PRODUK_DATA.get(id)

def get_all_produk() -> List[Dict]:
    """Get all Produk."""
    return list(PRODUK_DATA.values())

def update_produk(id: int, **updates) -> Optional[Dict]:
    """Update Produk."""
    if id in PRODUK_DATA:
        PRODUK_DATA[id].update(updates)
        return PRODUK_DATA[id]
    return None

def delete_produk(id: int) -> bool:
    """Delete Produk."""
    if id in PRODUK_DATA:
        del PRODUK_DATA[id]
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
    products = get_all_slotproduk()
    if not products:
        print("\n  Belum ada produk. Silakan tambah produk terlebih dahulu.")
        return
    
    print("\n  === DAFTAR PRODUK ===")
    print(f"  {'ID':<5} {'Nama':<20} {'Harga':<15} {'Stok':<10}")
    print("  " + "-" * 50)
    for p in products:
        name = p.get('id_slot', p.get('name', f"Produk #{p['id']}"))
        price = p.get('harga', p.get('price', 0))
        stock = p.get('stok', p.get('stock', 0))
        print(f"  {p['id']:<5} {name:<20} {format_currency(price):<15} {stock:<10}")
    print()

def add_product():
    """Add a new product."""
    print("\n  === TAMBAH PRODUK ===")
    name = get_input("  Nama produk", str)
    price = get_input("  Harga", float, 0)
    stock = get_input("  Stok", int, 0)
    
    product = create_slotproduk(id_slot=name, harga=price, stok=stock)
    print(f"\n  ✓ Produk '{name}' berhasil ditambahkan dengan ID: {product['id']}")
    log_transaction('ADD_PRODUCT', {'name': name, 'price': price, 'stock': stock})

def update_stock():
    """Update product stock."""
    show_products()
    product_id = get_input("  ID Produk yang akan diupdate", int, 0)
    if product_id == 0:
        return
    
    product = get_slotproduk(product_id)
    if not product:
        print("  Produk tidak ditemukan!")
        return
    
    current_stock = product.get('stok', product.get('stock', 0))
    print(f"  Stok saat ini: {current_stock}")
    new_stock = get_input("  Stok baru", int, current_stock)
    
    update_slotproduk(product_id, stok=new_stock)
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
    
    product = get_slotproduk(product_id)
    if not product:
        print("  Produk tidak ditemukan!")
        return
    
    name = product.get('id_slot', product.get('name', f"Produk #{product_id}"))
    price = product.get('harga', product.get('price', 0))
    stock = product.get('stok', product.get('stock', 0))
    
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
    update_slotproduk(product_id, stok=stock - qty)
    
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
        product = get_slotproduk(item.get('product_id'))
        if product:
            current_stock = product.get('stok', product.get('stock', 0))
            update_slotproduk(item['product_id'], stok=current_stock + item['qty'])
    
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
    products = get_all_slotproduk()
    
    print("\n  ╔════════════════════════════════════════╗")
    print("  ║       VENDING MACHINE                  ║")
    print("  ╠════════════════════════════════════════╣")
    
    if not products:
        print("  ║  (Tidak ada produk)                    ║")
    else:
        for p in products:
            code = f"P{p['id']:02d}"
            name = p.get('id_slot', p.get('name', ''))[:15]
            price = p.get('harga', p.get('price', 0))
            stock = p.get('stok', p.get('stock', 0))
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
    
    product = get_slotproduk(product_id)
    if not product:
        print("  Produk tidak ditemukan!")
        return
    
    name = product.get('id_slot', product.get('name', ''))
    price = product.get('harga', product.get('price', 0))
    stock = product.get('stok', product.get('stock', 0))
    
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
    update_slotproduk(product_id, stok=stock - 1)
    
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
        create_slotproduk(id_slot=name, harga=price, stok=stock)
    print(f"  ✓ {len(sample_products)} produk sample ditambahkan")

if __name__ == "__main__":
    clear_screen()
    print_header("VendingMachineSystem")
    print("  Selamat datang!")
    print("  Mengelola logika utama mesin penjual otomatis.")
    
    init_data = get_input("\n  Muat data sample? (y/n)", str, "y")
    if init_data.lower() in ('y', 'ya', 'yes'):
        init_sample_data()
    
    input("\n  Tekan ENTER untuk mulai...")
    
    try:
        main_menu()
    except KeyboardInterrupt:
        pass
    
    print("\n  Terima kasih! Sampai jumpa.\n")
