#!/usr/bin/env python3
"""
automated_parking_system - Executable System
==========================================
Domain: automated_parking_system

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

TARIFFPOLICY_DATA: Dict[int, Dict] = {}
GATE_DATA: Dict[int, Dict] = {}
PARKINGSESSION_DATA: Dict[int, Dict] = {}
PAYMENT_DATA: Dict[int, Dict] = {}

ID_COUNTERS: Dict[str, int] = {
    'TariffPolicy': 0,
    'Gate': 0,
    'ParkingSession': 0,
    'Payment': 0,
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

# --- TariffPolicy ---

def create_tariffpolicy(policyId=0, type="", ratePerHour=0.0, gracePeriodMinutes=0, lostTicketFee=0.0) -> Dict:
    """Create new TariffPolicy."""
    new_id = generate_id('TariffPolicy')
    data = {
        'id': new_id,
        'policyId': policyId,
        'type': type,
        'ratePerHour': ratePerHour,
        'gracePeriodMinutes': gracePeriodMinutes,
        'lostTicketFee': lostTicketFee,
        '_created_at': datetime.now(),
    }
    TARIFFPOLICY_DATA[new_id] = data
    return data

def get_tariffpolicy(id: int) -> Optional[Dict]:
    """Get TariffPolicy by ID."""
    return TARIFFPOLICY_DATA.get(id)

def get_all_tariffpolicy() -> List[Dict]:
    """Get all TariffPolicy."""
    return list(TARIFFPOLICY_DATA.values())

def update_tariffpolicy(id: int, **updates) -> Optional[Dict]:
    """Update TariffPolicy."""
    if id in TARIFFPOLICY_DATA:
        TARIFFPOLICY_DATA[id].update(updates)
        return TARIFFPOLICY_DATA[id]
    return None

def delete_tariffpolicy(id: int) -> bool:
    """Delete TariffPolicy."""
    if id in TARIFFPOLICY_DATA:
        del TARIFFPOLICY_DATA[id]
        return True
    return False

# --- Gate ---

def create_gate(gateId=0, state="Closed") -> Dict:
    """Create new Gate."""
    new_id = generate_id('Gate')
    data = {
        'id': new_id,
        'gateId': gateId,
        'state': state,
        '_state': 'Closed',
        '_created_at': datetime.now(),
    }
    GATE_DATA[new_id] = data
    return data

def get_gate(id: int) -> Optional[Dict]:
    """Get Gate by ID."""
    return GATE_DATA.get(id)

def get_all_gate() -> List[Dict]:
    """Get all Gate."""
    return list(GATE_DATA.values())

def update_gate(id: int, **updates) -> Optional[Dict]:
    """Update Gate."""
    if id in GATE_DATA:
        GATE_DATA[id].update(updates)
        return GATE_DATA[id]
    return None

def delete_gate(id: int) -> bool:
    """Delete Gate."""
    if id in GATE_DATA:
        del GATE_DATA[id]
        return True
    return False

# --- ParkingSession ---

def create_parkingsession(sessionId=0, vehicleId="", entryTime=None, exitTime=None, fee=0.0, status="Created", exitGate=None, activePolicy=None) -> Dict:
    """Create new ParkingSession."""
    new_id = generate_id('ParkingSession')
    data = {
        'id': new_id,
        'sessionId': sessionId,
        'vehicleId': vehicleId,
        'entryTime': entryTime,
        'exitTime': exitTime,
        'fee': fee,
        'status': status,
        'exitGate': exitGate,
        'activePolicy': activePolicy,
        '_state': 'Created',
        '_created_at': datetime.now(),
    }
    PARKINGSESSION_DATA[new_id] = data
    return data

def get_parkingsession(id: int) -> Optional[Dict]:
    """Get ParkingSession by ID."""
    return PARKINGSESSION_DATA.get(id)

def get_all_parkingsession() -> List[Dict]:
    """Get all ParkingSession."""
    return list(PARKINGSESSION_DATA.values())

def update_parkingsession(id: int, **updates) -> Optional[Dict]:
    """Update ParkingSession."""
    if id in PARKINGSESSION_DATA:
        PARKINGSESSION_DATA[id].update(updates)
        return PARKINGSESSION_DATA[id]
    return None

def delete_parkingsession(id: int) -> bool:
    """Delete ParkingSession."""
    if id in PARKINGSESSION_DATA:
        del PARKINGSESSION_DATA[id]
        return True
    return False

# --- Payment ---

def create_payment(paymentId=0, session=None, amount=0.0, status="Pending", providerRef="", updatedAt=None) -> Dict:
    """Create new Payment."""
    new_id = generate_id('Payment')
    data = {
        'id': new_id,
        'paymentId': paymentId,
        'session': session,
        'amount': amount,
        'status': status,
        'providerRef': providerRef,
        'updatedAt': updatedAt,
        '_state': 'Pending',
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
    
    name = get_input("  Nama item", str)
    price = get_input("  Harga", float, 0)
    qty = get_input("  Jumlah", int, 1)
    
    CURRENT_TRANSACTION['items'].append({
        'name': name,
        'qty': qty,
        'price': price
    })
    CURRENT_TRANSACTION['total'] += qty * price
    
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
    
    
    CURRENT_TRANSACTION = {'items': [], 'total': 0, 'status': None}
    print("\n  ✓ Transaksi dibatalkan")


# =============================================================================
# PARKING SYSTEM
# =============================================================================

PARKING_RATE = 5000  # Rp per hour

def vehicle_entry():
    """Process vehicle entry."""
    print("\n  === KENDARAAN MASUK ===")
    vehicle_id = get_input("  Plat Nomor / ID Kendaraan", str)
    
    # Create parking session
    session = create_parkingsession(
        vehicleId=vehicle_id,
        entryTime=datetime.now(),
        status='ACTIVE'
    )
    
    print(f"\n  ✓ Kendaraan {vehicle_id} masuk")
    print(f"  Ticket No: #{session['id']}")
    print(f"  Waktu Masuk: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
    print("\n  Simpan nomor tiket ini!")
    
    log_transaction('VEHICLE_ENTRY', {'vehicle_id': vehicle_id, 'ticket': session['id']})

def vehicle_exit():
    """Process vehicle exit with payment."""
    print("\n  === KENDARAAN KELUAR ===")
    
    # Show active sessions
    sessions = [s for s in get_all_parkingsession() if s.get('status') == 'ACTIVE']
    
    if not sessions:
        print("  Tidak ada kendaraan yang sedang parkir.")
        return
    
    print("\n  Kendaraan yang parkir:")
    for s in sessions:
        print(f"  Ticket #{s['id']}: {s.get('vehicleId', 'N/A')} - Masuk: {s.get('entryTime', 'N/A')}")
    
    ticket_no = get_input("\n  Nomor Tiket", int, 0)
    if ticket_no == 0:
        return
    
    session = get_parkingsession(ticket_no)
    if not session or session.get('status') != 'ACTIVE':
        print("  Tiket tidak valid atau sudah digunakan!")
        return
    
    entry_time = session.get('entryTime')
    exit_time = datetime.now()
    
    # Calculate duration and fee
    if isinstance(entry_time, datetime):
        duration_seconds = (exit_time - entry_time).total_seconds()
        duration_hours = max(1, duration_seconds / 3600)  # Minimum 1 hour
    else:
        duration_hours = 1
    
    fee = int(duration_hours * PARKING_RATE)
    
    print(f"\n  Kendaraan: {session.get('vehicleId', 'N/A')}")
    print(f"  Waktu Masuk: {entry_time}")
    print(f"  Waktu Keluar: {exit_time}")
    print(f"  Durasi: {duration_hours:.1f} jam")
    print(f"  Tarif: {format_currency(PARKING_RATE)}/jam")
    print(f"  Total Biaya: {format_currency(fee)}")
    
    paid = get_input("\n  Jumlah Pembayaran", float, fee)
    
    if paid < fee:
        print(f"  Pembayaran kurang! Kurang: {format_currency(fee - paid)}")
        return
    
    # Update session
    update_parkingsession(ticket_no, 
        exitTime=exit_time,
        fee=fee,
        status='COMPLETED'
    )
    
    # Print receipt
    print_receipt(
        "STRUK PARKIR",
        [{'name': f"Parkir {duration_hours:.1f} jam", 'qty': 1, 'price': fee}],
        fee,
        paid,
        {
            'Plat Nomor': session.get('vehicleId', 'N/A'),
            'Masuk': str(entry_time)[:19] if entry_time else 'N/A',
            'Keluar': str(exit_time)[:19]
        }
    )
    
    log_transaction('VEHICLE_EXIT', {
        'vehicle_id': session.get('vehicleId'),
        'duration': duration_hours,
        'fee': fee
    }, fee)
    
    print("  ✓ Terima kasih! Silakan keluar.")

def show_parking_status():
    """Show current parking status."""
    sessions = get_all_parkingsession()
    active = [s for s in sessions if s.get('status') == 'ACTIVE']
    completed = [s for s in sessions if s.get('status') == 'COMPLETED']
    
    print("\n  === STATUS PARKIR ===")
    print(f"  Kendaraan sedang parkir: {len(active)}")
    print(f"  Total kendaraan hari ini: {len(sessions)}")
    
    if active:
        print("\n  Daftar kendaraan parkir:")
        for s in active:
            entry = s.get('entryTime')
            if isinstance(entry, datetime):
                duration = (datetime.now() - entry).total_seconds() / 3600
                print(f"    #{s['id']}: {s.get('vehicleId', 'N/A')} - {duration:.1f} jam")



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
    """Main menu for parking system."""
    while True:
        clear_screen()
        print_header("SISTEM PARKIR OTOMATIS")
        print(f"  Waktu: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}")
        
        print("\n  [1] Kendaraan Masuk")
        print("  [2] Kendaraan Keluar + Bayar")
        print("  [3] Status Parkir")
        print("  [4] Riwayat Transaksi")
        print("  [5] Atur Tarif")
        print("  [0] Keluar")
        
        choice = get_input("\n  Pilihan", int, 0)
        
        if choice == 0:
            break
        elif choice == 1:
            vehicle_entry()
            input("\n  Tekan ENTER...")
        elif choice == 2:
            vehicle_exit()
            input("\n  Tekan ENTER...")
        elif choice == 3:
            show_parking_status()
            input("\n  Tekan ENTER...")
        elif choice == 4:
            show_transaction_history()
            input("\n  Tekan ENTER...")
        elif choice == 5:
            global PARKING_RATE
            print(f"\n  Tarif saat ini: {format_currency(PARKING_RATE)}/jam")
            PARKING_RATE = get_input("  Tarif baru (Rp/jam)", int, PARKING_RATE)
            print(f"  ✓ Tarif diubah menjadi {format_currency(PARKING_RATE)}/jam")
            input("\n  Tekan ENTER...")


# =============================================================================
# ENTRY POINT
# =============================================================================

def init_sample_data():
    """Initialize sample data."""

if __name__ == "__main__":
    clear_screen()
    print_header("automated_parking_system")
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
