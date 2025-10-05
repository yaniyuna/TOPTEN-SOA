from zeep import Client, exceptions
from datetime import date

# Endpoint WSDL dari server SOAP
WSDL = "http://127.0.0.1:8000/?wsdl"
client = Client(wsdl=WSDL)

def safe_call(func, *args, **kwargs):
    """Helper untuk menangkap error SOAP."""
    try:
        return func(*args, **kwargs)
    except exceptions.Fault as fault:
        print(f"❌ SOAP Fault: {fault}")
    except Exception as ex:
        print(f"❌ Unexpected error: {ex}")

# 1. Baca daftar paket
print("--- Getting all tour packages ---")
packages = safe_call(client.service.get_all_packages)
if packages:
    for pkg in packages:
        print(f"ID: {pkg.id}, Name: {pkg.name}, Price: ${pkg.price}")
else:
    print("No packages found.")

print("\n" + "="*40 + "\n")

# 2. Cek ketersediaan
print("--- Checking availability for Nusa Penida on 2025-12-25 ---")
is_available = safe_call(client.service.check_package_availability, package_id=2, travel_date=date(2025, 12, 25))
print(f"Is package available? {'✅ Yes' if is_available else '❌ No'}")

print("\n" + "="*40 + "\n")

# 3. Buat sebuah booking baru (memanggil Task Service)
print("--- Creating a new booking ---")
booking_details = {
    "customer_name": "Maria Aurellia",
    "customer_email": "maria.a@example.com",
    "customer_contact": "08123456789",
    "package_id": 2,
    "travel_date": date(2025, 12, 25)
}
confirmation = safe_call(client.service.create_booking, **booking_details)
if confirmation:
    print("✅ Booking Response:")
    print(f"  Message: {confirmation.message}")
    if confirmation.booking_id:
        print(f"  Booking ID: {confirmation.booking_id}")
        print(f"  Package: {confirmation.package_name}")
        print(f"  Status: {confirmation.status}")